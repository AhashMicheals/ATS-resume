import fitz
import re
from docx import Document

class ResumeParser:
    def __init__(self):
        self.text = ""
        
    def extract_text_from_pdf(self, file_path):
        """Extract text from PDF file"""
        try:
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                page_text = page.get_text()
                if isinstance(page_text, str):
                    text += page_text
            doc.close()
            return text
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    def extract_text_from_docx(self, file_path):
        """Extract text from DOCX file"""
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error parsing DOCX: {str(e)}")
    
    def parse_resume(self, file_path, file_type):
        """Parse resume based on file type"""
        if file_type == 'pdf':
            self.text = self.extract_text_from_pdf(file_path)
        elif file_type == 'docx':
            self.text = self.extract_text_from_docx(file_path)
        else:
            raise Exception("Unsupported file type. Only PDF and DOCX formats are supported.")
        
        return self.text
    
    def extract_email(self, text):
        """Extract email from resume text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None
    
    def extract_phone(self, text):
        """Extract phone number from resume text"""
        phone_pattern = r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]'
        phones = re.findall(phone_pattern, text)
        return phones[0] if phones else None
    
    def extract_name(self, text):
        """Extract name from resume (assumes name is in first few lines)"""
        lines = text.strip().split('\n')
        for line in lines[:5]:
            line = line.strip()
            if len(line) > 2 and len(line.split()) <= 4 and not any(char.isdigit() for char in line):
                if '@' not in line and not any(keyword in line.lower() for keyword in ['resume', 'cv', 'curriculum']):
                    return line
        return "Candidate"
