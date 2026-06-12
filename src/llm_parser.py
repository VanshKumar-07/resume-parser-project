import os
from pydantic import BaseModel, Field
from google import genai
from typing import List, Optional

# 1. Define the Schema we want the LLM to output
class Experience(BaseModel):
    company: str = Field(description="The name of the company")
    role: str = Field(description="The job title held")
    years: str = Field(description="The duration or years worked, e.g., '2020-2022'")

class Education(BaseModel):
    degree: str = Field(description="The degree obtained")
    institution: str = Field(description="The university or school name")

class ResumeSchema(BaseModel):
    name: str = Field(description="The full name of the candidate")
    email: Optional[str] = Field(description="The email address of the candidate")
    phone: Optional[str] = Field(description="The phone number of the candidate")
    skills: List[str] = Field(description="A list of technical and soft skills extracted")
    experience: List[Experience] = Field(description="List of past work experiences")
    education: List[Education] = Field(description="List of educational background")

def parse_resume_with_llm(resume_text: str, api_key: str) -> str:
    """
    Sends the raw resume text to the Gemini API and asks it to extract 
    information matching our Pydantic schema.
    """
    # Initialize the client with the provided API key
    client = genai.Client(api_key=api_key)
    
    # We use gemini-2.5-flash as it is fast and excellent at JSON extraction
    model_name = 'gemini-2.5-flash'
    
    prompt = f"""
    You are an expert HR recruitment assistant. 
    Extract the requested details from the following resume text.
    If a field is not found in the text, leave it empty or null.
    
    Resume Text:
    {resume_text}
    """
    
    try:
        # Generate the response, forcing the output to match our schema
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config={
                'response_mime_type': 'application/json',
                'response_schema': ResumeSchema,
                'temperature': 0.1 # Low temperature for more factual extraction
            },
        )
        return response.text
    except Exception as e:
        print(f"API Error: {e}")
        return "{}"