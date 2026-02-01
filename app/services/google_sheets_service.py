
from typing import List

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from app.services.google_token_service import defaultGoogleTokenService


class GoogleSheetsService:

    def __init__(self, credentials: Credentials = None):
        if credentials is None:
            credentials = defaultGoogleTokenService.credentials
        self.service = self._build_service(credentials)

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
     
    def _build_service(self, credentials: Credentials):
        return build('sheets', 'v4', credentials=credentials)