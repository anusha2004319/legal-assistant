"""
Document processing module for handling PDF, DOCX, and TXT files
"""
import os
from pathlib import Path
from typing import Tuple, Optional
import logging

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

try:
    from docx import Document
except ImportError:
    Document = None

from config import ALLOWED_FILE_TYPES, MAX_FILE_SIZE_MB


logger = logging.getLogger(__name__)


class DocumentProcessor:
    """Processes and extracts text from various document formats"""

    def __init__(self):
        self.allowed_types = ALLOWED_FILE_TYPES
        self.max_file_size = MAX_FILE_SIZE_MB * 1024 * 1024  # Convert to bytes

    def process_document(self, file_path: str) -> Tuple[str, str, dict]:
        """
        Process document and extract text
        
        Args:
            file_path: Path to the document
            
        Returns:
            Tuple of (extracted_text, file_type, metadata)
        """
        file_path = Path(file_path)

        # Validate file
        self._validate_file(file_path)

        # Extract text based on file type
        file_extension = file_path.suffix.lower()
        
        if file_extension == ".pdf":
            text, metadata = self._process_pdf(file_path)
        elif file_extension in [".docx", ".doc"]:
            text, metadata = self._process_docx(file_path)
        elif file_extension == ".txt":
            text, metadata = self._process_text(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")

        return text, file_extension, metadata

    def _validate_file(self, file_path: Path) -> None:
        """Validate file exists and meets requirements"""
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix.lower() not in self.allowed_types:
            raise ValueError(
                f"Unsupported file type. Allowed: {self.allowed_types}"
            )

        file_size = file_path.stat().st_size
        if file_size > self.max_file_size:
            raise ValueError(
                f"File too large. Max size: {self.max_file_size / (1024*1024):.1f}MB"
            )

    def _process_pdf(self, file_path: Path) -> Tuple[str, dict]:
        """Extract text from PDF"""
        if not pdfplumber:
            raise ImportError("pdfplumber not installed. Install with: pip install pdfplumber")

        text_content = []
        metadata = {
            "format": "pdf",
            "pages": 0,
            "file_name": file_path.name,
            "file_size_mb": file_path.stat().st_size / (1024 * 1024)
        }

        try:
            with pdfplumber.open(file_path) as pdf:
                metadata["pages"] = len(pdf.pages)
                
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        text_content.append(f"--- Page {page_num} ---\n{text}")
                        
            return "\n".join(text_content), metadata
            
        except Exception as e:
            logger.error(f"Error processing PDF: {e}")
            raise

    def _process_docx(self, file_path: Path) -> Tuple[str, dict]:
        """Extract text from DOCX/DOC"""
        if not Document:
            raise ImportError("python-docx not installed. Install with: pip install python-docx")

        metadata = {
            "format": "docx",
            "paragraphs": 0,
            "file_name": file_path.name,
            "file_size_mb": file_path.stat().st_size / (1024 * 1024)
        }

        try:
            doc = Document(file_path)
            text_content = []
            
            for para in doc.paragraphs:
                if para.text.strip():
                    text_content.append(para.text)
            
            metadata["paragraphs"] = len(doc.paragraphs)
            
            return "\n".join(text_content), metadata
            
        except Exception as e:
            logger.error(f"Error processing DOCX: {e}")
            raise

    def _process_text(self, file_path: Path) -> Tuple[str, dict]:
        """Extract text from TXT"""
        metadata = {
            "format": "txt",
            "file_name": file_path.name,
            "file_size_mb": file_path.stat().st_size / (1024 * 1024)
        }

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            metadata["lines"] = len(text.split('\n'))
            return text, metadata
            
        except UnicodeDecodeError:
            # Try alternative encoding
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    text = f.read()
                metadata["encoding"] = "latin-1"
                metadata["lines"] = len(text.split('\n'))
                return text, metadata
            except Exception as e:
                logger.error(f"Error processing TXT: {e}")
                raise

    @staticmethod
    def extract_text_chunks(
        text: str,
        chunk_size: int = 1000,
        overlap: int = 100
    ) -> list:
        """
        Split text into overlapping chunks for processing
        
        Args:
            text: Input text
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap
        
        return chunks

    @staticmethod
    def clean_text(text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Normalize line endings
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        # Remove special characters but keep punctuation
        import re
        text = re.sub(r'[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F-\x9F]', '', text)
        
        return text
