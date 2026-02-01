import os
from email.message import EmailMessage
import pytest

from app.services.gmail_service import GmailService

@pytest.fixture
def gmail_service_fixture():
    return GmailService()

class TestCreateEmailSamples:
    @pytest.mark.asyncio
    async def test_create_sample_emails(self, gmail_service_fixture: GmailService):
        # Create message
        message = EmailMessage()
        message['To'] = os.getenv('SCHOOL_EMAIL_ADDR')
        message['From'] = 'employer@testemployer.com'
        message['Subject'] = 'Open Position Available Notice!'
        message.set_content("This is a test email sent via Gmail API!")

        await gmail_service_fixture.send_email_message(message)
        assert True