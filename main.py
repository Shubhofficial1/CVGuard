import pdfplumber
import re

# STEP 1: Extract text from PDF
def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    print(text)
    return text

# STEP 2: Extract email using regex
def extract_email(text):
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    match = re.search(pattern, text)
    return match.group() if match else "Not Found"

# STEP 3: Extract phone number
def extract_phone(text):
    pattern = r'(\+?\d[\d -]{8,}\d)'
    match = re.search(pattern, text)
    return match.group() if match else "Not Found"

# MAIN FUNCTION
if __name__ == "__main__":
    file_path = "resume.pdf"  
    text = extract_text_from_pdf(file_path)

    email = extract_email(text)
    phone = extract_phone(text)

    print("Email:", email)
    print("Phone:", phone)