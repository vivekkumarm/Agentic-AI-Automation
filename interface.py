import app
import task as task
import utility as utility
import task as taskstatus
import taskdetails as taskdetails
import fileprocess as fileprocess
from dataclasses import dataclass
from typing import Callable,List,Dict,Any,Optional

@dataclass
class AgentStatus:

    messages : List[Dict[str,Any]]
    task: str
    current_stp : str
    results : Dict[str,Any]
    completed_steps:List[str]
    error : Optional[str] = None
