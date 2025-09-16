import app
import task as task
import utility as utility
import task as node
import taskdetails as taskdetails
import fileprocess as fileprocess

class MasterAgent:
    def __init__(self):
        self.node = node.Node()
        self.node_history = []


