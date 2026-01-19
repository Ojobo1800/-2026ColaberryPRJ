import os
import pytest
import asyncio

from app.pipelines.process_classified_email_pipeline import ProcessClassifiedEmailPipeline

class TestClassifiedEmailPipeline:
    @pytest.mark.asyncio
    async def test_process_unread_emails_pipline(self):
        email_id = ''
        email_subject = ''
        email_content = '''
        Hello jude we want to set up a date foe an interview. 
        '''
        email_classification = ''

        process_classified_email_pipeline = ProcessClassifiedEmailPipeline(
            "15ss3R8gcfeepBwfVwt-tHBM69icFQLMV_9ppfMi9cg4"
        )
        await process_classified_email_pipeline.process_classified_email(
            email_id, email_subject, email_content, email_classification
        )