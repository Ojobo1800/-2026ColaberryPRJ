import asyncio
from email.message import EmailMessage

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from app.services.google_token_service import defaultGoogleTokenService

import base64

class GmailService:
    SCOPES = [
        'https://www.googleapis.com/auth/gmail.modify'
    ]

    def __init__(self, credentials: Credentials = None):
        if credentials is None:
            credentials = defaultGoogleTokenService.credentials
        self.service = self._build_service(credentials)

    async def send_mime_message(self, raw_message) -> bool:
        try:
            sent_email = self.service.users().messages().send(
                userId='me',
                body= raw_message
            ).execute()
            return sent_email
        except Exception as e:
            print(f"An exception occurred: {e}")
            return None

    async def send_email_message(self, email_message: EmailMessage) -> bool:
        try:
            # Encode message to base64 string
            encoded_message = base64.urlsafe_b64encode(
                email_message.as_bytes()
            ).decode()
            raw_message = {'raw': encoded_message}
            
            sent_email = self.service.users().messages().send(
                userId='me',
                body= raw_message
            ).execute()
            return sent_email
        except Exception as e:
            print(f"An exception occurred: {e}")
            return None

    async def get_unread_messages(self) -> list[any]:
        try:
            response = self.service.users().messages().list(
                userId='me',
                q='is:unread',
            ).execute()
            messages = response.get('messages', [])
            return messages
        except Exception as e:
            print(f"An exception occured: {e}")

    async def get_gmail_content(self, msg_id):
        try:
            resp = self.service.users().messages().get(
                userId='me',
                id=msg_id,
                format='full'
            ).execute()

            message = resp['payload']
            headers = message.get('headers')
            parts = message.get('parts')

            response = {
                'id': msg_id, 
                'body': '',
                'json': resp
            }


            for header in headers:
                header_name = header.get('name', '')
                if header_name == 'Subject':
                    response['subject'] = header.get('value', '')
                elif header_name == 'From':
                    sender = header.get('value', '')
                    response['sender'] = sender
                    try:
                        response['sender_name'] = sender.split("<")[0].strip()
                        response['sender_email'] = sender.split("<")[1].strip().removesuffix(">")
                    except:
                        pass
                elif header_name == 'To':
                    recipient = header.get('value', '')
                    response['recipient'] = recipient
                    try:
                        response['recipient_name'] = recipient.split("<")[0].strip()
                        response['recipient_email'] = recipient.split("<")[1].strip().removesuffix(">")
                    except:
                        pass


            body = ''
            if parts:
                for part in parts:
                    if part['mimeType'] == 'text/plain':
                        body += base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')

            response['body'] = body

            response['raw'] = self.service.users().messages().get(
                userId='me',
                id=msg_id,
                format="raw"
            ).execute()['snippet']

            return response
        except Exception as e:
            print(f"An exception occured: {e}")

    async def mark_as_read(self, message_id: str) -> bool:
        try:
            self.service.users().messages().modify(
                userId = "me",
                id = message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            return True
        except Exception as e:
            print(f"An error occured: {e}")
            return False

    async def apply_label(self, message_id: str, label: str) -> bool:
        raise NotImplementedError()
    
    def _build_service(self, credentials: Credentials):
        return build('gmail', 'v1', credentials=credentials)