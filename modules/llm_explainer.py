"""
LLM integration for detailed clause explanations and recommendations
Uses Claude or GPT-4 for legal reasoning
"""
import json
from typing import Dict, List, Optional, Tuple
import logging

try:
    import anthropic
except ImportError:
    anthropic = None

try:
    import openai
except ImportError:
    openai = None

from config import LLM_PROVIDER, LLM_MODEL, ANTHROPIC_API_KEY, OPENAI_API_KEY

logger = logging.getLogger(__name__)


class LLMExplainer:
    """Interfaces with LLM for clause explanations and advice"""

    def __init__(self):
        self.provider = LLM_PROVIDER
        self.model = LLM_MODEL

        if self.provider == "anthropic":
            if not anthropic:
                raise ImportError("anthropic package not installed: pip install anthropic")
            self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

        elif self.provider == "openai":
            if not openai:
                raise ImportError("openai package not installed: pip install openai")
            openai.api_key = OPENAI_API_KEY

        self.max_tokens = 1500

    def explain_clause(
        self,
        clause_text: str,
        clause_category: str,
        plain_language: bool = True
    ) -> Dict[str, str]:
        """
        Explain a contract clause in simple business language
        
        Args:
            clause_text: The clause text to explain
            clause_category: Category of the clause
            plain_language: Whether to use simple business language
            
        Returns:
            Dictionary with explanation, implications, and recommendations
        """
        system_prompt = """You are a legal expert explaining contract clauses to small business owners 
        in India. Explain in simple, non-technical language. Focus on:
        1. What this clause means (in plain English)
        2. Key implications for the business
        3. Potential risks
        4. Suggested negotiation points
        
        Keep explanations concise but comprehensive."""

        user_prompt = f"""Explain this {clause_category} clause from a contract to a small business owner:

"{clause_text}"

Provide:
1. Plain language explanation (max 100 words)
2. Key implications (2-3 bullet points)
3. Potential risks (2-3 bullet points)
4. Negotiation suggestions (2-3 bullet points)"""

        try:
            if self.provider == "anthropic":
                response = self._call_claude(system_prompt, user_prompt)
            else:
                response = self._call_gpt4(system_prompt, user_prompt)

            # Parse response
            result = self._parse_llm_response(response)
            result["clause_category"] = clause_category

            return result

        except Exception as e:
            logger.error(f"Error explaining clause: {e}")
            return {
                "error": str(e),
                "clause_category": clause_category,
                "fallback": f"Could not process with LLM. Category: {clause_category}"
            }

    def identify_unfavorable_terms(
        self,
        clause_text: str,
        contract_type: str
    ) -> Dict[str, any]:
        """
        Identify unfavorable terms in a clause
        
        Args:
            clause_text: The clause text
            contract_type: Type of contract
            
        Returns:
            Dictionary with unfavorable terms and suggestions
        """
        system_prompt = """You are a contract law expert for Indian SMEs. Identify unfavorable 
        business terms and suggest improvements. Be specific and practical."""

        user_prompt = f"""Review this {contract_type} clause for unfavorable terms:

"{clause_text}"

Identify:
1. Any unfavorable provisions for a small business
2. Why they're unfavorable
3. Specific alternative wording
4. Negotiation strategy"""

        try:
            if self.provider == "anthropic":
                response = self._call_claude(system_prompt, user_prompt)
            else:
                response = self._call_gpt4(system_prompt, user_prompt)

            return {
                "original_clause": clause_text,
                "contract_type": contract_type,
                "analysis": response,
                "timestamp": self._get_timestamp()
            }

        except Exception as e:
            logger.error(f"Error identifying unfavorable terms: {e}")
            return {"error": str(e)}

    def generate_simplified_summary(
        self,
        contract_text: str,
        contract_type: str,
        max_length: int = 500
    ) -> str:
        """
        Generate a simplified summary of the entire contract
        
        Args:
            contract_text: Full contract text
            contract_type: Type of contract
            max_length: Maximum length of summary
            
        Returns:
            Simplified contract summary
        """
        # For long contracts, use first N chars to avoid token limits
        contract_excerpt = contract_text[:5000] if len(contract_text) > 5000 else contract_text

        system_prompt = """You are a legal expert summarizing contracts for small business owners 
        in India in simple language. Provide a 2-3 paragraph overview covering:
        - What is this contract about
        - Key obligations for each party
        - Important dates/amounts
        - Critical conditions"""

        user_prompt = f"""Summarize this {contract_type} in simple business language for an Indian SME owner:

{contract_excerpt}

Provide a max {max_length} character summary."""

        try:
            if self.provider == "anthropic":
                response = self._call_claude(system_prompt, user_prompt)
            else:
                response = self._call_gpt4(system_prompt, user_prompt)

            return response[:max_length]

        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return f"Error generating summary: {str(e)}"

    def suggest_negotiation_strategy(
        self,
        unfavorable_clauses: List[Dict],
        contract_type: str,
        party_name: str = "Your Company"
    ) -> str:
        """
        Suggest negotiation strategy based on unfavorable clauses
        
        Args:
            unfavorable_clauses: List of unfavorable clauses
            contract_type: Type of contract
            party_name: Name of the party
            
        Returns:
            Negotiation strategy recommendation
        """
        clauses_summary = "\n".join([
            f"- {c.get('unfavorable_aspect')}: {c.get('text')[:100]}..."
            for c in unfavorable_clauses[:5]
        ])

        system_prompt = """You are an expert contract negotiator specializing in Indian SME business deals. 
        Provide practical negotiation strategies that are realistic and business-focused."""

        user_prompt = f"""Suggest a negotiation strategy for this {contract_type} with {len(unfavorable_clauses)} 
        unfavorable clauses for {party_name}:

Key unfavorable clauses:
{clauses_summary}

Provide:
1. Priority areas to negotiate (3-5)
2. Specific talking points
3. Alternative proposals
4. Fallback positions"""

        try:
            if self.provider == "anthropic":
                response = self._call_claude(system_prompt, user_prompt)
            else:
                response = self._call_gpt4(system_prompt, user_prompt)

            return response

        except Exception as e:
            logger.error(f"Error generating negotiation strategy: {e}")
            return f"Error: {str(e)}"

    def generate_alternative_clause(
        self,
        original_clause: str,
        clause_category: str,
        tone: str = "balanced"
    ) -> str:
        """
        Generate an alternative, more favorable clause wording
        
        Args:
            original_clause: Original clause text
            clause_category: Category of clause
            tone: "balanced", "business_friendly", or "vendor_friendly"
            
        Returns:
            Alternative clause wording
        """
        tone_description = {
            "balanced": "fair and balanced for both parties",
            "business_friendly": "more favorable to the buyer/client",
            "vendor_friendly": "more favorable to the vendor/supplier"
        }.get(tone, "balanced")

        system_prompt = f"""You are an expert contract drafter for Indian businesses. 
        Draft a clear, professional {tone_description} contract clause."""

        user_prompt = f"""Rewrite this {clause_category} clause to be {tone_description}:

Original: "{original_clause}"

Provide an improved version that:
1. Is clear and specific
2. Protects both parties fairly (in {tone} manner)
3. Uses standard legal language
4. Includes specific conditions where needed
5. Includes measurement/enforcement mechanisms"""

        try:
            if self.provider == "anthropic":
                response = self._call_claude(system_prompt, user_prompt)
            else:
                response = self._call_gpt4(system_prompt, user_prompt)

            return response

        except Exception as e:
            logger.error(f"Error generating alternative clause: {e}")
            return f"Error: {str(e)}"

    def _call_claude(self, system_prompt: str, user_prompt: str) -> str:
        """Call Claude API"""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )
            return message.content[0].text

        except Exception as e:
            logger.error(f"Claude API error: {e}")
            raise

    def _call_gpt4(self, system_prompt: str, user_prompt: str) -> str:
        """Call GPT-4 API"""
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                max_tokens=self.max_tokens,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            return response.choices[0].message.content

        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise

    def _parse_llm_response(self, response: str) -> Dict:
        """Parse LLM response into structured format"""
        sections = {
            "explanation": "",
            "implications": [],
            "risks": [],
            "recommendations": []
        }

        lines = response.split('\n')
        current_section = None

        for line in lines:
            line = line.strip()

            if "explanation" in line.lower() or "what this" in line.lower():
                current_section = "explanation"
            elif "implication" in line.lower() or "key implication" in line.lower():
                current_section = "implications"
            elif "risk" in line.lower() or "potential risk" in line.lower():
                current_section = "risks"
            elif "suggestion" in line.lower() or "negotiation" in line.lower():
                current_section = "recommendations"
            elif line and current_section:
                if current_section == "explanation":
                    sections["explanation"] += line + " "
                else:
                    # Remove bullet points and numbering
                    cleaned = line.lstrip('- •*123456789.)')
                    if cleaned:
                        sections[current_section].append(cleaned)

        # Clean up
        sections["explanation"] = sections["explanation"].strip()
        for key in ["implications", "risks", "recommendations"]:
            sections[key] = list(set(sections[key]))[:3]  # Unique, max 3

        return sections

    @staticmethod
    def _get_timestamp() -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
