# JobMailer Terminal Commands (macOS)

### Go to project directory
```bash
cd ~/Developer/JobMailer
```

### Install packages
```bash
pip3 install -r requirements.txt
```

### Extract emails from workbook
```bash
python3 extract_emails.py
```

### Classify emails and create priority lists
```bash
python3 classify_emails.py
```

### Run mailer
```bash
python3 main.py
```

### Resume mailer (same command as run)
```bash
python3 main.py
```

### View latest logs
```bash
tail -f logs/run_$(date +%Y-%m-%d).log
```

### Count sent emails from sent.db
```bash
sqlite3 sent.db "SELECT count(*) FROM processed_emails WHERE status = 'Sent';"
```

### Count failed emails from sent.db
```bash
sqlite3 sent.db "SELECT count(*) FROM processed_emails WHERE status = 'Failed';"
```

### Reset database (delete sent log history)
```bash
rm sent.db
```

### Recreate fresh priority database lists (Full flow)
```bash
python3 extract_emails.py && python3 classify_emails.py
```
