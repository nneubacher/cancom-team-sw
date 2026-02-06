from ibm_watsonx_orchestrate.agent_builder.tools import tool
from ibm_watsonx_orchestrate.agent_builder.connections import ConnectionType
from ibm_watsonx_orchestrate.run import connections
from typing import Annotated
import requests

APP_ID = "convert_api_app"

@tool(
    expected_credentials=[{"app_id": APP_ID, "type": ConnectionType.API_KEY_AUTH}]
)
def convert_html_to_pdf(
    html_content: Annotated[str, "REQUIRED. The COMPLETE HTML content to convert to PDF. Must include full HTML document."],
    filename: Annotated[str, "The output filename (without extension). Defaults to 'document'."] = "document"
) -> str:
    """
    Converts HTML content to PDF using ConvertAPI.
    
    This tool takes complete HTML content (including <html>, <head>, <body> tags)
    and converts it to a PDF document.
    
    Use this tool when:
    - You have HTML content from create_structured_html that needs to be converted to PDF
    - User wants the final PDF output from formatted HTML
    
    IMPORTANT: Pass the COMPLETE HTML output from create_structured_html, not truncated.
    """
    conn = connections.api_key_auth(APP_ID)
    secret = conn.api_key
    url = f"https://v2.convertapi.com/convert/html/to/pdf?Secret={secret}&StoreFile=true"
    
    response = None
    try:
        response = requests.post(
            url,
            files={'File': (f'{filename}.html', html_content.encode('utf-8'))},
            timeout=60
        )
        response.raise_for_status()
        pdf_url = response.json()['Files'][0]['Url']
        return f"✅ PDF created successfully!\n\nDownload URL: {pdf_url}\n\nFilename: {filename}.pdf"
    
    except Exception as e:
        if response is not None and hasattr(response, 'text') and response.text:
            return f"❌ API Error: {response.text}"
        return f"❌ System Error: {str(e)}"

# Made with Bob
