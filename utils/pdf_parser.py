"""
PDF Parser Utility
Extracts text content from PDF resumes
"""

import PyPDF2
from typing import Optional
import io


class PDFParser:
    """Handles PDF text extraction for resume analysis"""
    
    @staticmethod
    def extract_text_from_pdf(pdf_file) -> Optional[str]:
        """
        Extract text content from a PDF file
        
        Args:
            pdf_file: File object (UploadedFile from Streamlit or file path)
            
        Returns:
            Extracted text as string, or None if extraction fails
        """
        try:
            # Handle both file paths and file objects
            if isinstance(pdf_file, str):
                with open(pdf_file, 'rb') as file:
                    return PDFParser._extract_from_file_object(file)
            else:
                return PDFParser._extract_from_file_object(pdf_file)
                
        except Exception as e:
            print(f"Error extracting text from PDF: {str(e)}")
            return None
    
    @staticmethod
    def _extract_from_file_object(file_obj) -> str:
        """
        Internal method to extract text from a file object
        
        Args:
            file_obj: File object to extract text from
            
        Returns:
            Extracted text as string
        """
        pdf_reader = PyPDF2.PdfReader(file_obj)
        text_content = []
        
        # Extract text from each page
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            if text:
                text_content.append(text)
        
        # Join all pages with newlines
        full_text = "\n\n".join(text_content)
        
        return full_text.strip()
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize extracted text
        
        Args:
            text: Raw extracted text
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        lines = [line.strip() for line in text.split('\n')]
        lines = [line for line in lines if line]
        
        # Join lines with single newline
        cleaned = '\n'.join(lines)
        
        return cleaned
    
    @staticmethod
    def extract_and_clean(pdf_file) -> Optional[str]:
        """
        Extract and clean text from PDF in one step
        
        Args:
            pdf_file: PDF file object or path
            
        Returns:
            Cleaned extracted text
        """
        text = PDFParser.extract_text_from_pdf(pdf_file)
        if text:
            return PDFParser.clean_text(text)
        return None


# Convenience function for direct import
def parse_resume_pdf(pdf_file) -> Optional[str]:
    """
    Convenience function to extract and clean text from resume PDF
    
    Args:
        pdf_file: PDF file object or path
        
    Returns:
        Cleaned extracted text
    """
    return PDFParser.extract_and_clean(pdf_file)
