import base64
from typing import Annotated
from ibm_watsonx_orchestrate.agent_builder.tools import tool

@tool
def convert_safe_to_base64(
    text_content: Annotated[str, "The plain text string that needs to be converted."]
) -> str:
    """
    Encodes text to a Base64 string.
    """
    if not text_content:
        return ""
        
    try:
        return base64.b64encode(text_content.encode('utf-8')).decode('utf-8')
    except Exception as e:
        return f"Error: {str(e)}"