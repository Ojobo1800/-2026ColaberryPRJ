import asyncio
from datetime import datetime
import os

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from app.pipelines.process_classified_email_pipeline import ProcessClassifiedEmailPipeline
from app.pipelines.process_unread_emails_pipeline import process_unread_emails

async def scheduled_task():
    """An asynchronous task that runs on a schedule."""
    print(f"Tick! The async time is {datetime.now()}")    
    process_classified_email_pipeline = ProcessClassifiedEmailPipeline(
        os.getenv("GOOGLE_TEST_SHEET_ID"),
    )
    await process_unread_emails(process_classified_email_pipeline.process_classified_email)
    print("...Task complete")

async def main():
    # Create an AsyncIOScheduler instance
    scheduler = AsyncIOScheduler()
    
    # Schedule the async function to run every 3 seconds
    scheduler.add_job(scheduled_task, 'interval', seconds=3)
    
    # Schedule the async function at 6 am daily
    #trigger = CronTrigger(hour=6, minute=0, second=0)
    #scheduler.add_job(scheduled_task, trigger)
    
    # Start the scheduler
    scheduler.start()
    
    # Keep the main asyncio event loop running indefinitely
    print("Scheduler started. Press Ctrl+C to exit.")
    try:
        # This will run forever until a signal is received
        await asyncio.Event().wait() 
    except (KeyboardInterrupt, SystemExit):
        # Gracefully shut down the scheduler on exit
        scheduler.shutdown()

if __name__ == '__main__':
    # Run the main async function which starts the event loop
    asyncio.run(main())
