import base64
from email.mime.text import MIMEText
import os

from app.services.gmail_service import GmailService


async def determine_recipients(
        msg: any, classification_result: any,
        student_email: str, mentor_email: str = None
) -> dict[str, str]:
    
    to = os.getenv('SCHOOL_EMAIL_ADDR')
    cc = []

    return {"to": to}


async def fwd_email(message_id, subject, message, gmail_service: GmailService):

    my_info = f'{os.getenv("MY_NAME")} <{os.getenv("MY_EMAIL")}>'

    response_subject = "FWD: " + subject.removeprefix("Re: ")
    response_subject = "FWD: " + subject.removeprefix("Re: ")

    headers = {
        "In-Reply-To": message_id,
        "References": message_id,
    }

    message = MIMEText(message['body'])
    message['from'] = my_info
    message['subject'] = response_subject

    student_email = '???'
    mentor_email = None
    recipients = await determine_recipients(message, '', student_email, mentor_email)
    for key, value in recipients.items():
        message[key] = value

    if headers:
        for name, value in headers.items():
            message[name] = value
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    new_message = {'raw': raw_message}

    print("Sending reply...")
    await gmail_service.send_mime_message(new_message)


async def process_unread_emails(email_action, gmail_service: GmailService = None):
    if gmail_service is None:
        gmail_service = GmailService()

    print("Getting unread messages...")
    message_list = await gmail_service.get_unread_messages()
    context = ""

    for msg in message_list:
        message_id = msg['id']
        message = await gmail_service.get_gmail_content(message_id)

        if message is None:
            continue

        subject = message["subject"]
        message_id = message_id

        try:
            # perform action on this email
            await email_action(message_id, subject, message)

            print(f"Marking message as read...: msg_id={message_id}")
            await gmail_service.mark_as_read(message_id)

            print("Done!")
        except Exception as e:
            print(f"Skipping email {message_list} due to error: {e}")

    if len(message_list) == 0:
        print("No unread messages found.")
    else:
        print(f"Replied to {len(message_list)} messages.")
