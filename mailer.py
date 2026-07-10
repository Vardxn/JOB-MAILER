import smtplib
import time
import random
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import re
from config import SMTP_SERVER, SMTP_PORT, EMAIL_USER, EMAIL_PASS, SENDER_EMAIL, RESUME_FILE, HTML_TEMPLATE

def infer_greeting(name, email=""):
    """Generates a professional personalized greeting with enhanced safety exclusions."""
    # 1. If a valid name exists in Excel, use it
    if name and name != 'nan' and len(str(name)) > 1:
        first_name = str(name).split()[0].replace('.', '').strip()
        return f"Hi {first_name},"
    
    # 2. Extract prefix from email if no name is given
    if email and '@' in email:
        prefix = email.split('@')[0].lower()
        # Split by common delimiters
        parts = [p for p in prefix.replace('_', '.').replace('-', '.').split('.') if p]
        
        if parts:
            first_part = parts[0]
            
            # Banned words that indicate a generic or system desk instead of a person
            banned_prefixes = {
                'hr', 'careers', 'jobs', 'recruitment', 'recruiting', 
                'talent', 'campus', 'info', 'support', 'admin', 'contact',
                'hiring', 'work', 'office', 'staff'
            }
            
            if first_part not in banned_prefixes and not any(b in prefix for b in ['careers', '_hr']):
                return f"Hi {first_part.capitalize()},"
                
    return "Hello,"

def build_message(lead):
    """Compiles the HTML email structure and attaches the resume, protecting against missing data."""
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = lead['email']
    
    # Handle clean fallbacks if company name is missing
    company_name = lead['company']
    has_company = company_name and company_name != 'nan' and company_name.strip() != ""
    
    banned_companies = {'gmail', 'outlook', 'yahoo', 'hotmail', 'protonmail', 'icloud', 'live'}
    if has_company and company_name.strip().lower() not in banned_companies:
        company_clean = company_name.strip()
    else:
        company_clean = "your organization"

    # Subject configuration (15 randomized subjects)
    subjects = [
        f"Referral Request – Software Engineer at {company_clean} | Vardan Pal",
        "Software Engineer Referral – Vardan Pal (NIT Srinagar Graduate)",
        f"Referral Inquiry: Software Engineer | Vardan Pal at {company_clean}",
        "SDE Referral Request: Vardan Pal (NIT Srinagar)",
        "Seeking Software Engineer Referral – Vardan Pal",
        f"Referral Request: SDE at {company_clean} – Vardan Pal",
        f"Software Engineer Role Referral at {company_clean} – Vardan Pal",
        "Referral Request: Software Engineer (NIT Srinagar Graduate)",
        f"SDE Referral Request – Vardan Pal at {company_clean}",
        "Seeking Referral: Software Engineer | Vardan Pal (NIT Srinagar)",
        "Exploring Software Engineer Roles – Vardan Pal",
        "Introduction: Vardan Pal – Software Engineer Graduate",
        "Software Engineering Referral Request: Vardan Pal",
        f"Software Engineer Application Referral at {company_clean}",
        "NIT Srinagar Graduate seeking SDE referral – Vardan Pal"
    ]
    msg['Subject'] = random.choice(subjects)

    # Read HTML Template
    with open(HTML_TEMPLATE, 'r', encoding='utf-8') as f:
        html_content = f.read()
        
    # Inject dynamic personalization tags securely
    # Note: passing lead['email'] to infer_greeting handles the backup parsing
    greeting = infer_greeting(lead['name'], lead['email'])
    html_content = html_content.replace("{{GREETING}}", greeting)
    html_content = html_content.replace("{{COMPANY}}", company_clean)
    html_content = html_content.replace("{{ROLE}}", lead['role'])

    msg.attach(MIMEText(html_content, 'html'))

    # Attach Resume
    if os.path.exists(RESUME_FILE):
        with open(RESUME_FILE, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={os.path.basename(RESUME_FILE)}",
            )
            msg.attach(part)
    else:
        print(f"⚠️ Warning: Resume not found at {RESUME_FILE}.")
        
    return msg

class DailyLimitExceeded(Exception):
    """Exception raised when SMTP daily sending limit is exceeded."""
    pass

def is_daily_limit_error(e):
    if isinstance(e, smtplib.SMTPResponseException):
        err_msg = ""
        if hasattr(e, 'smtp_error') and e.smtp_error:
            err_msg = e.smtp_error.decode('utf-8', errors='ignore') if isinstance(e.smtp_error, bytes) else str(e.smtp_error)
        else:
            err_msg = str(e)
        if "limit exceeded" in err_msg.lower() or "5.4.5" in err_msg:
            return True
    return False

class MailerConnection:
    """Context manager wrapper to securely hold SMTP connection with auto-retry properties."""
    def __init__(self):
        self.server = None

    def connect(self):
        print("🔌 Connecting to SMTP server...")
        self.server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        self.server.starttls()
        self.server.login(EMAIL_USER, EMAIL_PASS)

    def send(self, lead):
        """Sends email with auto-reconnection fallback logic."""
        msg = build_message(lead)
        # Requirement 6: Add logging
        greeting_log = infer_greeting(lead.get('name'), lead.get('email')).replace("Hi ", "").replace(",", "")
        print(f"Greeting: {greeting_log}")
        try:
            self.server.sendmail(SENDER_EMAIL, lead['email'], msg.as_string())
            return True
        except (smtplib.SMTPServerDisconnected, smtplib.SMTPConnectError):
            print("🔄 Connection lost. Attempting auto-reconnect...")
            time.sleep(5)
            self.connect()
            try:
                self.server.sendmail(SENDER_EMAIL, lead['email'], msg.as_string())
                return True
            except Exception as e:
                if is_daily_limit_error(e):
                    raise DailyLimitExceeded(f"Daily sending limit exceeded: {e}")
                print(f"❌ Failed to send to {lead['email']} after reconnect: {e}")
                return False
        except Exception as e:
            if is_daily_limit_error(e):
                raise DailyLimitExceeded(f"Daily sending limit exceeded: {e}")
            print(f"❌ Failed to send to {lead['email']}: {e}")
            return False

    def close(self):
        if self.server:
            try:
                self.server.quit()
            except:
                pass

