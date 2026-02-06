"""
Text normalization and multilingual support
Handles Hindi-English conversion and text normalization
"""
import re
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class TextNormalizer:
    """Normalizes text for NLP processing"""

    # Hindi to English transliteration map (Devanagari to Roman)
    HINDI_TO_ROMAN_MAP = {
        'ा': 'aa', 'ि': 'i', 'ी': 'ee', 'ु': 'u', 'ू': 'oo',
        'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au', 'ं': 'n', 'ः': 'h', 'ँ': 'n',
        'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ड': 'd',
        'च': 'ch', 'छ': 'chh', 'ज': 'j', 'झ': 'jh',
        'ट': 't', 'ठ': 'th', 'ड': 'd', 'ढ': 'dh',
        'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh',
        'न': 'n', 'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh',
        'म': 'm', 'य': 'y', 'र': 'r', 'ल': 'l',
        'व': 'w', 'श': 'sh', 'ष': 'sh', 'स': 's', 'ह': 'h',
        'ा': 'a', 'ि': 'i', 'ी': 'ee', 'ु': 'u', 'ू': 'oo'
    }

    # Legal term mappings
    LEGAL_ABBREVIATIONS = {
        'vs': 'versus',
        'co': 'company',
        'ltd': 'limited',
        'pvt': 'private',
        'inc': 'incorporated',
        'llp': 'limited liability partnership',
        'ops': 'operations',
        'mou': 'memorandum of understanding',
        'nda': 'non-disclosure agreement',
        'sla': 'service level agreement',
        'sow': 'statement of work',
        'ip': 'intellectual property',
        'ipr': 'intellectual property rights',
        'fyi': 'for your information',
        'tbd': 'to be determined',
        'ttb': 'time to be',
    }

    # Common legal term synonyms
    LEGAL_SYNONYMS = {
        'terminate': ['end', 'conclude', 'cancel', 'discontinue'],
        'indemnify': ['compensate', 'reimburse', 'hold harmless'],
        'liable': ['responsible', 'accountable'],
        'breach': ['violation', 'infringement', 'non-compliance'],
        'obligation': ['duty', 'responsibility', 'commitment'],
        'provision': ['clause', 'condition', 'term'],
        'hereof': ['of this'],
        'thereof': ['of that', 'of it'],
        'hereunder': ['under this'],
        'whereas': ['considering that'],
    }

    def __init__(self):
        self.abbreviations = self.LEGAL_ABBREVIATIONS.copy()
        self.synonyms = self.LEGAL_SYNONYMS.copy()

    def normalize_text(self, text: str, detect_language: bool = True) -> Tuple[str, str]:
        """
        Normalize text and detect/convert language if needed
        
        Args:
            text: Input text
            detect_language: Whether to detect language automatically
            
        Returns:
            Tuple of (normalized_text, detected_language)
        """
        # Detect language
        detected_lang = self.detect_language(text) if detect_language else 'en'

        # Convert Hindi to Roman if needed
        if detected_lang == 'hi':
            text = self.hindi_to_roman(text)
            detected_lang = 'en'  # Now in English form

        # Clean text
        text = self.clean_text(text)

        # Expand abbreviations
        text = self.expand_abbreviations(text)

        # Lowercase for processing
        text = text.lower()

        return text, detected_lang

    def detect_language(self, text: str) -> str:
        """
        Detect if text is Hindi or English
        
        Args:
            text: Input text
            
        Returns:
            Language code: 'en' or 'hi'
        """
        # Check for Devanagari characters (Hindi)
        hindi_pattern = re.compile(r'[\u0900-\u097F]')
        
        text_sample = text[:500]  # Check first 500 chars
        hindi_chars = hindi_pattern.findall(text_sample)
        
        if len(hindi_chars) > len(text_sample) * 0.3:  # More than 30% Hindi chars
            return 'hi'
        
        return 'en'

    def hindi_to_roman(self, text: str) -> str:
        """
        Transliterate Hindi (Devanagari) to Roman characters
        
        Args:
            text: Hindi text
            
        Returns:
            Romanized text
        """
        result = []
        
        for char in text:
            if char in self.HINDI_TO_ROMAN_MAP:
                result.append(self.HINDI_TO_ROMAN_MAP[char])
            else:
                result.append(char)
        
        return ''.join(result)

    def clean_text(self, text: str) -> str:
        """
        Clean text by removing unnecessary characters
        
        Args:
            text: Input text
            
        Returns:
            Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)

        # Remove control characters
        text = ''.join(c for c in text if ord(c) >= 32 or c in '\t\n')

        # Remove excessive punctuation
        text = re.sub(r'([.!?])\1{2,}', r'\1', text)

        return text.strip()

    def expand_abbreviations(self, text: str) -> str:
        """
        Expand legal abbreviations
        
        Args:
            text: Input text
            
        Returns:
            Text with expanded abbreviations
        """
        for abbr, expansion in self.abbreviations.items():
            # Case-insensitive replacement with word boundaries
            pattern = rf'\b{re.escape(abbr)}\b'
            text = re.sub(pattern, expansion, text, flags=re.IGNORECASE)

        return text

    def find_synonyms(self, word: str) -> List[str]:
        """
        Find synonyms for a legal term
        
        Args:
            word: Input word
            
        Returns:
            List of synonyms
        """
        word_lower = word.lower()

        # Check if word is a key
        if word_lower in self.synonyms:
            return self.synonyms[word_lower]

        # Check if word is in any synonym list
        for key, synonyms in self.synonyms.items():
            if word_lower in synonyms:
                return [key] + [s for s in synonyms if s != word_lower]

        return [word]

    def segment_sentences(self, text: str) -> List[str]:
        """
        Segment text into sentences
        
        Args:
            text: Input text
            
        Returns:
            List of sentences
        """
        # Split on common punctuation
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        # Filter empty sentences
        sentences = [s.strip() for s in sentences if s.strip()]

        return sentences

    def extract_definitions(self, text: str) -> Dict[str, str]:
        """
        Extract defined terms from contract
        
        Args:
            text: Contract text
            
        Returns:
            Dictionary of term definitions
        """
        definitions = {}

        # Pattern for "Term means..." or "Term shall mean..."
        pattern = r'"([^"]+?)"\s+(?:shall\s+)?means?\s+([^.!?]+)'
        
        matches = re.finditer(pattern, text, re.IGNORECASE)
        
        for match in matches:
            term = match.group(1).strip()
            definition = match.group(2).strip()
            definitions[term] = definition

        return definitions

    def identify_numbers(self, text: str) -> List[Tuple[str, float]]:
        """
        Extract numbers from text
        
        Args:
            text: Input text
            
        Returns:
            List of (raw_text, numeric_value)
        """
        # Pattern to match numbers with optional currency/units
        pattern = r'[\$₹€]?\s*(\d+(?:,\d{3})*(?:\.\d+)?)\s*(?:%|per|days?|months?|years?)?'
        
        matches = re.finditer(pattern, text)
        results = []

        for match in matches:
            raw_text = match.group(0)
            # Remove currency and units, parse number
            num_str = match.group(1).replace(',', '')
            try:
                value = float(num_str)
                results.append((raw_text, value))
            except ValueError:
                pass

        return results

    def normalize_dates(self, text: str) -> str:
        """
        Normalize date formats to ISO format (YYYY-MM-DD)
        
        Args:
            text: Input text
            
        Returns:
            Text with normalized dates
        """
        # DD-MM-YYYY or DD/MM/YYYY
        text = re.sub(
            r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b',
            lambda m: f'{m.group(3)}-{m.group(2)}-{m.group(1)}',
            text
        )

        # YYYY-MM-DD (keep as is)
        # MM-DD-YYYY to YYYY-MM-DD
        text = re.sub(
            r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b',
            lambda m: f'{m.group(3)}-{m.group(1)}-{m.group(2)}',
            text
        )

        return text
