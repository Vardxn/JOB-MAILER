# JobMailer

An automated, highly-targeted, and reliable job application email campaign management script designed for sending cold emails and resumes to recruiters and hiring managers.

## Project Purpose
JobMailer automates cold outreach to recruiters by scanning contact workbooks (`hr.xlsx`), filtering and scoring email targets by company type and recruiter keywords, and sending personalized email messages with attachments while adhering to SMTP safety margins.

## Features
- **Relevance Scoring Pipeline**: Ranks emails using a 4-stage rule-based scoring system (e.g. prioritizing `.xlsx` files into Priority_1 and Priority_2).
- **Auto-Reconnection**: Resilient SMTP handler that automatically reconnects and retries on `SMTPServerDisconnected` errors.
- **Deduplication & Resume Support**: Never sends duplicate emails and tracks previous attempts locally.
- **Safety Delay Limits**: Rotates 20 unique subjects randomly and enforces daily limit thresholds (recommended 50/day) with randomized delay periods (25-45 seconds) to maintain profile reputation.

## Workflow
1. **Extraction**: `extract_emails.py` parses `hr.xlsx` and pulls all unique email matches into a temporary list.
2. **Classification**: `classify_emails.py` reads the unique list, removes duplicates, scores each email based on keywords/domain, discards low-scoring links, and writes files inside `cleaned_emails/`.
3. **Mailing**: `main.py` reads `final_priority.xlsx`, personalizes the greeting in `email.html` with target names, attaches `resume.pdf`, and transmits via Gmail SMTP.

## Folder Structure
```text
JobMailer/
├── README.md                    # Project overview & documentation
├── RUN_COMMANDS.md              # Copy-pasteable macOS commands
├── main.py                      # Mailer script with SMTP sending loops
├── extract_emails.py            # Extracts emails from hr.xlsx
├── classify_emails.py           # Grades/deduplicates emails into priority lists
├── email.html                   # Customized HTML email template
├── subjects.txt                 # List of 20 rotated email subjects
├── resume.pdf                   # Target attachment file (your resume)
├── hr.xlsx                      # Source contact spreadsheet workbook
├── .env.example                 # Configuration environment template
├── requirements.txt             # Python packages list
├── sent.db                      # Local SQLite DB for progress tracking
├── logs/                        # Folder storing execution log files
└── cleaned_emails/              # Classified output lists
    ├── Priority_1.xlsx          # High-priority recruiters/IT-tech domains
    ├── Priority_2.xlsx          # General members at IT/tech companies
    └── final_priority.xlsx      # Deduplicated final priority order lists
```

## How to Install
Install dependencies from `requirements.txt`:
```bash
pip3 install -r requirements.txt
```

## How to Configure
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and fill in:
   - `EMAIL`: Your Gmail address.
   - `APP_PASSWORD`: A 16-character App Password generated via your Google Account's Security panel.
   - Adjust daily limits or delay durations if desired.

## How to Run
1. Run the extractor:
   ```bash
   python3 extract_emails.py
   ```
2. Run the classifier:
   ```bash
   python3 classify_emails.py
   ```
3. Run the mailer:
   ```bash
   python3 main.py
   ```

## How to Stop
You can stop the execution at any point by hitting `Ctrl + C` in your terminal window. The script will clean up its SMTP connections and exit gracefully.

## How to Resume
If stopped, simply rerun the script:
```bash
python3 main.py
```
It reads `sent.db` to check if a candidate's email has already been processed (either as `Sent` or `Failed`), automatically skipping them.

## How sent.db Works
`sent.db` is an SQLite database containing the `processed_emails` table:
- **Columns**: `email` (PRIMARY KEY), `status` ('Sent' or 'Failed'), and `timestamp`.
- It acts as a local state ledger, ensuring no contact receives multiple messages.

## How to Update hr.xlsx
Simply replace or edit `hr.xlsx` in the root folder, then run the extraction and classification pipelines again.

## How to Regenerate Priority Lists
To update lists, run:
```bash
python3 extract_emails.py
python3 classify_emails.py
```

## Common Errors & Troubleshooting
- `SMTPServerDisconnected: please run connect() first`: The script automatically manages this error by reconnecting and retrying the email up to 3 times.
- `SMTPAuthenticationError`: Double check that your `EMAIL` and `APP_PASSWORD` in `.env` are correct, and that App Passwords are enabled for your Google Account.

## Best Practices
- Enforce the default `DAILY_LIMIT` of 50 to prevent email throttling/blocking.
- Retain the randomized delay of 25-45 seconds between messages so outreach traffic looks natural.
