import os


from app.services.gmail_service import GmailService
from app.services.google_sheets_service import GoogleSheetsService
from app.services.openai_service import OpenAIService

MY_NAME = 'Test admin person'
MY_EMAIL = 'testadminaccount@testdomain.com'

SCHOOL_EMAIL_ADDR = 'judecolaberry24@gmail.com'
DEFAULT_CC = ''

EMAIL_FOLDERS_BASE_PATH =  os.getenv('EMAIL_FOLDER_PATH', 'emailCategories')

gmail_service: GmailService = GmailService('credentials.json')
openai_service: OpenAIService = OpenAIService()
google_sheets_service = GoogleSheetsService()

SQLALCHEMY_DATABASE_URL = os.getenv('SQLALCHEMY_DATABASE_URL') 

'''
    or (
        f'mssql+pyodbc:{server}/{database}?'
        f'driver={driver}&'
        f'UID={username}&'
        f'PWD={password}&'
#        f'TrustedConnection=yes'
    )
'''