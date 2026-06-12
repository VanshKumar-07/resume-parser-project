import os
import json
import sys
from pdf_extractor import extract_text_from_pdf
from llm_parser import parse_resume_with_llm

def main():
    print("--- Starting Resume Parser Diagnostic ---")
    
    # 1. Check API Key
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY environment variable is missing!")
        print("Please run this command first in your terminal:")
        print("export GEMINI_API_KEY='your_actual_api_key'")
        return

    # 2. Dynamically locate the data folder relative to this file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.normpath(os.path.join(current_dir, "../data/sample_resume.pdf"))
    output_path = os.path.normpath(os.path.join(current_dir, "../outputs/parsed_resume.json"))
    
    print(f"[INFO] Looking for PDF at: {pdf_path}")
    
    # Check if the file actually exists before reading it
    if not os.path.exists(pdf_path):
        print(f"[ERROR] PDF file not found at the expected location!")
        print("Please make sure you have placed a file named 'sample_resume.pdf' inside your 'data' folder.")
        return

    # 3. Extract Text
    print("[INFO] Extracting text from PDF...")
    try:
        raw_text = extract_text_from_pdf(pdf_path)
        if not raw_text or raw_text.strip() == "":
            print("[ERROR] Text extraction returned empty string. The PDF might be scanned or corrupted.")
            return
    except Exception as e:
        print(f"[ERROR] Failed during PDF extraction phase: {e}")
        return
        
    print(f"[INFO] Successfully extracted {len(raw_text)} characters. Sending to Gemini...")
    
    # 4. Parse using LLM
    try:
        json_result = parse_resume_with_llm(raw_text, api_key)
        
        # Verify if we got a valid response
        if not json_result or json_result == "{}":
            print("[ERROR] LLM parser returned an empty JSON string.")
            return
            
        parsed_json = json.loads(json_result)
    except json.JSONDecodeError:
        print("[ERROR] Failed to parse the response from LLM into a valid JSON object.")
        print(f"Raw response received: {json_result}")
        return
    except Exception as e:
        print(f"[ERROR] Failed during LLM parsing phase: {e}")
        return
        
    # 5. Save Output securely
    try:
        # Ensure outputs directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w") as outfile:
            json.dump(parsed_json, outfile, indent=4)
        print(f"[SUCCESS] Parsed JSON successfully saved to: {output_path}")
    except Exception as e:
        print(f"[ERROR] Failed to save output file: {e}")

if __name__ == "__main__":
    main()