import os
import pytest
import asyncio

from app.services.google_sheets_service import GoogleSheetsService

test_values = {
     "student_name": "Jude O",
    "student_email": "jude.O@gmail.com",
    "company_name": "Abbott",
    "position_title": "Data Analyst",
    "interview_type": "Video",
    "interview_round": "Initial",
    "interview_date": "2025-10-15",
    "interview_time": "14:00",
    "interview_duration": "60 min",
    "interview_platform": "Zoom",
    "meeting_link": "https://zoom.us/j/123456789",
    "recruiter_name": "Sarah Johnson",
    "recruiter_email": "sarah.j@techcorp.com",
    "recruiter_phone": "555-123-4567",
    "action_required": "Confirm availability",
    "status": "Scheduled",
    "confidence_score": "0.99",
    "requires_manual_review": "FALSE",
    "special_instructions": "Bring resume",
    "notes": "First-round interview"
}
test_values_2 = {
     "student_name": "John Doe",
    "student_email": "john.doe@gmail.com",
    "company_name": "TechCorp",
    "position_title": "Data Analyst",
    "interview_type": "Video",
    "interview_round": "Initial",
    "interview_date": "2025-10-15",
    "interview_time": "14:00",
    "interview_duration": "60 min",
    "interview_platform": "Zoom",
    "meeting_link": "https://zoom.us/j/123456789",
    "recruiter_name": "Mathew Christopher",
    "recruiter_email": "Mathew.C@techcorp.com",
    "recruiter_phone": "555-123-4567",
    "action_required": "Confirm availability",
    "status": "Scheduled",
    "confidence_score": "0.95",
    "requires_manual_review": "FALSE",
    "special_instructions": "Bring portfolio",
    "notes": "First-round interview"
}
@pytest.fixture
def google_sheets_service() ->  GoogleSheetsService:
    return GoogleSheetsService()

class TestProccessUnreadEmails:
    @pytest.mark.asyncio
    async def test_create_service(self, google_sheets_service: GoogleSheetsService):
        assert True
    @pytest.mark.asyncio
    async def test_set_labels(self, google_sheets_service: GoogleSheetsService):
        sheetId = "15ss3R8gcfeepBwfVwt-tHBM69icFQLMV_9ppfMi9cg4"
        labels = list(test_values.keys())
        google_sheets_service.set_labels(
            sheetId, labels
        )
        assert True
    @pytest.mark.asyncio
    async def test_append_row(self, google_sheets_service: GoogleSheetsService):
        sheetId = "15ss3R8gcfeepBwfVwt-tHBM69icFQLMV_9ppfMi9cg4"
        row_data = list(test_values.values())
        google_sheets_service.append_row(
            sheetId, row_data
        )
        row_data = list(test_values_2.values())
        google_sheets_service.append_row(
            sheetId, row_data
        )
        assert True
    @pytest.mark.asyncio
    async def test_get_values_from_sheet(self, google_sheets_service: GoogleSheetsService):
        sheetId = "15ss3R8gcfeepBwfVwt-tHBM69icFQLMV_9ppfMi9cg4"
        cellRange = "Sheet1!A1:G10"
        values = google_sheets_service.get_values_from_sheet(sheetId, cellRange)
        assert values