import asyncio
import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

import base64

class GmailService:
    SCOPES = [
        'https://www.googleapis.com/auth/gmail.modify'
    ]

    def __init__(self, credentials_path=None, token_path=None):
        if credentials_path is None:
            credentials_path = os.getenv(
                'GOOGLE_CREDENTIALS_PATH') or 'credentials.json'
        if token_path is None:
            token_path = os.getenv('GOOGLE_TOKEN_PATH') or 'token.json'
        self.credentials = self._load_credentials(credentials_path, token_path)
        self.service = self._build_service()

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
    
    def _load_credentials(self, credentials_path: str, token_path: str):
        credentials: Credentials = None

        if token_path and os.path.exists(token_path):
            credentials = Credentials.from_authorized_user_file(
                token_path, scopes=GmailService.SCOPES
            )

        if not credentials or not credentials.valid:
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path, GmailService.SCOPES
            )

            credentials = flow.run_local_server(port=0)
            if token_path:
                with open(token_path, 'w') as token_file:
                    token_file.write(credentials.to_json())

        return credentials
    
    def _build_service(self):
        return build('gmail', 'v1', credentials=self.credentials)
    
if __name__ == '__main__':
    async def test():
        gmail_service = GmailService('credentials.json')

        while True:
            # get all unread messages
            unread_messages = await gmail_service.get_unread_messages()
            print(f'\n\n{len(unread_messages)} unread messages')
            if len(unread_messages) > 0:
                message = unread_messages[0]
                message_id = message['id']

                # load the subject, body of any message (by id)
                full_message = await gmail_service.get_gmail_content(message_id)

                # mark a message as read (by id)
                print(f'About to mark message with id = "{message_id}" as read')
                if await gmail_service.mark_as_read(unread_messages[0]['id']):
                    print('\tSuccess!')
                else:
                    print('\tFailed')
            choice = input('Press Q to quit')
            if choice.lower() == 'q':
                break 

    asyncio.run(test())







'''

async def get_unread_messages(self) -> List[Any]:

async def get_unread_messages(self) -> List[Any]:
    try:
        response = await asyncio.to_thread(
            lambda: self.service.users().messages().list(userId='me', q='is:unread').execute()
        )
        return response.get('messages', [])
    except Exception as e:
        print(f"An exception occurred: {e}")
        return []

    async def mark_as_read(self, message_id: str) -> bool:
    try:
        await asyncio.to_thread(
            lambda: self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
        )
        return True
    except Exception as e:
        print(f"Failed to mark as read: {e}")
        return False

async def apply_label(self, message_id: str, label: str) -> bool:
    try:
        await asyncio.to_thread(
            lambda: self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'addLabelIds': [label]}
            ).execute()
        )
        return True
    except Exception as e:
        print(f"Failed to apply label: {e}")
        return False





import argparse
import asyncio
from gmail_service import GmailService

def main():
    parser = argparse.ArgumentParser(description="Gmail CLI Tool")
    parser.add_argument('--unread', action='store_true', help='List unread messages')
    parser.add_argument('--read', metavar='MESSAGE_ID', help='Mark a message as read')
    parser.add_argument('--label', nargs=2, metavar=('MESSAGE_ID', 'LABEL'), help='Apply a label to a message')
    parser.add_argument('--credentials', required=True, help='Path to service account credentials')

    args = parser.parse_args()
    service = GmailService(args.credentials)

    async def run():
        if args.unread:
            messages = await service.get_unread_messages()
            if not messages:
                print("No unread messages found.")
            else:
                for msg in messages:
                    print(f"ID: {msg['id']}")
        elif args.read:
            success = await service.mark_as_read(args.read)
            print("Marked as read." if success else "Failed to mark as read.")
        elif args.label:
            message_id, label = args.label
            success = await service.apply_label(message_id, label)
            print("Label applied." if success else "Failed to apply label.")

    asyncio.run(run())

'''

