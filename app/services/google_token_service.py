import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

import base64

class GoogleTokenService:
    SCOPES = [
        'https://www.googleapis.com/auth/gmail.modify',
        'https://www.googleapis.com/auth/spreadsheets'
    ]

    def __init__(self, credentials_path=None, token_path=None):
        if credentials_path is None:
            credentials_path = os.getenv('GOOGLE_CREDENTIALS_PATH', 'credentials.json')
        if token_path is None:
            token_path = os.getenv('GOOGLE_TOKEN_PATH', 'token.json')
        self.credentials = self._load_credentials(credentials_path, token_path)
    
    def _load_credentials(self, credentials_path: str, token_path: str):
        credentials: Credentials = None

        if token_path and os.path.exists(token_path):
            credentials = Credentials.from_authorized_user_file(
                token_path, scopes=GoogleTokenService.SCOPES
            )

        if not credentials or not credentials.valid:
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path, GoogleTokenService.SCOPES
            )

            credentials = flow.run_local_server(port=0)
            if token_path:
                with open(token_path, 'w') as token_file:
                    token_file.write(credentials.to_json())

        return credentials
    
defaultGoogleTokenService = GoogleTokenService()