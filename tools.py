from langchain_core.tools import BaseTool
from dotenv import load_dotenv
import app
import taskstatus as task
import utility as utility
import taskstatus as taskstatus
import fileprocess as fileprocess
load_dotenv()
import openai

class WebSearchTools(BaseTool):
    name = "Web Search"
    description = "A simple web search tool"

    def run(self,query: str)->str:
        return f"Searching {query}"


class DataAnalysisTools(BaseTool):
    name = "Data Analysis"
    description = "A simple data analysis tool"

    def run(self,query:str)->str:
        return f"Data analysis tool called {query}"

class ContentGenerationTools(BaseTool):
    name = "Content Generation"
    description = "A simple content generation tool"

    def run(self,query:str)->str:
        return f"Content generation tool called {query}"

