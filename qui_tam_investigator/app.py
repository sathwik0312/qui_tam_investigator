import streamlit as st
import asyncio
from pypdf import PdfReader
from fpdf import FPDF
from google.genai import types
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from agents import app as qui_tam_app
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Qui Tam Investigator", layout="wide")

st.title("⚖️ Qui Tam Forensic Investigator")
st.markdown("Analyze messy government-adjacent PDFs and generate legal evidence packs using Google ADK 2.0 workflows.")

uploaded_files = st.file_uploader("Upload Medical Invoices or Documents (PDF)", type=["pdf"], accept_multiple_files=True)

if st.button("Start Investigation") and uploaded_files:
    st.info(f"Extracting text from {len(uploaded_files)} PDF(s)...")
    
    pdf_text = ""
    for file in uploaded_files:
        reader = PdfReader(file)
        pdf_text += f"\n--- Start of {file.name} ---\n"
        for page in reader.pages:
            pdf_text += page.extract_text()
        pdf_text += f"\n--- End of {file.name} ---\n"
        
    st.markdown("### Extracted Text")
    with st.expander("Show Raw Text"):
        st.text(pdf_text)
    
    st.info("Starting ADK Workflow...")
    
    # Initialize ADK components
    session_service = InMemorySessionService()
    
    # Create session synchronously
    asyncio.run(session_service.create_session(
        app_name="agents", 
        user_id="user_1", 
        session_id="session_1"
    ))
    
    runner = Runner(app=qui_tam_app, session_service=session_service)
    
    # Prepare the UI for real-time updates
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("1. Extractor Agent")
        extractor_box = st.empty()
        
    with col2:
        st.subheader("2. Auditor Agent")
        auditor_box = st.empty()
        
    with col3:
        st.subheader("3. Legal Writer Agent")
        legal_box = st.empty()

    extractor_log = ""
    auditor_log = ""
    legal_log = ""
    
    current_agent = "ExtractorAgent" # Default starting agent
    
    # Run the workflow
    events = runner.run(
        user_id="user_1",
        session_id="session_1",
        new_message=types.Content(parts=[types.Part(text=f"Please analyze these documents for fraud:\n\n{pdf_text}")])
    )
    
    for event in events:
        # Route accurately based on the author of the event
        if event.author in ["ExtractorAgent", "AuditorAgent", "LegalWriterAgent"]:
            current_agent = event.author

        if event.author not in ["user", "tool"] and event.author != "QuiTamWorkflow":
            content_text = ""
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        content_text += part.text + "\n"
                    if part.function_call:
                        content_text += f"**[Tool Call: {part.function_call.name}]**\n"
            
            if current_agent == "ExtractorAgent":
                extractor_log += content_text
                extractor_box.info(extractor_log)
            elif current_agent == "AuditorAgent":
                auditor_log += content_text
                auditor_box.warning(auditor_log)
            elif current_agent == "LegalWriterAgent":
                legal_log += content_text
                legal_box.success(legal_log)
        
        elif event.author == "tool":
            content_text = ""
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.function_response:
                        content_text += f"**[Tool Response: {part.function_response.name}]**\n"
            
            if current_agent == "ExtractorAgent":
                extractor_log += content_text
                extractor_box.info(extractor_log)
            elif current_agent == "AuditorAgent":
                auditor_log += content_text
                auditor_box.warning(auditor_log)
            elif current_agent == "LegalWriterAgent":
                legal_log += content_text
                legal_box.success(legal_log)

    st.success("Investigation Complete!")
    
    if legal_log:
        st.info("Generating Final Complaint Memo PDF...")
        # Create PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=11)
        
        # Replace problematic unicode characters that FPDF's default font doesn't handle well
        safe_text = legal_log.encode('latin-1', 'replace').decode('latin-1')
        
        pdf.multi_cell(0, 7, txt=safe_text)
        pdf_file_path = "Draft_Complaint_Memo.pdf"
        pdf.output(pdf_file_path)
        
        with open(pdf_file_path, "rb") as f:
            st.download_button(
                label="📥 Download Complaint Memo (PDF)",
                data=f,
                file_name="Draft_Complaint_Memo.pdf",
                mime="application/pdf"
            )
