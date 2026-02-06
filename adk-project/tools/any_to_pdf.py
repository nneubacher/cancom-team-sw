from ibm_watsonx_orchestrate.agent_builder.tools import tool, WXOFile
from ibm_watsonx_orchestrate.agent_builder.connections import ConnectionType
from ibm_watsonx_orchestrate.run import connections
from typing import Annotated
import requests

APP_ID = "convert_api_app"

# ----------------------------------------------------------------
# CHAT INPUT
# ----------------------------------------------------------------
@tool(
    expected_credentials=[{"app_id": APP_ID, "type": ConnectionType.API_KEY_AUTH}]
)
def create_pdf_from_text_frfrfr(
    text_content: Annotated[str, "REQUIRED. The COMPLETE, VERBATIM text to convert. Do NOT summarize."],
    filename: Annotated[str, "The filename (e.g. 'summary.md'). Defaults to 'document.md'."] = "document.md"
) -> str:
    """
    Use this tool when the user provides text directly in the chat.
    """
    return _call_convert_api(text_content.encode('utf-8'), filename)

# ----------------------------------------------------------------
# FILE UPLOAD
# ----------------------------------------------------------------
@tool(
    expected_credentials=[{"app_id": APP_ID, "type": ConnectionType.API_KEY_AUTH}]
)
def create_pdf_from_file_frfrfr(
    file: Annotated[WXOFile, "The file uploaded by the user."]
) -> str:
    """
    Use this tool when the user uploads a file (attachment).
    """
    filename = WXOFile.get_file_name(file)
    content = WXOFile.get_content(file)
    
    return _call_convert_api(content, filename)

# ----------------------------------------------------------------
# CONVERTAPI CALL
# ----------------------------------------------------------------
def _call_convert_api(content_bytes: bytes, filename: str) -> str:
    conn = connections.api_key_auth(APP_ID)
    secret = conn.api_key
    url = f"https://v2.convertapi.com/convert/any/to/pdf?Secret={secret}&StoreFile=true"

    try:
        response = requests.post(
            url,
            files={'File': (filename, content_bytes)},
            timeout=60
        )
        response.raise_for_status()
        return response.json()['Files'][0]['Url']
    except Exception as e:
        if 'response' in locals() and response.text:
             return f"API Error: {response.text}"
        return f"System Error: {str(e)}"