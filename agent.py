import json

import app
import task as task
import utility as utility
import task as node
import taskdetails as taskdetails
import fileprocess as fileprocess
import interface as I

class MasterAgent:
    def __init__(self):

        self.node = node.Node()
        self.node_history = []

    async def process_task(self, task: str, task_type: str) -> tuple[str, str]:
        """Process a task through the agentic system"""
        if not task.strip():
            return "Please enter a valid task.", ""

        # Initialize state
        initial_state = I.AgentStatus(
            messages=[],
            task=task,
            current_step="initialized",
            results={},
            completed_steps=[]
        )

        try:
            # Run the graph
            final_state = await self.node.graph.ainvoke(initial_state)

            # Format results
            if final_state.error:
                status = f"❌ Task failed: {final_state.error}"
                details = json.dumps(final_state.results, indent=2)
            else:
                status = f"✅ Task completed successfully!"
                details = json.dumps(final_state.results.get("final_summary", {}), indent=2)

            # Add to history
            self.node_history.append({
                "task": task,
                "type": task_type,
                "status": "completed" if not final_state.error else "failed",
                "timestamp": "now"
            })

            return status, details

        except Exception as e:
            error_msg = f"❌ System error: {str(e)}"
            return error_msg, ""

    def get_task_history(self) -> str:
        """Get formatted task history"""
        if not self.node_history:
            return "No tasks completed yet."

        history_text = "## Task History\n\n"
        for i, task in enumerate(reversed(self.node_history[-10:]), 1):  # Last 10 tasks
            status_icon = "✅" if task["status"] == "completed" else "❌"
            history_text += f"{i}. {status_icon} **{task['type']}**: {task['task']}\n"

        return history_text
