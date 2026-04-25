# Qui Tam Forensic Investigator ⚖️

An advanced, multi-agent AI system built using **Google Agent Development Kit (ADK) 2.0** and **Gemini 2.0 Flash**. This tool functions as an automated "First-Pass" intake agent that analyzes messy, unstructured government-adjacent documents (such as invoices, medical records, and corporate filings) to detect False Claims Act violations and automatically generate formal legal complaint memos.

## 🚀 Key Features

- **Multi-Agent Orchestration**: A `SequentialAgent` workflow coordinates specialized sub-agents:
  - **Extractor Agent**: Parses dense PDFs and extracts key structured entities (dates, patient names, billing codes, amounts).
  - **Auditor Agent**: Cross-references the extracted entities against a local regulatory database (`regulations.txt`) using tool calls to identify fraud red flags (e.g., Duplicate Billing, Upcoding, Kickbacks).
  - **Legal Writer Agent**: Synthesizes the extracted facts and identified violations into a beautifully formatted, court-ready draft complaint memo.
- **Real-Time Streamlit Dashboard**: Provides a highly visual, three-column layout showing the exact chain of thought, tool calls, and outputs for each agent in real time.
- **Dynamic File Parsing**: Extracts text cleanly from multiple uploaded PDF files at once.
- **PDF Memo Generation**: Once the investigation is complete, the final legal complaint is packaged and offered as a downloadable PDF file.

## 🛠️ Tech Stack

- **Python 3.9+**
- **Google ADK 2.0** (`google-adk`, `google-genai`)
- **Gemini 2.0 Flash** (for high-speed, cost-effective reasoning)
- **Streamlit** (Frontend Dashboard)
- **PyPDF** (Document parsing)
- **FPDF** (Automated PDF export)

## 📦 Setup Instructions

1. **Clone the repository:**
```bash
git clone git@github.com:sathwik0312/qui_tam_investigator.git
cd qui_tam_investigator/qui_tam_investigator
```

2. **Set up your Virtual Environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install Dependencies:**
```bash
pip install google-adk google-genai streamlit pypdf pydantic fpdf python-dotenv
```

4. **Add your Gemini API Key:**
Create a `.env` file in the `qui_tam_investigator` directory and add your key:
```env
GEMINI_API_KEY=your_actual_api_key_here
```

## 🎮 How to Run

Launch the Streamlit app:
```bash
streamlit run app.py
```
The app will automatically open in your default browser (typically at `http://localhost:8501`). Upload your documents (e.g., `test_invoice.pdf` or complex legal documents) and click **Start Investigation**!

## 📂 Project Structure

- `app.py`: The main Streamlit dashboard. Handles file uploads, ADK session initialization, event parsing, and PDF memo generation.
- `agents.py`: Contains the Google ADK configuration (State definitions, LlmAgents, and the main SequentialAgent).
- `regulations.txt`: A local, simulated federal rulebook containing rules for the False Claims Act and Anti-Kickback Statute. Used by the Auditor Agent via the `search_regulations` tool.
- `generate_pdf.py`: A utility script to generate mock medical invoices (`test_invoice.pdf`) containing embedded duplicate billing fraud for testing.
- `test_run.py`: A headless script for testing the ADK workflow sequentially in the terminal.
