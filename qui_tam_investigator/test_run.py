import asyncio
from pypdf import PdfReader
from google.genai import types
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from agents import app as qui_tam_app
from dotenv import load_dotenv

load_dotenv()

async def main():
    reader = PdfReader("test_invoice.pdf")
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text()
    
    print("Extracted PDF Text:")
    print(pdf_text)
    print("-" * 50)
    
    session_service = InMemorySessionService()
    await session_service.create_session(app_name="agents", user_id="test_user", session_id="test_session")
    runner = Runner(app=qui_tam_app, session_service=session_service)
    
    print("Starting investigation...\n")
    
    events = runner.run(
        user_id="test_user",
        session_id="test_session",
        new_message=types.Content(parts=[types.Part(text=f"Please analyze this medical invoice for fraud:\n\n{pdf_text}")])
    )
    
    for event in events:
        print("Author:", event.author)
        print("Actions:", event.actions)
        if event.content and event.content.parts:
            print("Parts:", [p.model_dump() for p in event.content.parts])

            
if __name__ == "__main__":
    asyncio.run(main())
