
from typing import List
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os


class GoogleSheetsService:
    SCOPES = [
        'https://www.googleapis.com/auth/spreadsheets'
    ]

    def __init__(self, credentials_path=None, token_path=None):
        if credentials_path is None:
            credentials_path = os.getenv(
                'GOOGLE_SHEETS_CREDENTIALS_PATH') or 'googleSheetsCredentials.json'
        if token_path is None:
            token_path = os.getenv('GOOGLE_SHEETS_TOKEN_PATH') or 'googleSheetsToken.json'
        self.credentials = self._load_credentials(credentials_path, token_path)
        self.service = self._build_service()

    def get_values_from_sheet(self, sheetId: str, cellRange: str) -> List[any]:
        sheet = self.service.spreadsheets().values() \
            .get(spreadsheetId = sheetId, range= cellRange) \
            .execute()
        values =  sheet.get("values", [])
        return values
    
    def set_labels(self,  sheetId: str, row_labels: List[str], sheetName: str = 'Sheet1'):
        try:
            sheet = self.service.spreadsheets().values() \
                .update(
                    spreadsheetId = sheetId,
                    range= f'{sheetName}!A1',
                    valueInputOption = 'RAW',
                    body = {
                        'values': [row_labels]
                    }
                ) \
                .execute()
        except Exception as e:
            pass
    
    def append_row(self,  sheetId: str, row_data: List[str], sheetName: str = 'Sheet1'):
        try:
            sheet = self.service.spreadsheets().values() \
                .append(
                    spreadsheetId = sheetId,
                    range= f'{sheetName}!A1',
                    valueInputOption = 'RAW',
                    body = {
                        'majorDimension': 'ROWS',
                        'values': [row_data]
                    }
                ) \
                .execute()
            values =  sheet.get("values", [])
        except Exception as e:
            pass
     
    def _load_credentials(self, credentials_path: str, token_path: str):
        credentials: Credentials = None

        if token_path and os.path.exists(token_path):
            credentials = Credentials.from_authorized_user_file(
                token_path, scopes=GoogleSheetsService.SCOPES
            )

        if not credentials or not credentials.valid:
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path, GoogleSheetsService.SCOPES
            )

            credentials = flow.run_local_server(port=0)
            if token_path:
                with open(token_path, 'w') as token_file:
                    token_file.write(credentials.to_json())

        return credentials
    
    def _build_service(self):
        return build('sheets', 'v4', credentials=self.credentials)