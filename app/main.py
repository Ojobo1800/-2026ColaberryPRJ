# app/main.py
from fastapi import Depends, FastAPI
from app.database.db import get_db
from app.services.gmail_service import GmailService
from app.services.openai_service import OpenAIService

from typing import Annotated

from app.database import Session, get_db, schemas

import app.models as models

# Initialize FastAPI app
app = FastAPI(title="Inbox AI", version="0.1.0")

# Initialize services
gmail_service = GmailService("credentials.json")
openai_service = OpenAIService()

# Home route
@app.get("/")
async def home():
    return {"message": "Inbox AI is running"}

# New route: classify the latest unread Gmail
@app.get("/classify-latest")
async def classify_latest():
    unread_messages = await gmail_service.get_unread_messages()
    if not unread_messages:
        return {"status": "no unread messages"}

    message_id = unread_messages[0]["id"]
    email_data = await gmail_service.get_gmail_content(message_id)
    classification = openai_service.classify_email(email_data)

    # Mark the email as read
    await gmail_service.mark_as_read(message_id)

    return {
        "email_id": message_id,
        "subject": email_data.get("subject"),
        "body_preview": email_data.get("body")[:200],
        "classification": classification
    }

# create an email row in the database example
@app.post('/emails')
async def add_user(email_data: models.Email, db: Annotated[Session, Depends(get_db)]):
    email = schemas.Email(email_data)
    db.add(email)
    db.commit()
    db.refresh(email)
    return email