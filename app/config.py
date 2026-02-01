import os

MY_NAME = 'Human resource Recruiter'
MY_EMAIL = 'testadminaccount@testdomain.com'

SCHOOL_EMAIL_ADDR = os.getenv('SCHOOL_EMAIL_ADDR')
DEFAULT_CC = ''

EMAIL_FOLDERS_BASE_PATH =  os.getenv('EMAIL_FOLDER_PATH', 'emailCategories')

SQLALCHEMY_DATABASE_URL = os.getenv('SQLALCHEMY_DATABASE_URL')