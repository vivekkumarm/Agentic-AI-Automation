import openai
from langchain_core.tools import ToolException
from langgraph.graph import StateGraph
from typer.cli import state

import interface as I
import app
import task as node
import utility as utility
import taskdetails as taskdetails
import fileprocess as fileprocess
import tools as tools
import os
from dotenv import load_dotenv
load_dotenv()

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


    async def palnner_node(self,state: I.AgentStatus) -> I.AgentStatus:
        task = state.task
        planning_prompt = f"""
                Given the task: "{task}"

                Break this down into specific, actionable steps.
                Consider what tools and resources are needed.
                Provide a structured plan as a JSON list of steps.

                Available tools: {[tool.name for tool in self.tools]}
                """

        try:
            client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            response = client.chat.completions.create(
                model=os.getenv("MODEL_PATH"),
                prompt=planning_prompt,
                messages=[{"role": "user", "content": planning_prompt}]
            )

            plan = response.choices[0].message.content
            state.messages.append({"role": "planner", "content": plan})
            state.current_step = "planning_complete"

        except Exception as e:
            state.error = f"Planning failed: {str(e)}"

        return state


    async def executor_node(self,state: I.AgentStatus) -> I.AgentStatus:
        """Execute the planned steps"""
        if state.error:
            return state

        # Extract execution steps from planner output
        execution_results = []

        # Simulate tool execution based on task type
        task_lower = state.task.lower()

        if "search" in task_lower or "research" in task_lower:
            result = self.tools[0]._run(state.task)  # Web search
            execution_results.append(f"Search: {result}")

        if "analyze" in task_lower or "data" in task_lower:
            result = self.tools[1]._run("sample_data")  # Data analysis
            execution_results.append(f"Analysis: {result}")

        if "create" in task_lower or "write" in task_lower or "content" in task_lower:
            result = self.tools[2]._run(state.task)  # Content generation
            execution_results.append(f"Content: {result}")

        if "email" in task_lower or "send" in task_lower:
            result = self.tools[3]._run("user@example.com", "Task Result", "Generated content")
            execution_results.append(f"Email: {result}")

        state.results["execution"] = execution_results
        state.current_step = "execution_complete"
        state.messages.append({"role": "executor", "content": str(execution_results)})

        return state

    async def reviewer_node(self,status: I.AgentStatus) -> I.AgentStatus:
        """Review and validate the execution results"""
        if state.error:
            return state

        review_prompt = f"""
                Review the execution results for the task: "{state.task}"

                Results: {state.results.get('execution', [])}

                Assess:
                1. Completeness
                2. Quality  
                3. Accuracy
                4. Any needed improvements

                Provide a brief review and score (1-10).
                """

        try:
            client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            response = client.chat.completions.create(
                model=os.getenv("MODEL_PATH"),
                messages=[{"role": "user", "content": review_prompt}]
            )

            review = response.choices[0].message.content
            state.results["review"] = review
            state.current_step = "review_complete"
            state.messages.append({"role": "reviewer", "content": review})

        except Exception as e:
            state.error = f"Review failed: {str(e)}"

        return state

    async def finalizer_node(self, state: I.AgentStatus) -> I.AgentStatus:
        """Finalize and format the results"""
        if state.error:
            return state

        # Create final summary
        summary = {
            "task": state.task,
            "status": "completed" if not state.error else "failed",
            "steps_completed": state.completed_steps,
            "results": state.results,
            "messages": state.messages
        }

        state.results["final_summary"] = summary
        state.current_step = "complete"

        return state

