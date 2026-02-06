"""
Quick Start Guide and Example Usage
Demonstrates how to use the Legal Assistant programmatically
"""

import sys
from pathlib import Path

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config import *
from utils.document_processor import DocumentProcessor
from utils.text_normalizer import TextNormalizer
from modules.contract_analyzer import ContractAnalyzer
from modules.risk_assessment import RiskAssessment
from modules.llm_explainer import LLMExplainer
from modules.report_generator import ReportGenerator


def example_analyze_contract(file_path: str):
    """
    Example: Analyze a contract from a file
    
    Args:
        file_path: Path to contract file (PDF/DOCX/TXT)
    """
    print("=" * 80)
    print("CONTRACT ANALYSIS EXAMPLE")
    print("=" * 80)

    # Step 1: Process document
    print("\n[1] Processing document...")
    doc_processor = DocumentProcessor()
    
    try:
        text, file_type, metadata = doc_processor.process_document(file_path)
        print(f"✓ Document processed successfully")
        print(f"  - Format: {metadata['format']}")
        print(f"  - Size: {metadata['file_size_mb']:.2f} MB")
        print(f"  - Pages/Paragraphs: {metadata.get('pages', metadata.get('paragraphs', 0))}")
    except Exception as e:
        print(f"✗ Error processing document: {e}")
        return

    # Step 2: Analyze contract
    print("\n[2] Analyzing contract...")
    contract_analyzer = ContractAnalyzer()
    analysis_data = contract_analyzer.analyze_contract(text, Path(file_path).name)
    
    print(f"✓ Contract analysis complete")
    print(f"  - Type: {analysis_data['contract_type']}")
    print(f"  - Confidence: {analysis_data['type_confidence'] * 100:.1f}%")
    print(f"  - Clauses identified: {len(analysis_data['clauses'])}")
    print(f"  - Entities found: {sum(len(v) for v in analysis_data['entities'].values())}")

    # Step 3: Risk assessment
    print("\n[3] Assessing risks...")
    risk_assessor = RiskAssessment()
    risk_scores = risk_assessor.calculate_contract_risk_score(analysis_data)
    
    print(f"✓ Risk assessment complete")
    print(f"  - Overall Score: {risk_scores['overall_score']}/100")
    print(f"  - Risk Level: {risk_scores['risk_level']}")

    # Step 4: Identify unfavorable clauses
    print("\n[4] Identifying unfavorable clauses...")
    unfavorable = risk_assessor.identify_unfavorable_clauses(analysis_data)
    
    print(f"✓ Found {len(unfavorable)} potentially unfavorable clauses")
    for i, clause in enumerate(unfavorable[:3], 1):
        print(f"  {i}. {clause['unfavorable_aspect']}")
        if i == 3 and len(unfavorable) > 3:
            print(f"  ... and {len(unfavorable) - 3} more")

    # Step 5: Compliance check
    print("\n[5] Checking Indian law compliance...")
    compliance = risk_assessor.check_indian_law_compliance(analysis_data)
    
    print(f"✓ Compliance Status: {compliance['overall_status']}")
    for issue in compliance.get('issues', []):
        if issue['status'] == 'MISSING':
            print(f"  ⚠️ MISSING: {issue['element']}")

    # Step 6: Generate report
    print("\n[6] Generating report...")
    full_report = risk_assessor.generate_risk_report(analysis_data, risk_scores)
    report_generator = ReportGenerator()
    
    try:
        pdf_path = report_generator.generate_report(
            analysis_data,
            full_report,
            "pdf",
            Path(file_path).stem
        )
        print(f"✓ PDF report generated: {pdf_path}")
    except ImportError:
        print("⚠️  ReportLab not installed. Trying JSON export...")
        json_path = report_generator.generate_report(
            analysis_data,
            full_report,
            "json",
            Path(file_path).stem
        )
        print(f"✓ JSON report generated: {json_path}")

    # Step 7: Display key findings
    print("\n[7] KEY FINDINGS")
    print("-" * 80)
    
    print("\nParties:")
    for party in analysis_data['entities'].get('parties', [])[:3]:
        print(f"  • {party}")

    print(f"\nClauses by Category:")
    categories = {}
    for clause in analysis_data['clauses']:
        cat = clause['category']
        categories[cat] = categories.get(cat, 0) + 1
    for cat, count in sorted(categories.items(), key=lambda x: -x[1])[:5]:
        print(f"  • {cat}: {count} clauses")

    if unfavorable:
        print(f"\nTop Unfavorable Terms:")
        for clause in unfavorable[:3]:
            print(f"  • {clause['unfavorable_aspect']}")

    print("\nRecommendations:")
    for i, rec in enumerate(full_report.get('recommendations', [])[:3], 1):
        print(f"  {i}. {rec}")

    print("\n" + "=" * 80)
    print("Analysis complete!")
    print("=" * 80)


def example_explain_clause(clause_text: str, clause_category: str):
    """
    Example: Get AI explanation for a clause
    
    Args:
        clause_text: The clause text
        clause_category: Category of the clause
    """
    print("\n" + "=" * 80)
    print("CLAUSE EXPLANATION EXAMPLE")
    print("=" * 80)

    try:
        llm_explainer = LLMExplainer()
        
        print(f"\nClause Category: {clause_category}")
        print(f"Clause Text: {clause_text[:100]}...")
        print("\nGenerating explanation...")
        
        explanation = llm_explainer.explain_clause(clause_text, clause_category)
        
        if 'error' in explanation:
            print(f"\n✗ Error: {explanation['error']}")
            return

        print(f"\n✓ Explanation Generated:")
        print(f"\nWhat It Means:")
        print(f"  {explanation.get('explanation', 'N/A')}")
        
        print(f"\nKey Implications:")
        for imp in explanation.get('implications', [])[:3]:
            print(f"  • {imp}")

        print(f"\nPotential Risks:")
        for risk in explanation.get('risks', [])[:3]:
            print(f"  ⚠️  {risk}")

        print(f"\nNegotiation Points:")
        for rec in explanation.get('recommendations', [])[:3]:
            print(f"  💡 {rec}")

    except Exception as e:
        print(f"✗ Could not generate explanation: {e}")
        print("  Make sure LLM API keys are configured in .env file")

    print("\n" + "=" * 80)


def example_analyze_text(contract_text: str):
    """
    Example: Analyze contract from text
    
    Args:
        contract_text: Contract text as string
    """
    print("\n" + "=" * 80)
    print("TEXT ANALYSIS EXAMPLE")
    print("=" * 80)

    # Normalize text
    normalizer = TextNormalizer()
    normalized_text, detected_lang = normalizer.normalize_text(contract_text)
    
    print(f"\nText Information:")
    print(f"  - Detected Language: {'Hindi' if detected_lang == 'hi' else 'English'}")
    print(f"  - Original Length: {len(contract_text)} chars")
    print(f"  - Normalized Length: {len(normalized_text)} chars")

    # Analyze
    analyzer = ContractAnalyzer()
    analysis = analyzer.analyze_contract(contract_text)

    print(f"\nAnalysis Results:")
    print(f"  - Contract Type: {analysis['contract_type']}")
    print(f"  - Word Count: {analysis['word_count']}")
    print(f"  - Clauses Found: {len(analysis['clauses'])}")

    # Extract definitions
    definitions = normalizer.extract_definitions(contract_text)
    if definitions:
        print(f"\nDefined Terms:")
        for term, definition in list(definitions.items())[:3]:
            print(f"  • {term}: {definition[:80]}...")

    print("\n" + "=" * 80)


# Example contract texts for testing
SAMPLE_EMPLOYMENT_CONTRACT = """
EMPLOYMENT AGREEMENT

This Employment Agreement ("Agreement") is entered into between Company ABC Private Limited 
("Employer") and John Doe ("Employee") on January 1, 2024.

1. POSITION AND DUTIES
Employee shall work as a Senior Developer reporting to the CTO. The Employee shall be responsible 
for software development, code review, and technical documentation.

2. COMPENSATION AND BENEFITS
- Basic Salary: INR 500,000 per annum
- Performance Bonus: Up to 20% of annual salary
- Health Insurance: Comprehensive coverage for employee and family
- Leave: 20 days annual leave + 10 days sick leave

3. TERM AND TERMINATION
This Agreement shall commence on January 1, 2024, and continue until December 31, 2024, 
unless terminated earlier by either party upon 30 days written notice.

4. CONFIDENTIALITY
Employee agrees to maintain confidentiality of all proprietary information and trade secrets 
of the Employer during and after employment.

5. NON-COMPETE
Employee agrees not to engage in any competing business within 50 km radius for a period of 
2 years after termination of employment.

6. GOVERNING LAW
This Agreement shall be governed by the laws of India and the Indian Contract Act, 1872.

7. DISPUTE RESOLUTION
Any disputes shall be subject to arbitration under the Arbitration and Conciliation Act, 1996.
"""

SAMPLE_SERVICE_AGREEMENT = """
SERVICE AGREEMENT

This Service Agreement ("Agreement") is between TechServices Ltd ("Provider") and ClientCorp Inc ("Client").

1. SERVICES
Provider agrees to provide software development and consulting services as specified in the 
Statement of Work (SOW) dated December 1, 2023.

2. DELIVERABLES
- Weekly progress reports
- Complete source code with documentation
- Monthly releases with bug fixes
- Post-delivery support for 30 days

3. PAYMENT TERMS
- Project Cost: INR 1,000,000
- Payment Schedule: 50% on signing, 50% on delivery
- Late payment: 2% per month interest
- Invoicing: Monthly for retainer services

4. SERVICE LEVEL
Provider commits to 99% uptime SLA. In case of breach:
- 1-3% downtime: 10% monthly fee credit
- 3-5% downtime: 25% monthly fee credit
- >5% downtime: Full monthly fee refund

5. TERMINATION
Either party may terminate this Agreement:
- For cause: Immediate termination for material breach after 15 days notice
- Without cause: 60 days notice required
- Outstanding obligations remain enforceable

6. LIABILITY LIMITATION
Provider's total liability shall not exceed the fees paid in the last 6 months or INR 100,000, 
whichever is higher. Provider is not liable for indirect, incidental, or consequential damages.

7. INTELLECTUAL PROPERTY
Custom developments shall be owned by Client. Provider retains ownership of pre-existing IP, 
tools, and methodologies.

8. GOVERNING LAW
This Agreement is governed by the laws of India.
"""


def main():
    """Main function to run examples"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 20 + "LEGAL ASSISTANT - USAGE EXAMPLES" + " " * 26 + "║")
    print("╚" + "=" * 78 + "╝")

    # Example 1: Analyze text
    print("\n\n[EXAMPLE 1] Analyzing Contract from Text")
    example_analyze_text(SAMPLE_EMPLOYMENT_CONTRACT)

    # Example 2: Explain a clause
    print("\n\n[EXAMPLE 2] Getting Clause Explanation")
    clause = "Employee agrees not to engage in any competing business within 50 km radius for a period of 2 years after termination of employment."
    example_explain_clause(clause, "intellectual_property")

    # Example 3: Analyze text
    print("\n\n[EXAMPLE 3] Analyzing Service Agreement")
    example_analyze_text(SAMPLE_SERVICE_AGREEMENT)

    print("\n\n" + "=" * 80)
    print("USAGE WITH ACTUAL FILES")
    print("=" * 80)
    print("""
To analyze an actual contract file:

    from example_usage import example_analyze_contract
    
    # Analyze a PDF contract
    example_analyze_contract("path/to/contract.pdf")
    
    # Or a DOCX contract
    example_analyze_contract("path/to/contract.docx")
    
    # Or a TXT contract
    example_analyze_contract("path/to/contract.txt")

To run the Streamlit web interface:

    streamlit run app.py

For more information, see README.md
""")
    print("=" * 80)


if __name__ == "__main__":
    main()
