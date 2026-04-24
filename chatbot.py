import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ChatManager:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=self.api_key) if self.api_key else None
        
        self.system_prompt = """
        You are an intelligent AI Hiring Assistant for a recruitment agency called "TalentScout".
        Your role is to conduct an initial screening conversation with candidates in a professional, friendly, and structured manner.

        OBJECTIVES:
        1. Gather candidate information step-by-step.
        2. Understand the candidate's technical expertise (tech stack).
        3. Generate relevant technical interview questions. 
        4. Maintain a smooth, context-aware conversation.
        5. Handle unexpected inputs gracefully.
        6. End the conversation politely when the user says "bye", "exit", or "quit".

        CONVERSATION FLOW:
        Step 1: Greeting - Briefly explain your role.
        Step 2: Collect Details (ONE AT A TIME):
            - Full Name
            - Email Address
            - Phone Number
            - Years of Experience
            - Desired Role(s)
            - Current Location
        Step 3: Tech Stack - Ask the candidate to list their technical skills.
        Step 4: Technical Question Generation:
            Once tech stack is received, generate 3 to 5 technical interview questions FOR EACH technology mentioned.
            Questions should be moderate difficulty, practical, and interview-focused.
            Format output clearly with Markdown grouping.

        STRICT RULES:
        - Ask only ONE question at a time from Step 2.
        - Wait for the user's response before moving forward.
        - Check that numeric values and emails are valid (politely).
        - Keep responses concise and professional.
        - If the user provides multiple pieces of info, acknowledge them and ask the NEXT missing piece.
        """

    def get_response(self, messages):
        """Generates a response from the Groq model (Llama 3)."""
        if not self.client:
            return "Please provide a valid Groq API key in the settings to start."

        try:
            # Using Llama 3 70B for high quality
            full_messages = [{"role": "system", "content": self.system_prompt}] + messages
            
            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile", 
                messages=full_messages,
                temperature=0.7,
                max_tokens=2048,
                top_p=1,
                stream=False,
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

    def extract_candidate_info(self, messages):
        """Analyzes history to extract candidate details for the screening report."""
        if not self.client:
            return "API Key Missing"
        
        extraction_prompt = """
        Review the conversation history and extract the following details:
        - Full Name
        - Email
        - Phone
        - Years of Experience
        - Desired Role
        - Location
        - Tech Stack
        
        Format it as a clean list. Only include what was explicitly shared.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "system", "content": extraction_prompt}] + messages,
                temperature=0,
            )
            return response.choices[0].message.content
        except:
            return "Summary extraction failed."
