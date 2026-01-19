import json
import openai
import os

class OpenAIService:
    EMAIL_CATEGORIES = [
        "Interview Request",
        "Interview Schedule",
        "Interview Reschedule",
        "Interview Cancelled",
        "Final Interview Scheduled",
        "Rejection",
        "Follow-up",
        "More Information Request",
        "Offer",
        "Background Check",
        "Technical Interview",
        "Phone Screen",
        'Base Camp',
        'Application Notification',
        'Interview Acknowledgement',
        "Other"  
    ]

    def __init__(self, api_key=self._get_openai_api_key()):
        self.client = openai.OpenAI(api_key=self._get_openai_api_key())

    def is_recruitment_category(self, email_classfication):
        return email_classfication in OpenAIService.EMAIL_CATEGORIES[:-1]

    def classify_email(self, email):

        subject = email.get('subject', '')
        body = email.get('body', '')

        prompt = f'''
            Categorize the following email based on its content into one of the following categories:
            {', '.join(OpenAIService.EMAIL_CATEGORIES)}.
            Please provide the category, confidence and reason in a JSON format.  Please make sure the category
            matches on of the categories given above.

            Subject: {subject}
            Body: {body}

            Please return a valid json format with no extra characters.
        '''

        try:
            response = self.client.responses.create(
                model='gpt-4.1', 
                input=prompt
            )

            completion_as_str = response.output_text.strip()
            completion = json.loads(completion_as_str)

            return completion
        except Exception as e:
            print(f"An error occured: {e}")
            return False

    def extract_details(self, email_content, email_classification):

        prompt = f'''
            Extract the following details from the email below and present them in a structured json format:
                - student_name
                - student_email
                - company_name
                - position_title
                - interview_type
                - interview_round
                - interview_date 
                - interview_time 
                - interview_duration
                - interview_platform
                - meeting_link
                - recruiter_name
                - recruiter_email
                - recruiter_phone 
                - action_required
                - status
                - confidence_score
                - requires_manual_review 
                - special_instructions
                - notes
            Email Content:
            {email_content}

            Please provide the output in a JSON format, do not include any extra characters or new lines.
        '''


        try:
            response = self.client.responses.create(
                model='gpt-4.1', 
                input=prompt

            )

            completion = response.output_text.strip().replace('\\n', '')
            parsed_resp = json.loads(completion)
            return parsed_resp
        except Exception as e:
            print(f"An error occured: {e}")
            return False

    def create_email_response(self,
            email: str, classification: str, 
            system_context = None, user_context = None
    ):
        
        gmail_from_name = email.get('sender_name', '')
        gmail_from_email = email.get('sender_email', '')
        gmail_to_name = email.get('recipient_name', '')
        gmail_to_email = email.get('recipient_email', '')
        gmail_subject = email.get('subject', '')
        gmail_body = email.get('body', '')

        
        system_message = f'''
            You are an AI assistant for a Job Recruitment company.
            Your job is to respond to customer emails in a professional, 
            helpful, and concise manner. The tone should be friendly and clear. 
            Write a response to the given email conversation. 
            Ensure the response is relevant to the email content and classification.
            {
                f"""
                    This is your current knowledge as an assistant. 
                    Adhere to these rules when creating your response:
                    
                    {system_context}
                """
                if system_context else ""
            }
        '''
        
        user_prompt = f'''

            {
                f"""
                    Here is some additional context to consider:
                    
                    {user_context}
                """
                if user_context else ""
            }

            Email Classification: {classification}
            Email Sender Name: {gmail_from_name}
            Email Sender Email: {gmail_from_email}
            Email Recipient Name: {gmail_to_name}
            Email Recipient Email: {gmail_to_email}
            Email Subject: {gmail_subject}

            Email Body:
            {gmail_body}

            Please write a professional response email.
            Respond only with the reply email body, nothing else.
            email:
        '''

        response = self.client.responses.create(
            model="gpt-4.1",
            input = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_prompt}
            ]
        )

        return response.output_text.strip()

    def isValidCategory(self, classification: str) -> bool:
        return classification in OpenAIService.EMAIL_CATEGORIES

    def _get_openai_api_key(self):
        return os.getenv('OPENAI_API_KEY')
    
if __name__ == "__main__":

    # connect to openai
    openai_service = OpenAIService()

    # clasify an email using GPT-4.1 into a collection of categories
    classification = openai_service.classify_email({
        "subject": 'Re: Salesforce Job',
        'body': 'Thank you for your interest, in the Salesforce position, but we will not be able to hire you at the current time'
    })

    print(f'email classification = {classification}')