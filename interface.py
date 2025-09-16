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
    message : List[Dict[str,Any]]
    task: str
    current_stp : str
    result : Dict[str,Any]
    completed_step:List[str]
    error : Optional[str] = None
