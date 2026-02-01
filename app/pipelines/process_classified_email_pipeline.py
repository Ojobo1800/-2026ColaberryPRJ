
import datetime
import html
import json
import os
from pathlib import Path

from app.services.google_sheets_service import GoogleSheetsService
from app.services.openai_service import OpenAIService

class ProcessClassifiedEmailPipeline:
    def __init__(self, 
            sheetId: str, 
            openai_service: OpenAIService = None, 
            google_sheets_service: GoogleSheetsService = None
    ):
        self._sheetId = sheetId
        if openai_service is None:
            self._openai_service = OpenAIService()
        else:
            self._openai_service = openai_service
        if google_sheets_service is None:
            self._google_sheets_service = GoogleSheetsService()
        else:
            self._google_sheets_service = google_sheets_service

    async def process_classified_email(self, message_id, subject, email, email_classification: str = None):
        # extract the pertinent details for the email
        if not email_classification:
            email_classification = self._openai_service.classify_email(email).get('category', 'Other')

        # Save email in the corresponding folder
        if email_classification != 'Other':
            try:
                classification_path = Path(os.getenv('EMAIL_FOLDERS_BASE_PATH')).joinpath(email_classification)
                os.makedirs(classification_path, exist_ok=True)
                # json_path = classification_path.joinpath(message_id + '.json')
                # with open(json_path, 'x', encoding='utf-8') as f:
                #     json.dump(email, f, indent=2)
                msg_time_val = float(email['json']['internalDate'])/1000 # datetime.now() - file creation date
                msg_time = datetime.datetime.fromtimestamp(msg_time_val)
                msg_time_str = msg_time.strftime('%b_%d_%Y_%I-%M_%p')


                # edit me to change the email file name
                email_file_name =  f'{msg_time_str}.txt'

                email_path = classification_path.joinpath(email_file_name)
                with open(email_path, 'x', encoding='utf-8') as f:
                    doc = \
f'''
From: {(email.get('sender', '<unknown>'))}
To: {(email.get('recipient', '<unknown>'))}
Subject: {(email.get('subject', '<empty>'))}

{email['body']}
'''
                    f.write(doc)
            except Exception as e:
                raise e
        
        if self._openai_service.is_recruitment_category(email_classification):
            print(f"processing email: {email_classification}")
            email_details = self._openai_service.extract_details(email, email_classification)


            # use these details to update google spreadsheet
            row_data = list(email_details.values())
            self._google_sheets_service.append_row(self._sheetId, row_data)
        # else:
        #     print(f"skipping email: {email_classification}")