#!/usr/bin/env python
"""Send an email using the GmailClient directly."""

import os
import sys

# Add project root to path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)

from dotenv import load_dotenv
from backend.mcp_servers.gmail_client import GmailClient

# Load environment variables
load_dotenv()

# Configuration from env
CREDENTIALS_PATH = os.getenv("GMAIL_CREDENTIALS_PATH", "config/credentials.json")
TOKEN_PATH = os.getenv("GMAIL_TOKEN_PATH", "config/token.json")

# Email details
TO = "farahrehanhashmi1@gmail.com"
SUBJECT = "Hello from my AI Employee!"
BODY = "Hi Farah! This email was sent by my Personal AI Employee. Pretty cool right?"

def main():
    print(f"Initializing GmailClient...")
    print(f"Credentials path: {CREDENTIALS_PATH}")
    print(f"Token path: {TOKEN_PATH}")
    
    gmail = GmailClient(
        credentials_path=CREDENTIALS_PATH,
        token_path=TOKEN_PATH,
    )
    
    print("Authenticating...")
    gmail.authenticate()
    
    print(f"Sending email to: {TO}")
    print(f"Subject: {SUBJECT}")
    
    result = gmail.send_message(TO, SUBJECT, BODY)
    
    print(f"Email sent successfully!")
    print(f"Message ID: {result['message_id']}")
    print(f"Thread ID: {result['thread_id']}")

if __name__ == "__main__":
    main()
