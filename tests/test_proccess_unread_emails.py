import os
import pytest
import asyncio

from app.pipelines.process_unread_emails_pipeline import process_unread_emails


class TestProccessUnreadEmails:
    @pytest.mark.asyncio
    async def test_process_unread_emails_pipline(self):
        await process_unread_emails()
