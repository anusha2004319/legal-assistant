"""
Core NLP module for contract analysis
Handles contract classification, clause extraction, entity recognition
"""
import re
from typing import Dict, List, Tuple, Optional
import logging
from collections import defaultdict

try:
    import spacy
    from spacy.matcher import PhraseMatcher
except ImportError:
    spacy = None

try:
    import nltk
    from nltk.tokenize import sent_tokenize, word_tokenize
    from nltk.corpus import stopwords
except ImportError:
    nltk = None

from config import CONTRACT_TYPES, CLAUSE_CATEGORIES, CLAUSE_RISK_KEYWORDS
from utils.text_normalizer import TextNormalizer

logger = logging.getLogger(__name__)


class ContractAnalyzer:
    """Main contract analysis engine using NLP"""

    def __init__(self):
        self.contract_types = CONTRACT_TYPES
        self.clause_categories = CLAUSE_CATEGORIES
        self.risk_keywords = CLAUSE_RISK_KEYWORDS
        self.normalizer = TextNormalizer()

        # Initialize spaCy if available
        self.nlp = None
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except Exception as e:
            logger.warning(f"spaCy model not loaded: {e}")

        # Download NLTK data if needed
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)

    def analyze_contract(self, text: str, contract_name: str = None) -> Dict:
        """
        Comprehensive contract analysis
        
        Args:
            text: Contract text
            contract_name: Optional contract name
            
        Returns:
            Dictionary with analysis results
        """
        # Normalize text
        normalized_text, language = self.normalizer.normalize_text(text)

        # Classify contract type
        contract_type, confidence = self.classify_contract_type(text)

        # Extract clauses
        clauses = self.extract_clauses(text)

        # Extract entities
        entities = self.extract_entities(text)

        # Identify obligations, rights, prohibitions
        obligations = self.extract_obligations(text)
        rights = self.extract_rights(text)
        prohibitions = self.extract_prohibitions(text)

        # Detect ambiguities
        ambiguities = self.detect_ambiguities(text)

        # Get risk keywords and high-risk terms
        high_risk_terms = self.identify_risk_terms(text)

        return {
            "contract_name": contract_name,
            "contract_type": contract_type,
            "type_confidence": confidence,
            "language": language,
            "clauses": clauses,
            "entities": entities,
            "obligations": obligations,
            "rights": rights,
            "prohibitions": prohibitions,
            "ambiguities": ambiguities,
            "high_risk_terms": high_risk_terms,
            "text_length": len(text),
            "word_count": len(text.split())
        }

    def classify_contract_type(self, text: str) -> Tuple[str, float]:
        """
        Classify the type of contract
        
        Args:
            text: Contract text
            
        Returns:
            Tuple of (contract_type, confidence_score)
        """
        text_lower = text.lower()
        scores = {}

        # Keywords for each contract type
        keywords = {
            "employment": [
                "employment", "employee", "employer", "salary", "compensation",
                "termination", "severance", "benefits", "duties", "position"
            ],
            "vendor": [
                "vendor", "supplier", "purchase", "order", "delivery",
                "payment terms", "quotation", "invoice", "goods", "services"
            ],
            "lease": [
                "lease", "lessor", "lessee", "rent", "rental", "property",
                "premises", "tenancy", "occupancy", "deposit"
            ],
            "partnership": [
                "partnership", "partner", "partnership deed", "equity",
                "capital contribution", "profit sharing", "dissolution"
            ],
            "service": [
                "service", "provider", "client", "deliverables", "performance",
                "service level", "support", "maintenance", "operations"
            ],
            "nda": [
                "confidential", "nda", "non-disclosure", "trade secret",
                "proprietary", "disclosure", "obligation to maintain"
            ],
            "ip_license": [
                "license", "intellectual property", "ip", "patent", "trademark",
                "copyright", "rights", "usage rights", "royalty"
            ]
        }

        for contract_type, keywords_list in keywords.items():
            score = sum(1 for kw in keywords_list if kw in text_lower)
            scores[contract_type] = score

        # Find best match
        best_type = max(scores, key=scores.get)
        total_score = sum(scores.values())
        confidence = scores[best_type] / total_score if total_score > 0 else 0

        return best_type, confidence

    def extract_clauses(self, text: str) -> List[Dict]:
        """
        Extract and categorize clauses from contract
        
        Args:
            text: Contract text
            
        Returns:
            List of clauses with categories
        """
        clauses = []
        
        # Split into sentences/paragraphs
        sentences = self.normalizer.segment_sentences(text)

        clause_patterns = {
            "payment": [
                r"payment\s+terms?", r"invoice", r"due date", r"payment method",
                r"net \d+", r"payment schedule", r"price", r"fees?"
            ],
            "delivery": [
                r"deliver", r"delivery date", r"performance", r"shall provide",
                r"services", r"deliverables", r"completion", r"timeline"
            ],
            "warranty": [
                r"warrant", r"representation", r"guarantee", r"as is",
                r"merchantability", r"fitness for", r"disclaimer"
            ],
            "liability": [
                r"liability", r"liable", r"indemnif", r"damages",
                r"limitation of liability", r"consequential damages"
            ],
            "termination": [
                r"terminat", r"cancel", r"discontinu", r"end",
                r"termination date", r"termination for cause"
            ],
            "confidentiality": [
                r"confidential", r"nda", r"non-disclosure", r"proprietary",
                r"trade secret", r"disclosure"
            ],
            "intellectual_property": [
                r"intellectual property", r"ip", r"patent", r"trademark",
                r"copyright", r"ownership", r"rights"
            ],
            "dispute_resolution": [
                r"dispute", r"arbitration", r"mediation", r"litigation",
                r"governing law", r"jurisdiction"
            ],
            "force_majeure": [
                r"force majeure", r"act of god", r"unforeseen", r"unforeseeable"
            ],
            "renewal": [
                r"renewal", r"renew", r"extension", r"extend",
                r"auto-renew", r"automatic renewal"
            ]
        }

        clause_id = 0
        for sentence_idx, sentence in enumerate(sentences):
            sentence_lower = sentence.lower()

            for category, patterns in clause_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, sentence_lower, re.IGNORECASE):
                        clauses.append({
                            "id": clause_id,
                            "category": category,
                            "text": sentence.strip(),
                            "sentence_position": sentence_idx,
                            "length": len(sentence)
                        })
                        clause_id += 1
                        break  # Avoid duplicates for same clause

        return clauses

    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract named entities (parties, dates, amounts, jurisdiction)
        
        Args:
            text: Contract text
            
        Returns:
            Dictionary of entity types and values
        """
        entities = {
            "parties": [],
            "dates": [],
            "amounts": [],
            "jurisdiction": [],
            "email": [],
            "phone": [],
            "addresses": []
        }

        # Extract parties (usually defined at start)
        party_pattern = r"(?:between|from|by and|by)\s+([A-Z][A-Za-z\s&,\.]+?)(?:\s+and|\s+,|$)"
        parties = re.findall(party_pattern, text[:1000])
        entities["parties"] = [p.strip() for p in parties if len(p.strip()) > 2]

        # Extract dates
        date_pattern = r"\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{4}-\d{1,2}-\d{1,2}"
        dates = re.findall(date_pattern, text)
        entities["dates"] = list(set(dates))

        # Extract amounts
        amounts = re.findall(r"[\$₹€]\s*(\d+(?:,\d{3})*(?:\.\d+)?)", text)
        entities["amounts"] = [a.replace(',', '') for a in amounts]

        # Extract jurisdiction/governing law
        juris_pattern = r"(?:governed by|laws? of|jurisdiction\s+of)\s+([A-Z][A-Za-z\s]+?)(?:\.|,|;|$)"
        jurisdictions = re.findall(juris_pattern, text)
        entities["jurisdiction"] = list(set(j.strip() for j in jurisdictions))

        # Extract emails
        email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"
        emails = re.findall(email_pattern, text)
        entities["email"] = list(set(emails))

        # Extract phone numbers
        phone_pattern = r"(?:\+\d{1,3}[-.\s]?)?\d{3,}[-.\s]?\d{3,}[-.\s]?\d{4}"
        phones = re.findall(phone_pattern, text)
        entities["phone"] = list(set(phones))

        # Extract addresses (simplified)
        address_pattern = r"(?:address|office|premises?)[\s:]+([^.;,\n]+)"
        addresses = re.findall(address_pattern, text, re.IGNORECASE)
        entities["addresses"] = [a.strip() for a in addresses if len(a.strip()) > 5]

        return entities

    def extract_obligations(self, text: str) -> List[Dict]:
        """
        Extract obligations from contract
        
        Args:
            text: Contract text
            
        Returns:
            List of obligations
        """
        obligations = []
        obligation_keywords = [
            "shall", "must", "required to", "undertakes", "agrees to",
            "obligated to", "commits to", "will"
        ]

        sentences = self.normalizer.segment_sentences(text)

        for idx, sentence in enumerate(sentences):
            for keyword in obligation_keywords:
                if re.search(rf"\b{keyword}\b", sentence, re.IGNORECASE):
                    obligations.append({
                        "text": sentence.strip(),
                        "keyword": keyword,
                        "position": idx,
                        "type": "obligation"
                    })
                    break

        return obligations

    def extract_rights(self, text: str) -> List[Dict]:
        """
        Extract rights from contract
        
        Args:
            text: Contract text
            
        Returns:
            List of rights
        """
        rights = []
        rights_keywords = [
            "may", "has the right to", "entitled to", "may elect",
            "has the option to", "right to", "may terminate"
        ]

        sentences = self.normalizer.segment_sentences(text)

        for idx, sentence in enumerate(sentences):
            for keyword in rights_keywords:
                if re.search(rf"\b{keyword}\b", sentence, re.IGNORECASE):
                    rights.append({
                        "text": sentence.strip(),
                        "keyword": keyword,
                        "position": idx,
                        "type": "right"
                    })
                    break

        return rights

    def extract_prohibitions(self, text: str) -> List[Dict]:
        """
        Extract prohibitions from contract
        
        Args:
            text: Contract text
            
        Returns:
            List of prohibitions
        """
        prohibitions = []
        prohibition_keywords = [
            "shall not", "may not", "prohibited", "forbidden", "cannot",
            "not permitted", "not allowed"
        ]

        sentences = self.normalizer.segment_sentences(text)

        for idx, sentence in enumerate(sentences):
            for keyword in prohibition_keywords:
                if re.search(rf"\b{keyword}\b", sentence, re.IGNORECASE):
                    prohibitions.append({
                        "text": sentence.strip(),
                        "keyword": keyword,
                        "position": idx,
                        "type": "prohibition"
                    })
                    break

        return prohibitions

    def detect_ambiguities(self, text: str) -> List[Dict]:
        """
        Detect ambiguous or unclear terms
        
        Args:
            text: Contract text
            
        Returns:
            List of ambiguities
        """
        ambiguities = []
        ambiguous_patterns = [
            (r"\bas\s+soon\s+as\s+(?!possible)", "Vague timing: 'as soon as' without specifics"),
            (r"\breasonable\s+(?!fees|notice|time)", "Vague term: 'reasonable' without definition"),
            (r"\bapproximately|about|circa", "Imprecise amount or timing"),
            (r"\bmaterial\s+(?!change|breach)", "Undefined term: 'material'"),
            (r"\bprudent|prudence", "Subjective term: 'prudent'"),
            (r"\bgood\s+faith", "Subjective term: 'good faith'"),
            (r"\bcommercially\s+reasonable", "Undefined standard"),
        ]

        sentences = self.normalizer.segment_sentences(text)

        for idx, sentence in enumerate(sentences):
            for pattern, description in ambiguous_patterns:
                if re.search(pattern, sentence, re.IGNORECASE):
                    match = re.search(pattern, sentence, re.IGNORECASE)
                    ambiguities.append({
                        "position": idx,
                        "sentence": sentence.strip(),
                        "matched_text": match.group(0),
                        "issue": description,
                        "severity": "medium"
                    })

        return ambiguities

    def identify_risk_terms(self, text: str) -> List[Dict]:
        """
        Identify high-risk contract terms
        
        Args:
            text: Contract text
            
        Returns:
            List of identified risk terms
        """
        risk_terms = []

        sentences = self.normalizer.segment_sentences(text)

        for idx, sentence in enumerate(sentences):
            for term, risk_info in self.risk_keywords.items():
                if re.search(rf"\b{term}\b", sentence, re.IGNORECASE):
                    risk_terms.append({
                        "position": idx,
                        "term": term,
                        "risk_level": risk_info["risk"],
                        "category": risk_info["category"],
                        "sentence": sentence.strip()
                    })

        return risk_terms

    def find_clause_similarities(
        self,
        clause_text: str,
        comparison_clauses: List[str]
    ) -> List[Tuple[str, float]]:
        """
        Find similarity between clause and standard templates
        
        Args:
            clause_text: Clause to check
            comparison_clauses: List of standard clauses to compare against
            
        Returns:
            List of (clause, similarity_score)
        """
        similarities = []

        # Simple word-based similarity
        clause_words = set(clause_text.lower().split())

        for comparison_clause in comparison_clauses:
            comparison_words = set(comparison_clause.lower().split())

            if len(clause_words | comparison_words) == 0:
                similarity = 0
            else:
                intersection = len(clause_words & comparison_words)
                union = len(clause_words | comparison_words)
                similarity = intersection / union  # Jaccard similarity

            if similarity > 0.3:  # Only significant matches
                similarities.append((comparison_clause, similarity))

        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)

        return similarities[:5]  # Return top 5
