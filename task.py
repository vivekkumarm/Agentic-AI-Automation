from langchain_core.tools import ToolException
from langgraph.graph import StateGraph

import interface as I
import app
import task as node
import utility as utility
import taskdetails as taskdetails
import fileprocess as fileprocess
import tools as tools

class Node:
    def __init__(self):

        self.tools = [
            tools.WebSearchTools(),
            tools.EmailTools(),
            tools.DataAnalysisTools(),
            tools.ContentGenerationTools()
        ]

        self.tool_execution = ToolException(self.tools)
        self.graph = self._create_graph()

    def _create_graph(self):
        workflow = StateGraph(I.taskdetails)

        # Node
        workflow.add_node("Planner", self.palnner_node)
        workflow.add_node("executor", self.executor_node)
        workflow.add_node("reviewer", self.reviewer_node)
        workflow.add_node("finalizer", self.finalizer_node)
