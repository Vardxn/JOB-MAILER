import sys
import time
import random
from db import init_db, mark_as_sent, get_sent_count_since_midnight
from queue_manager import load_pending_queue, archive_and_remove_sent
from mailer import MailerConnection, infer_greeting, build_message, DailyLimitExceeded
from config import MIN_DELAY, MAX_DELAY, DAILY_LIMIT, SENDER_EMAIL


def test_greetings() -> None:
    """Test the greeting inference logic against specific addresses and print results."""
    test_addresses = [
        "hansika.bhushan@paytm.com",
        "hari.prakash@wissen.com",
        "deepak_hr@gmail.com",
        "careers@company.com",
        "jobs@company.com",
        "hr@company.com",
    ]
    print("--- Greeting Inference Test ---")
    for email in test_addresses:
        greeting = infer_greeting(None, email)
        print(f"Email: {email} -> Greeting: {greeting}")
    print("--------------------------------")

def run_mailer(test_mode=False, limit=None, bypass_limit=False):
    init_db()
    
    print("🔍 Scanning data layers for active records...")
    full_queue = load_pending_queue()
    total_unsent = len(full_queue)
    
    if not full_queue:
        print("✅ Process complete. Zero pending targets found.")
        # Even if queue is empty, if test mode is requested, run test greetings
        if test_mode:
            print("\n--- 🔍 TEST/PREVIEW MODE ACTIVE ---")
            test_greetings()
        return

    queue = full_queue
    if limit is not None:
        queue = queue[:limit]
        print(f"✂️ Queue limited to the first {limit} targets for this run.")

    print(f"📋 Loaded {len(queue)} targets safely sorted via Priority matrix. (Total unsent in system: {total_unsent})")

    if test_mode:
        print("\n--- 🔍 TEST/PREVIEW MODE ACTIVE ---")
        test_greetings()
        sample_size = min(3, len(queue))
        print(f"\nDisplaying previews for the first {sample_size} records:\n")
        
        for i in range(sample_size):
            lead = queue[i]
            msg = build_message(lead)
            print(f"Target #{i+1}")
            print(f"To: {lead['email']}")
            print(f"Greeting: {infer_greeting(lead.get('name'), lead.get('email'))}")
            print(f"Subject: {msg['Subject']}")
            print(f"Company/Role: {lead['company']} | {lead['role']}")
            print("-" * 40)
        print("\nTest run successful. No real emails sent, no spreadsheets modified.")
        return

    # Production Mode
    # Initial daily limit safety check
    sent_today = get_sent_count_since_midnight(SENDER_EMAIL)
    safety_limit = max(0, DAILY_LIMIT - 50)
    print(f"📊 Daily sending limit status for {SENDER_EMAIL}: {sent_today}/{DAILY_LIMIT} sent today (since midnight).")
    if sent_today >= safety_limit and not bypass_limit:
        print(f"\n🛑 Safety Threshold Active: {sent_today} emails sent today from {SENDER_EMAIL}.")
        print(f"   Daily limit is configured as {DAILY_LIMIT}. Halting at threshold {safety_limit} (50 emails below limit).")
        print("   To bypass this check and continue sending, run the script with '--bypass-limit':")
        print("   python main.py --bypass-limit")
        return

    mailer = MailerConnection()
    mailer.connect()
    
    sent_indices = []
    remaining_unsent = total_unsent
    
    try:
        for idx, lead in enumerate(queue):
            # Check sending limit dynamically inside the loop
            sent_today = get_sent_count_since_midnight(SENDER_EMAIL)
            if sent_today >= safety_limit and not bypass_limit:
                print(f"\n🛑 Safety Threshold Reached: {sent_today}/{DAILY_LIMIT} emails sent today from {SENDER_EMAIL}.")
                print(f"   Halting queue execution (50 emails below limit threshold of {safety_limit}).")
                print("   To bypass this check next time, run with the '--bypass-limit' flag.")
                break

            print(f"\n🚀 [{idx+1}/{len(queue)}] Dispatched target: {lead['email']} ({lead['company']})")
            
            try:
                success = mailer.send(lead)
                # Always mark as attempted/sent in the database and queue
                mark_as_sent(lead['email'], SENDER_EMAIL)
                sent_indices.append(lead['index'])
                remaining_unsent -= 1
                print(f"📊 Remaining unsent targets in system: {remaining_unsent}")
                
                if success:
                    # Dynamic pacing logic
                    if idx < len(queue) - 1:
                        delay = random.randint(MIN_DELAY, MAX_DELAY)
                        print(f"⏳ Cooldown sequence engaged. Pausing for {delay} seconds...")
                        time.sleep(delay)
                else:
                    print(f"⚠️ Email send failed for target {lead['email']}, but marked as attempted and removed from queue.")
            except DailyLimitExceeded as e:
                print(f"\n🛑 {e}")
                print("Skipping remaining emails for this run to avoid further errors.")
                break
            except Exception as e:
                # Catch general errors during send, mark as attempted to remove from queue
                print(f"❌ Error sending to {lead['email']}: {e}. Removing from queue.")
                mark_as_sent(lead['email'], SENDER_EMAIL)
                sent_indices.append(lead['index'])
                remaining_unsent -= 1
                print(f"📊 Remaining unsent targets in system: {remaining_unsent}")


                
    finally:
        mailer.close()
        if sent_indices:
            archive_and_remove_sent(sent_indices)


if __name__ == "__main__":
    import os
    from config import active_account, SENDER_EMAIL, ACTIVE_ACCOUNT_FILE, DATA_DIR

    # Check for switch-account CLI flag
    switch_arg = [arg for arg in sys.argv if arg.startswith("--switch-account=")]
    if switch_arg:
        target_account = switch_arg[0].split("=")[1].strip()
        if target_account.isdigit() and int(target_account) > 0:
            os.makedirs(DATA_DIR, exist_ok=True)
            with open(ACTIVE_ACCOUNT_FILE, "w") as f:
                f.write(target_account)
            print(f"🔄 Switched active account successfully to Account {target_account}!")
            print(f"Next runs will use credentials for Account {target_account} until switched again.")
            sys.exit(0)
        else:
            print("❌ Invalid account. Specify a positive number (e.g., --switch-account=3).")
            sys.exit(1)

    print(f"📧 Active Account: Account {active_account} ({SENDER_EMAIL})")

    is_test = "--test" in sys.argv
    bypass_limit = "--bypass-limit" in sys.argv
    limit = None
    for arg in sys.argv:
        if arg.startswith("--limit="):
            try:
                limit = int(arg.split("=")[1])
            except ValueError:
                pass
    run_mailer(test_mode=is_test, limit=limit, bypass_limit=bypass_limit)

