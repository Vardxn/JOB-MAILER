import os
from dotenv import load_dotenv

load_dotenv()

# SMTP & Email Configuration
# Configure your SMTP server details and credentials below. 
# It is recommended to set these in a local `.env` file (which should NOT be committed to git).
SMTP_SERVER = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))

# File Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

# Determine active account (1, 2, 3, etc.)
ACTIVE_ACCOUNT_FILE = os.path.join(DATA_DIR, "active_account.txt")
active_account = os.getenv("ACTIVE_ACCOUNT")
if not active_account:
    active_account = "1"
    if os.path.exists(ACTIVE_ACCOUNT_FILE):
        try:
            with open(ACTIVE_ACCOUNT_FILE, "r") as f:
                val = f.read().strip()
                if val.isdigit():
                    active_account = val
        except Exception:
            pass

# Load corresponding account credentials dynamically from .env using index suffix
suffix = f"_{active_account}"
SENDER_EMAIL = os.getenv(f"SENDER_EMAIL{suffix}", os.getenv(f"EMAIL{suffix}"))

if active_account == "1" and not SENDER_EMAIL:
    # Fallback to legacy un-numbered keys
    SENDER_EMAIL = os.getenv("SENDER_EMAIL", os.getenv("EMAIL"))
    EMAIL_USER = os.getenv("SMTP_USERNAME", SENDER_EMAIL)
    EMAIL_PASS = os.getenv("SMTP_PASSWORD", os.getenv("APP_PASSWORD"))
else:
    EMAIL_USER = os.getenv(f"SMTP_USERNAME{suffix}", SENDER_EMAIL)
    EMAIL_PASS = os.getenv(f"SMTP_PASSWORD{suffix}", os.getenv(f"APP_PASSWORD{suffix}"))

# Excel Queue configuration
EXCEL_FILE = os.path.join(BASE_DIR, "cleaned_emails", "final_priority.xlsx")
# Swap to test_email.xlsx inside data/ if it exists (for testing)
TEST_EXCEL_FILE = os.path.join(DATA_DIR, "test_email.xlsx")
if os.path.exists(TEST_EXCEL_FILE):
    EXCEL_FILE = TEST_EXCEL_FILE

DB_FILE = os.path.join(DATA_DIR, "sent.db")
ARCHIVE_FILE = os.path.join(DATA_DIR, "sent_archive.xlsx")

# Resume configuration (dynamic fallback)
RESUME_FILE = os.path.join(BASE_DIR, "Vardan_Pal_Resume.pdf")
if not os.path.exists(RESUME_FILE):
    RESUME_FILE = os.path.join(BASE_DIR, "resume.pdf")

HTML_TEMPLATE = os.path.join(TEMPLATE_DIR, "email.html")

# Delays (in seconds)
MIN_DELAY = int(os.getenv("MIN_DELAY_SECONDS", 60))
MAX_DELAY = int(os.getenv("MAX_DELAY_SECONDS", 90))

# Daily sending limit configuration (default to 400)
DAILY_LIMIT = int(os.getenv("DAILY_LIMIT", 400))


