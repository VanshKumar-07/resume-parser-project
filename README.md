# AI-Powered Resume Parser

## Project Details
* **Intern ID:** [CITS3772]
* **Full Name:** [Vansh Kumar]
* **No. of Weeks:** 4

## Project Scope
This project is an AI-powered resume parsing tool designed to automate the initial screening of candidates. It utilizes `PyPDF2` to ingest unstructured PDF resumes and leverages Google's `gemini-2.5-flash` model via the `google-genai` SDK to perform Named Entity Recognition (NER) and structural extraction. The system reliably converts messy, free-form text into a strictly typed JSON schema containing the candidate's name, contact details, skills, experience, and education.

## Repository Structure
* `/data` - Place sample `sample_resume.pdf` files here.
* `/src` - Contains the Python extraction and API logic.
* `/outputs` - Stores the generated JSON outputs.
* `/docs` - Additional notes.

## Tech Stack
* Python 3
* PyPDF2
* Pydantic
* Google GenAI SDK (Gemini)

## Setup & Execution
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Get a free API key from Google AI Studio.
4. Set your API Key: `export GEMINI_API_KEY="your_api_key"`
5. Place a sample PDF in the `data/` folder named `sample_resume.pdf`.
6. Run the script: `cd src && python main.py`