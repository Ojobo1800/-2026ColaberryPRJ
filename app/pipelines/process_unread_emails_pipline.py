import base64
from email.mime.text import MIMEText
import time

from app.config import gmail_service, openai_service, MY_NAME, MY_EMAIL, SCHOOL_EMAIL_ADDR, DEFAULT_CC

async def determine_recipients(
        msg: any, classification_result: any,
        student_email: str, mentor_email: str = None
) -> dict[str, str]:
    """
    Determine who to forward the email to based on classification category.

    Args:
        category (str): Classification category (Interview Request, Rejection, etc.)
        student_email (str): The student's primary email
        mentor_email (str): The mentor's email (from Google Sheets)
    
    Returns:
        dict: {"to": [...], "cc": [...]}
    """
    #to = [student_email]
    to = SCHOOL_EMAIL_ADDR
    cc = []


    '''
    category = classification_result
    if category in [
        "Interview Request",
        "Interview Schedule",
        "Interview Reschedule",
        "Interview Cancelled",
        "Final Interview Scheduled"
    ]:
        # Include main stakeholders for interview-related messages
        cc = DEFAULT_CC.copy()
        if mentor_email:
            cc.append(mentor_email)

    elif category in ["Rejection", "Job Application Notification", "Follow-up Communications"]:
        # Student-only emails
        cc = []

    else:
        # Edge or manual review categories
        cc = ["inbox_team@colaberry.com"]
    '''

    return {"to": to}

async def fwd_email(message_id, subject, message):

        my_info = f'{MY_NAME} <{MY_EMAIL}>'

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
        recipients = await determine_recipients( message, '', student_email, mentor_email)
        for key, value in recipients.items():
            message[key] = value

        if headers:
            for name, value in headers.items():
                message[name] = value
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
        new_message =  {'raw': raw_message}

        print("Sending reply...")
        await gmail_service.send_mime_message(new_message)

async def proccess_unread_emails(email_action):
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
        except:
            print(f"Skipping email {message_list}")

    if len(message_list) == 0:
        print("No unread messages found.")
    else:
        print(f"Replied to {len(message_list)} messages.")







