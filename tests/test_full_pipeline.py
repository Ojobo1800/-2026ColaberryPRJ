import os
import pytest
import asyncio

from app.pipelines.process_classified_email_pipeline import ProcessClassifiedEmailPipeline
from app.pipelines.process_unread_emails_pipline import proccess_unread_emails

class TestClassifiedEmailPipeline:
    @pytest.mark.asyncio
    async def test_process_unread_emails_pipline(self):
        process_classified_email_pipeline = ProcessClassifiedEmailPipeline(
            "15ss3R8gcfeepBwfVwt-tHBM69icFQLMV_9ppfMi9cg4"
        )
        await proccess_unread_emails(process_classified_email_pipeline.process_classified_email)