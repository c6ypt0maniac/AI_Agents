from langchain_core.tools import tool
import re
import requests
from markdownify import markdownify


@tool
def visit_website(url: str) -> str:
    """USe this tool to visit URLs obtained from the search results and extract the main content of the webpage in markdown format
    Arg:
        url: The url link of the webpage to visit
    """
    #send request

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    #conver the HTML to markdown

    markdown_content = markdownify(response.text).strip()
    markdown_content = re.sub(r"\n{3,}", "\n\n", markdown_content)

    return markdown_content

