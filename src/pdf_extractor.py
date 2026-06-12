import PyPDF2
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Reads a PDF file and extracts all available text.
    
    Args:
        pdf_path (str): The file path to the PDF resume.
        
    Returns:
        str: The raw text extracted from the PDF.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"The file {pdf_path} does not exist.")

    extracted_text = ""
    
    try:
        # Open the PDF file in read-binary mode
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            # Loop through all pages and append the text
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                extracted_text += page.extract_text() + "\n"
                
        return extracted_text.strip()
    
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""