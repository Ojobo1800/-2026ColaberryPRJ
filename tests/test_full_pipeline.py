import os
import pytest

from app.pipelines.process_classified_email_pipeline import ProcessClassifiedEmailPipeline
from app.pipelines.process_unread_emails_pipeline import process_unread_emails

class TestClassifiedEmailPipeline:
    @pytest.mark.asyncio
    async def test_process_unread_emails_pipeline(self):
        process_classified_email_pipeline = ProcessClassifiedEmailPipeline(
            os.getenv("GOOGLE_TEST_SHEET_ID")
        )
        await process_unread_emails(process_classified_email_pipeline.process_classified_email)
