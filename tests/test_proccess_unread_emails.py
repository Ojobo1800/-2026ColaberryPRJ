import os
import pytest
import asyncio

from app.pipelines.process_unread_emails_pipline import proccess_unread_emails

class TestProccessUnreadEmails:
    @pytest.mark.asyncio
    async def test_process_unread_emails_pipline(self):
        await proccess_unread_emails()