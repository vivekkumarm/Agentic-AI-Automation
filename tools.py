import os

from click import prompt
from langchain_core.tools import BaseTool
from dotenv import load_dotenv
import app
import task as task
import utility as utility
import task as taskstatus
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
        try:
            client = openai.OpenAI(
                api_key=os.getenv("OPENAI_API_KEY")
            )

            response = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL_NAME"),
                messages= [{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        except:

            return f"Content generation tool called {query}"

class EmailTools(BaseTool):
    name = "Email"
    description = "A simple email tool"

    def run(self,recipient:str,subject:str,body:str)->str:
        return f"Email sent to: {recipient} subject: {subject} body: {body} "

