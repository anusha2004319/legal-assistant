"""
Risk assessment module for contract analysis
Calculates risk scores at clause and contract levels
"""
from typing import Dict, List, Tuple, Optional
import logging
from datetime import datetime

from config import RISK_LEVELS, RISK_FACTORS

logger = logging.getLogger(__name__)


class RiskAssessment:
    """Performs risk assessment on contracts"""

    def __init__(self):
        self.risk_factors = RISK_FACTORS
        self.risk_levels = RISK_LEVELS

    def calculate_contract_risk_score(self, analysis_data: Dict) -> Dict:
        """
        Calculate composite risk score for entire contract
        
        Args:
            analysis_data: Results from contract analysis
            
        Returns:
            Dictionary with risk scores and details
        """
        clause_scores = self._calculate_clause_risks(analysis_data.get("clauses", []))
        term_scores = self._calculate_term_risks(analysis_data.get("high_risk_terms", []))
        ambiguity_score = self._calculate_ambiguity_risk(analysis_data.get("ambiguities", []))

        # Weighted average
        total_score = (
            (sum(clause_scores) / len(clause_scores) * 0.5) if clause_scores else 0 +
            (sum(term_scores) / len(term_scores) * 0.3) if term_scores else 0 +
            (ambiguity_score * 0.2)
        )

        # Normalize to 0-100
        overall_risk_score = min(100, max(0, total_score))

        # Determine risk level
        risk_level = self._get_risk_level(overall_risk_score)

        return {
            "overall_score": round(overall_risk_score, 2),
            "risk_level": risk_level,
            "clause_risks": clause_scores,
            "term_risks": term_scores,
            "ambiguity_risk": round(ambiguity_score, 2),
            "risk_summary": self._generate_risk_summary(analysis_data, overall_risk_score)
        }

    def _calculate_clause_risks(self, clauses: List[Dict]) -> List[float]:
        """Calculate risk score for each clause"""
        scores = []

        risk_category_keywords = {
            "liability": ["indemnif", "unlimited", "damages", "liable"],
            "termination": ["terminate", "unilateral", "automatic", "without cause"],
            "intellectual_property": ["ip", "ownership", "patent", "trademark"],
            "payment": ["penalty", "liquidated damages", "interest"],
            "renewal": ["auto-renew", "automatic renewal", "lock-in"],
            "confidentiality": ["confidential", "proprietary", "trade secret"],
        }

        for clause in clauses:
            category = clause.get("category", "")
            text = clause.get("text", "").lower()
            score = 0

            # Base score by category risk
            category_scores = {
                "liability": 20,
                "termination": 15,
                "payment": 10,
                "intellectual_property": 15,
                "renewal": 12,
                "confidentiality": 10,
                "delivery": 8,
                "warranty": 10,
                "dispute_resolution": 8,
                "force_majeure": 5,
                "parties": 2
            }

            score = category_scores.get(category, 5)

            # Increase score for high-risk keywords
            for keyword in ["unlimited", "absolute", "automatic", "irrevocable",
                           "perpetual", "unilateral", "sole discretion"]:
                if keyword in text:
                    score += 5

            # Decrease score for favorable terms
            for keyword in ["subject to", "provided that", "limited to", "capped at"]:
                if keyword in text:
                    score -= 3

            scores.append(min(100, max(0, score)))

        return scores

    def _calculate_term_risks(self, risk_terms: List[Dict]) -> List[float]:
        """Calculate risk score for high-risk terms"""
        scores = []

        for term_info in risk_terms:
            risk_level = term_info.get("risk_level", "MEDIUM")

            risk_to_score = {
                "HIGH": 25,
                "MEDIUM": 15,
                "LOW": 5
            }

            score = risk_to_score.get(risk_level, 10)
            scores.append(score)

        return scores

    def _calculate_ambiguity_risk(self, ambiguities: List[Dict]) -> float:
        """Calculate risk from ambiguous terms"""
        if not ambiguities:
            return 0

        # Base score: 1 point per ambiguity, max 20
        base_score = min(20, len(ambiguities))

        # Additional score for repeated ambiguities
        unique_issues = len(set(a.get("issue") for a in ambiguities))
        if unique_issues < len(ambiguities):
            base_score += (len(ambiguities) - unique_issues) * 2

        return min(100, base_score)

    def _get_risk_level(self, score: float) -> str:
        """Get risk level based on score"""
        for level_name, level_info in self.risk_levels.items():
            if level_info["min"] <= score <= level_info["max"]:
                return level_name

        return "LOW"

    def identify_unfavorable_clauses(self, analysis_data: Dict) -> List[Dict]:
        """
        Identify clauses that are unfavorable to the client
        
        Args:
            analysis_data: Results from contract analysis
            
        Returns:
            List of unfavorable clauses
        """
        unfavorable = []

        clauses = analysis_data.get("clauses", [])
        for clause in clauses:
            text = clause.get("text", "").lower()
            category = clause.get("category", "")

            unfavorable_indicators = {
                "unlimited_liability": ["unlimited liability", "unlimited damages"],
                "one_sided_termination": ["may terminate at any time", "unilateral termination"],
                "automatic_renewal": ["auto-renew", "automatic renewal", "shall automatically renew"],
                "indemnity_burden": ["shall indemnify", "full indemnity", "broad indemnification"],
                "strict_ip_transfer": ["all ip rights", "transfers to", "ownership vests"],
                "broad_non_compete": ["non-compete", "worldwide", "indefinite"],
                "restrictive_confidentiality": ["perpetual", "confidentiality", "all information"],
            }

            for issue_type, keywords in unfavorable_indicators.items():
                if any(kw in text for kw in keywords):
                    unfavorable.append({
                        "clause_id": clause.get("id"),
                        "category": category,
                        "text": clause.get("text"),
                        "unfavorable_aspect": issue_type,
                        "severity": "HIGH"
                    })
                    break

        return unfavorable

    def suggest_alternative_clauses(self, unfavorable_clause: Dict) -> List[str]:
        """
        Suggest alternative, more favorable clause wordings
        
        Args:
            unfavorable_clause: The unfavorable clause
            
        Returns:
            List of suggested alternative wordings
        """
        aspect = unfavorable_clause.get("unfavorable_aspect", "")
        original_text = unfavorable_clause.get("text", "")

        alternatives = {
            "unlimited_liability": [
                "Limitation of Liability: Neither party shall be liable for indirect, incidental, "
                "or consequential damages. Each party's total liability shall not exceed the fees "
                "paid in the preceding 12 months.",
                "Capped Liability: The aggregate liability of each party shall not exceed the "
                "contract value or [specific amount].",
            ],
            "one_sided_termination": [
                "Either party may terminate this agreement upon 60 days' written notice.",
                "Termination for Cause: Either party may terminate upon material breach, "
                "provided 30 days' written notice and opportunity to cure.",
            ],
            "automatic_renewal": [
                "Renewal: This agreement shall expire unless either party provides written notice "
                "of non-renewal at least 60 days prior to expiration.",
                "Manual Renewal: Further terms shall require mutual written agreement.",
            ],
            "indemnity_burden": [
                "Each party shall indemnify the other for third-party claims arising from its "
                "own breach or negligence.",
                "Limited Indemnity: Indemnification shall not apply to claims arising from "
                "the indemnified party's actions.",
            ],
            "strict_ip_transfer": [
                "The [Client] retains ownership of all pre-existing intellectual property. "
                "All custom developments shall be jointly owned.",
                "IP Rights: Custom work shall remain the property of [Client]. Vendor retains "
                "rights to general methodologies and tools.",
            ],
            "broad_non_compete": [
                "Non-Compete: Restricted to the specific services provided, geographic area "
                "of operation, and [2 years] duration.",
                "Non-Solicitation: Parties shall not solicit customers of the other for "
                "[1 year] after termination.",
            ],
            "restrictive_confidentiality": [
                "Confidentiality: Obligations survive termination for [3 years] and shall not "
                "apply to publicly available information.",
                "Limited Confidentiality: Information marked 'Confidential' shall be protected "
                "during the term and for [2 years] thereafter.",
            ],
        }

        return alternatives.get(aspect, [
            "Consider adding specific terms and conditions to make this clause more balanced.",
            "Suggest mutual application of this clause to both parties."
        ])

    def check_indian_law_compliance(self, analysis_data: Dict) -> Dict:
        """
        Check compliance with Indian laws and standards
        
        Args:
            analysis_data: Results from contract analysis
            
        Returns:
            Compliance check results
        """
        compliance_issues = []
        compliance_status = "COMPLIANT"

        # Check for required elements
        required_elements = {
            "valid_consideration": "Contract lacks clear consideration",
            "consent": "No evidence of mutual consent",
            "parties": "Parties not clearly identified",
            "governing_law": "Governing law not specified",
            "dispute_resolution": "No dispute resolution mechanism",
        }

        entities = analysis_data.get("entities", {})
        clauses = analysis_data.get("clauses", [])
        clause_categories = [c.get("category") for c in clauses]

        # Check for parties
        if not entities.get("parties") or len(entities.get("parties", [])) < 2:
            compliance_issues.append({
                "element": "parties",
                "status": "MISSING",
                "message": "Parties not clearly identified",
                "recommendation": "Add clear identification of all contracting parties"
            })

        # Check for jurisdiction
        if not entities.get("jurisdiction"):
            compliance_issues.append({
                "element": "jurisdiction",
                "status": "MISSING",
                "message": "Jurisdiction/Governing Law not specified",
                "recommendation": "Specify governing law (Indian Contract Act, 1872) and jurisdiction "
                                 "(which state/court)"
            })

        # Check for dispute resolution
        if "dispute_resolution" not in clause_categories:
            compliance_issues.append({
                "element": "dispute_resolution",
                "status": "MISSING",
                "message": "No dispute resolution mechanism",
                "recommendation": "Include arbitration/mediation clause per Indian Arbitration "
                                 "and Conciliation Act, 1996"
            })

        # Check for consumer protection if applicable
        if analysis_data.get("contract_type") == "service":
            compliance_issues.append({
                "element": "consumer_protection",
                "status": "WARNING",
                "message": "Service contract - check Consumer Protection Act, 2019 applicability",
                "recommendation": "Ensure compliance with service-related provisions"
            })

        # GST compliance
        entities_amounts = entities.get("amounts", [])
        if entities_amounts:
            compliance_issues.append({
                "element": "gst",
                "status": "WARNING",
                "message": "Contract involves monetary consideration",
                "recommendation": "Ensure GST compliance; clarify if amounts are inclusive/exclusive of GST"
            })

        if compliance_issues:
            compliance_status = "NEEDS_REVIEW"

        return {
            "overall_status": compliance_status,
            "issues": compliance_issues,
            "applicable_acts": [
                "Indian Contract Act, 1872",
                "Sale of Goods Act, 1930",
                "Information Technology Act, 2000"
            ]
        }

    def generate_risk_report(self, analysis_data: Dict, risk_scores: Dict) -> Dict:
        """
        Generate comprehensive risk report
        
        Args:
            analysis_data: Contract analysis results
            risk_scores: Risk score calculation results
            
        Returns:
            Complete risk report
        """
        unfavorable_clauses = self.identify_unfavorable_clauses(analysis_data)
        compliance_check = self.check_indian_law_compliance(analysis_data)

        # Get alternative clauses
        alternatives = {}
        for clause in unfavorable_clauses[:5]:  # Top 5 unfavorable clauses
            alternatives[clause.get("clause_id")] = self.suggest_alternative_clauses(clause)

        return {
            "summary": {
                "overall_risk_score": risk_scores.get("overall_score"),
                "overall_risk_level": risk_scores.get("risk_level"),
                "contract_type": analysis_data.get("contract_type"),
                "analysis_date": datetime.now().isoformat()
            },
            "high_risk_areas": self._get_high_risk_areas(analysis_data, unfavorable_clauses),
            "unfavorable_clauses": unfavorable_clauses,
            "suggested_alternatives": alternatives,
            "compliance": compliance_check,
            "recommendations": self._generate_recommendations(
                analysis_data, risk_scores, unfavorable_clauses
            )
        }

    def _get_high_risk_areas(self, analysis_data: Dict, unfavorable_clauses: List) -> List[str]:
        """Identify high-risk areas in contract"""
        high_risk = []

        if len(unfavorable_clauses) > 3:
            high_risk.append("Multiple unfavorable clauses detected")

        ambiguities = analysis_data.get("ambiguities", [])
        if len(ambiguities) > 5:
            high_risk.append("Contract contains many ambiguous terms")

        risk_terms = analysis_data.get("high_risk_terms", [])
        high_risk_count = sum(1 for t in risk_terms if t.get("risk_level") == "HIGH")
        if high_risk_count > 5:
            high_risk.append(f"Significant number of high-risk terms ({high_risk_count})")

        obligations = analysis_data.get("obligations", [])
        if len(obligations) > 20:
            high_risk.append("Excessive obligations on one party")

        return high_risk

    def _generate_recommendations(
        self,
        analysis_data: Dict,
        risk_scores: Dict,
        unfavorable_clauses: List
    ) -> List[str]:
        """Generate recommendations for risk mitigation"""
        recommendations = []

        risk_level = risk_scores.get("risk_level")

        if risk_level == "HIGH":
            recommendations.append("🔴 HIGH RISK: Seek legal counsel before signing.")
            recommendations.append("Negotiate on the identified unfavorable clauses before execution.")

        elif risk_level == "MEDIUM":
            recommendations.append("🟠 MEDIUM RISK: Review and consider renegotiating key clauses.")
            recommendations.append("Request changes to 2-3 most critical unfavorable terms.")

        else:
            recommendations.append("🟢 LOW RISK: Contract appears reasonably balanced.")
            recommendations.append("Minor refinements recommended for optimal clarity.")

        if len(unfavorable_clauses) > 0:
            recommendations.append(
                f"Address {len(unfavorable_clauses)} identified unfavorable clauses."
            )

        ambiguities = analysis_data.get("ambiguities", [])
        if ambiguities:
            recommendations.append(
                f"Request clarification on {len(ambiguities)} ambiguous terms."
            )

        compliance = analysis_data.get("compliance", {})
        if compliance.get("issues"):
            recommendations.append("Ensure Indian law compliance per identified issues.")

        return recommendations

    def _generate_risk_summary(self, analysis_data: Dict, score: float) -> str:
        """Generate brief risk summary"""
        risk_level = self._get_risk_level(score)

        if risk_level == "HIGH":
            return "This contract presents significant risks and requires legal review."
        elif risk_level == "MEDIUM":
            return "This contract has moderate risks requiring negotiation on key terms."
        else:
            return "This contract appears reasonably balanced with minor issues to address."
