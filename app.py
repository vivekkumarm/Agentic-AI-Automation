import gradio as gr
import numpy as np
from dotenv import load_dotenv
load_dotenv()
import langchain as lch
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import *
from langchain.tools import BaseTool
from langchain.schema import *
import os

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_PATH = os.getenv("MODEL_PATH")


def create_interface():
    pass


if __name__ == "__main__":
    print("Start AI Automation App")
    interface= create_interface()
    interface.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        debug=True,
    )
