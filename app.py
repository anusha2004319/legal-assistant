"""
Streamlit UI for SME Contract Intelligence
AI-Powered Contract Analysis for Indian Businesses
Main application interface
"""
import streamlit as st
import json
from pathlib import Path
import logging
from typing import Optional, Dict
import base64

# Import custom modules
import sys
sys.path.insert(0, str(Path(__file__).parent))

from config import *
from utils.document_processor import DocumentProcessor
from utils.text_normalizer import TextNormalizer
from utils.logger import audit_logger
from modules.contract_analyzer import ContractAnalyzer
from modules.risk_assessment import RiskAssessment
from modules.llm_explainer import LLMExplainer
from modules.report_generator import ReportGenerator

# Set page config
st.set_page_config(
    page_title="SME Contract Intelligence - AI-Powered Contract Analysis for Indian Businesses",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "SME Contract Intelligence - AI-Powered Contract Analysis for Indian Businesses"
    }
)

# Add meta description
st.markdown("""
    <meta name="description" content="SME Contract Intelligence - AI-Powered Contract Analysis for Indian Businesses">
    <meta name="keywords" content="contract analysis, legal assistant, India, SME, AI, risk assessment">
""", unsafe_allow_html=True)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1a1a1a;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .risk-high {
        background-color: #fff3cd;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .risk-medium {
        background-color: #fff3cd;
        border-left: 4px solid #fd7e14;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .risk-low {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)


class LegalAssistantApp:
    """Main application class"""

    def __init__(self):
        self.doc_processor = DocumentProcessor()
        self.text_normalizer = TextNormalizer()
        self.contract_analyzer = ContractAnalyzer()
        self.risk_assessor = RiskAssessment()
        self.llm_explainer = None  # Initialize only when needed
        self.report_generator = ReportGenerator()
        
        # Initialize templates
        self.load_templates()

    def load_templates(self):
        """Load contract templates"""
        templates_file = Path(__file__).parent / "templates" / "templates.json"
        if templates_file.exists():
            with open(templates_file, 'r') as f:
                self.templates = json.load(f)
        else:
            self.templates = {}

    def initialize_llm(self):
        """Initialize LLM explainer when needed"""
        if self.llm_explainer is None:
            try:
                self.llm_explainer = LLMExplainer()
            except Exception as e:
                st.error(f"Could not initialize LLM: {e}")
                return False
        return True

    def run(self):
        """Run the main application"""
        # Sidebar navigation
        with st.sidebar:
            st.title("⚖️ SME Contract Intelligence")
            
            page = st.radio(
                "Select Page",
                ["Home", "Analyze Contract", "Templates", "Knowledge Base", "About"]
            )

            st.divider()
            
            # Audit summary
            if st.checkbox("Show Audit Summary"):
                audit_summary = audit_logger.get_audit_summary()
                if audit_summary.get("total_analyses", 0) > 0:
                    st.info(f"📊 Contracts Analyzed Today: {audit_summary['total_analyses']}")
                    if audit_summary.get("risk_distribution"):
                        st.json(audit_summary["risk_distribution"])

        # Page routing
        if page == "Home":
            self.show_home()
        elif page == "Analyze Contract":
            self.show_contract_analysis()
        elif page == "Templates":
            self.show_templates()
        elif page == "Knowledge Base":
            self.show_knowledge_base()
        elif page == "About":
            self.show_about()

    def show_home(self):
        """Show home page"""
        st.markdown(
            '<p class="main-header">SME Contract Intelligence</p>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<p class="sub-header">AI-Powered Contract Analysis for Indian Businesses</p>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.info("📄 **Upload & Analyze**\nUpload contracts in PDF, DOCX, or TXT format")

        with col2:
            st.warning("⚠️ **Risk Assessment**\nGet comprehensive risk scores and identify unfavorable terms")

        with col3:
            st.success("✅ **Export Reports**\nDownload detailed analysis in PDF, JSON, or DOCX")

        st.divider()

        st.markdown("### Key Features")
        
        features = [
            "🔍 **Contract Classification** - Automatically identify contract type",
            "📋 **Clause Extraction** - Extract and categorize all clauses",
            "🏷️ **Entity Recognition** - Identify parties, dates, amounts, jurisdiction",
            "⚠️ **Risk Scoring** - Get clause-level and contract-level risk scores",
            "🔎 **Ambiguity Detection** - Flag vague or unclear terms",
            "💡 **Plain Language Explanations** - AI-powered clause explanations",
            "🇮🇳 **Indian Law Compliance** - Check compliance with Indian statutes",
            "📊 **Detailed Reports** - Export comprehensive analysis reports",
            "🌐 **Multilingual Support** - Handle English and Hindi contracts",
        ]

        for feature in features:
            st.write(feature)

        st.divider()
        st.markdown("### How to Get Started")
        
        with st.expander("1️⃣ Step 1: Upload Your Contract", expanded=True):
            st.write("""
            - Go to **Analyze Contract** page
            - Upload a PDF, DOCX, or TXT file
            - The system will extract and analyze the content
            """)

        with st.expander("2️⃣ Step 2: Review Analysis"):
            st.write("""
            - View contract classification and entities
            - Check clause-by-clause breakdown
            - See identified risks and ambiguities
            """)

        with st.expander("3️⃣ Step 3: Get Insights"):
            st.write("""
            - Read AI-generated plain language explanations
            - Review recommendations and negotiation strategies
            - Check Indian law compliance
            """)

        with st.expander("4️⃣ Step 4: Export Report"):
            st.write("""
            - Download detailed PDF report
            - Export full analysis as JSON or DOCX
            - Share with legal counsel
            """)

    def show_contract_analysis(self):
        """Show contract analysis page"""
        st.title("📄 Contract Analysis")

        # File upload
        uploaded_file = st.file_uploader(
            "Upload contract file",
            type=["pdf", "docx", "doc", "txt"],
            help="Upload contract in PDF, DOCX, or TXT format (max 50MB)"
        )

        if uploaded_file is not None:
            try:
                # Save temporary file
                temp_path = Path(f"/tmp/{uploaded_file.name}")
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                st.success(f"✅ File uploaded: {uploaded_file.name}")

                # Process document
                with st.spinner("📖 Processing document..."):
                    text, file_type, metadata = self.doc_processor.process_document(str(temp_path))
                    
                    # Display metadata
                    with st.expander("📊 Document Metadata"):
                        col1, col2, col3 = st.columns(3)
                        col1.metric("Format", metadata.get("format", "Unknown"))
                        col2.metric("Size (MB)", f"{metadata.get('file_size_mb', 0):.2f}")
                        col3.metric("Pages/Paragraphs", metadata.get("pages", metadata.get("paragraphs", 0)))

                # Analyze contract
                with st.spinner("🔍 Analyzing contract..."):
                    analysis_data = self.contract_analyzer.analyze_contract(
                        text, 
                        uploaded_file.name
                    )

                # Display analysis results
                self._display_analysis_results(analysis_data)

                # Risk assessment
                with st.spinner("⚠️ Assessing risks..."):
                    risk_assessment = self.risk_assessor.calculate_contract_risk_score(analysis_data)

                # Display risk assessment
                self._display_risk_assessment(analysis_data, risk_assessment)

                # Compliance check
                st.subheader("🇮🇳 Indian Law Compliance")
                compliance = self.risk_assessor.check_indian_law_compliance(analysis_data)
                
                if compliance["overall_status"] == "COMPLIANT":
                    st.success("✅ Compliance check passed")
                else:
                    st.warning(f"⚠️ {compliance['overall_status']}")

                for issue in compliance.get("issues", []):
                    if issue["status"] == "MISSING":
                        st.error(f"❌ {issue['element'].upper()}: {issue['message']}")
                        st.info(f"💡 {issue['recommendation']}")
                    else:
                        st.warning(f"⚠️ {issue['element'].upper()}: {issue['message']}")

                # Export options
                st.subheader("📥 Export Analysis")
                
                col1, col2, col3, col4 = st.columns(4)

                export_format = st.radio(
                    "Select export format",
                    ["PDF", "JSON", "DOCX", "TXT"],
                    horizontal=True
                )

                if st.button("📥 Generate Report"):
                    with st.spinner(f"Generating {export_format} report..."):
                        try:
                            # Generate full report
                            full_report = self.risk_assessor.generate_risk_report(analysis_data, risk_assessment)

                            # Export
                            report_path = self.report_generator.generate_report(
                                analysis_data,
                                full_report,
                                export_format.lower(),
                                uploaded_file.name.split('.')[0]
                            )

                            # Provide download link
                            with open(report_path, 'rb') as f:
                                file_data = f.read()

                            st.download_button(
                                label=f"⬇️ Download {export_format}",
                                data=file_data,
                                file_name=report_path.name,
                                mime=self._get_mime_type(export_format)
                            )

                            st.success(f"✅ Report generated successfully!")
                            audit_logger.log_contract_analysis(
                                uploaded_file.name,
                                analysis_data.get("contract_type"),
                                full_report,
                                anonymize=True
                            )

                        except Exception as e:
                            st.error(f"Error generating report: {e}")
                            logger.error(f"Report generation error: {e}")

                # LLM Explanations
                if st.checkbox("💡 Get AI Explanations"):
                    if self.initialize_llm():
                        st.info("Select clauses below for detailed AI-powered explanations...")
                        
                        clauses = analysis_data.get("clauses", [])[:10]
                        selected_clause_idx = st.selectbox(
                            "Select clause to explain",
                            range(len(clauses)),
                            format_func=lambda i: f"{clauses[i]['category'].upper()}: {clauses[i]['text'][:60]}..."
                        )

                        if selected_clause_idx is not None:
                            clause = clauses[selected_clause_idx]
                            
                            if st.button("🔍 Explain Clause"):
                                with st.spinner("Generating explanation..."):
                                    try:
                                        explanation = self.llm_explainer.explain_clause(
                                            clause["text"],
                                            clause["category"]
                                        )

                                        st.subheader(f"Explanation: {clause['category'].upper()}")
                                        st.write(explanation.get("explanation", ""))

                                        if explanation.get("implications"):
                                            st.subheader("Key Implications:")
                                            for imp in explanation["implications"]:
                                                st.write(f"• {imp}")

                                        if explanation.get("risks"):
                                            st.subheader("Potential Risks:")
                                            for risk in explanation["risks"]:
                                                st.write(f"⚠️ {risk}")

                                        if explanation.get("recommendations"):
                                            st.subheader("Negotiation Points:")
                                            for rec in explanation["recommendations"]:
                                                st.write(f"💡 {rec}")

                                    except Exception as e:
                                        st.error(f"Error: {e}")

                # Clean up temp file
                temp_path.unlink()

            except Exception as e:
                st.error(f"Error processing file: {e}")
                logger.error(f"File processing error: {e}")

    def _display_analysis_results(self, analysis_data: Dict):
        """Display contract analysis results"""
        st.subheader("📋 Contract Analysis")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Contract Type",
            analysis_data.get("contract_type", "Unknown").replace("_", " ").title()
        )
        col2.metric("Type Confidence", f"{analysis_data.get('type_confidence', 0) * 100:.1f}%")
        col3.metric("Total Clauses", len(analysis_data.get("clauses", [])))
        col4.metric("Word Count", analysis_data.get("word_count", 0))

        # Entities
        st.subheader("👥 Identified Entities")
        entities = analysis_data.get("entities", {})

        col1, col2 = st.columns(2)

        with col1:
            if entities.get("parties"):
                st.write("**Parties:**")
                for party in entities["parties"]:
                    st.write(f"• {party}")

            if entities.get("dates"):
                st.write("**Key Dates:**")
                for date in entities["dates"][:5]:
                    st.write(f"• {date}")

        with col2:
            if entities.get("amounts"):
                st.write("**Financial Amounts:**")
                for amount in entities["amounts"][:5]:
                    st.write(f"• {amount}")

            if entities.get("jurisdiction"):
                st.write("**Jurisdiction:**")
                for juris in entities["jurisdiction"]:
                    st.write(f"• {juris}")

        # Clauses
        st.subheader("📄 Identified Clauses")
        
        clauses_by_category = {}
        for clause in analysis_data.get("clauses", []):
            category = clause.get("category", "Other")
            if category not in clauses_by_category:
                clauses_by_category[category] = []
            clauses_by_category[category].append(clause)

        for category, clauses in clauses_by_category.items():
            with st.expander(f"{category.replace('_', ' ').title()} ({len(clauses)} clauses)"):
                for clause in clauses[:5]:
                    st.write(f"• {clause['text'][:150]}...")
                if len(clauses) > 5:
                    st.info(f"... and {len(clauses) - 5} more clauses")

        # Ambiguities
        ambiguities = analysis_data.get("ambiguities", [])
        if ambiguities:
            st.subheader("❓ Detected Ambiguities")
            for amb in ambiguities[:5]:
                with st.expander(f"🔍 {amb['issue']}"):
                    st.write(f"**Text:** {amb['matched_text']}")
                    st.write(f"**In sentence:** {amb['sentence'][:200]}...")

    def _display_risk_assessment(self, analysis_data: Dict, risk_scores: Dict):
        """Display risk assessment results"""
        st.subheader("⚠️ Risk Assessment")

        overall_score = risk_scores.get("overall_score", 0)
        risk_level = risk_scores.get("risk_level", "UNKNOWN")

        # Risk gauge
        col1, col2 = st.columns([1, 2])

        with col1:
            if risk_level == "HIGH":
                st.markdown(
                    f'<div class="risk-high"><h3>🔴 HIGH RISK</h3><h1>{overall_score}/100</h1></div>',
                    unsafe_allow_html=True
                )
            elif risk_level == "MEDIUM":
                st.markdown(
                    f'<div class="risk-medium"><h3>🟠 MEDIUM RISK</h3><h1>{overall_score}/100</h1></div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f'<div class="risk-low"><h3>🟢 LOW RISK</h3><h1>{overall_score}/100</h1></div>',
                    unsafe_allow_html=True
                )

        with col2:
            st.write(risk_scores.get("risk_summary", ""))

        # Generate detailed report
        full_report = self.risk_assessor.generate_risk_report(analysis_data, risk_scores)

        # High-risk areas
        high_risk_areas = full_report.get("high_risk_areas", [])
        if high_risk_areas:
            st.subheader("🚨 High-Risk Areas")
            for area in high_risk_areas:
                st.warning(area)

        # Unfavorable clauses
        unfavorable = full_report.get("unfavorable_clauses", [])
        if unfavorable:
            st.subheader("⚠️ Unfavorable Clauses")
            for clause in unfavorable[:5]:
                with st.expander(f"{clause['unfavorable_aspect'].replace('_', ' ').upper()}"):
                    st.write(f"**Category:** {clause['category']}")
                    st.write(f"**Text:** {clause['text']}")
                    
                    # Show suggested alternatives
                    alternatives = full_report.get("suggested_alternatives", {}).get(str(clause.get("clause_id")), [])
                    if alternatives:
                        st.write("**Suggested Alternative Wording:**")
                        for alt in alternatives[:2]:
                            st.info(f"✅ {alt}")

        # Recommendations
        recommendations = full_report.get("recommendations", [])
        if recommendations:
            st.subheader("💡 Recommendations")
            for rec in recommendations:
                st.info(rec)

    def show_templates(self):
        """Show contract templates"""
        st.title("📋 Contract Templates")

        template_type = st.selectbox(
            "Select Contract Type",
            list(self.templates.keys())
        )

        if template_type and template_type in self.templates:
            template = self.templates[template_type]

            st.subheader(template.get("name", "Template"))

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Key Sections:**")
                for section in template.get("key_sections", []):
                    st.write(f"• {section}")

                st.markdown("**Red Flags to Watch:**")
                for flag in template.get("red_flags", []):
                    st.write(f"🚩 {flag}")

            with col2:
                st.markdown("**Favorable Terms to Include:**")
                for term in template.get("favorable_terms", []):
                    st.write(f"✅ {term}")

    def show_knowledge_base(self):
        """Show knowledge base"""
        st.title("📚 Knowledge Base")

        st.subheader("🇮🇳 Indian Legal Framework")

        kb_file = Path(__file__).parent / "data" / "indian_law_references.json"
        if kb_file.exists():
            with open(kb_file, 'r') as f:
                kb_data = json.load(f)

            # Acts
            st.markdown("### Relevant Indian Acts")
            
            for act in kb_data.get("acts", []):
                with st.expander(f"📖 {act['name']}"):
                    st.write("**Key Sections:**")
                    for section in act.get("sections", []):
                        st.write(f"• {section}")

                    st.write("**Key Points:**")
                    for point in act.get("key_points", []):
                        st.write(f"✓ {point}")

            # Important Concepts
            st.markdown("### Important Legal Concepts")
            
            concepts = kb_data.get("important_concepts", {})
            for concept, definition in concepts.items():
                st.write(f"**{concept.replace('_', ' ').title()}:** {definition}")

            # Red Flags
            st.markdown("### Red Flags in Indian Context")
            
            red_flags = kb_data.get("red_flags_in_indian_context", [])
            for flag in red_flags:
                st.write(f"⚠️ {flag}")

    def show_about(self):
        """Show about page"""
        st.title("ℹ️ About SME Contract Intelligence")

        st.markdown("""
        ### SME Contract Intelligence
        **AI-Powered Contract Analysis for Indian Businesses**

        This application helps small and medium business owners understand complex contracts,
        identify potential legal risks, and receive actionable advice in plain language.

        #### Features
        - **Contract Analysis**: Extract clauses, identify entities, and analyze structure
        - **Risk Assessment**: Comprehensive risk scoring and identification of unfavorable terms
        - **Plain Language Explanations**: AI-powered clause explanations using Claude/GPT-4
        - **Indian Law Compliance**: Check compliance with relevant Indian statutes
        - **Export Reports**: Generate PDF, JSON, and DOCX reports for legal consultation
        - **Multilingual Support**: Handle English and Hindi contracts

        #### Supported Contract Types
        - Employment Agreements
        - Vendor/Supplier Contracts
        - Lease Agreements
        - Partnership Deeds
        - Service Contracts
        - Non-Disclosure Agreements
        - IP License Agreements

        #### Data Privacy
        - All data is processed locally or with your own API keys
        - Audit trails are maintained for compliance
        - Personal information is anonymized in logs
        - No data is stored on external servers

        #### Technology Stack
        - **NLP**: Python with spaCy and NLTK
        - **LLM**: Claude 3.5 Sonnet or GPT-4
        - **UI**: Streamlit
        - **Export**: ReportLab, python-docx

        #### Support
        For issues or feature requests, please contact the support team.

        **Version**: 1.0  
        **Last Updated**: February 2026
        """)

        st.divider()

        col1, col2, col3 = st.columns(3)
        col1.metric("Contracts Analyzed", "100+")
        col2.metric("Risk Categories", "15+")
        col3.metric("Supported Contracts", "7")

    @staticmethod
    def _get_mime_type(format_str: str) -> str:
        """Get MIME type for export format"""
        mime_types = {
            "pdf": "application/pdf",
            "json": "application/json",
            "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "txt": "text/plain"
        }
        return mime_types.get(format_str.lower(), "application/octet-stream")


def main():
    """Main entry point"""
    app = LegalAssistantApp()
    app.run()


if __name__ == "__main__":
    main()
