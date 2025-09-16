from enum import Enum

import app
import taskstatus as task
import utility as utility
import taskstatus as taskstatus
import fileprocess as fileprocess

class TaskType(Enum):
    RESEARCH = "research"
    DATA_ANALYSIS = "data_analysis"
    CONTENT_CREATION = "content_creation"
    WEB_SCRAPING = "web_scraping"
    EMAIL_AUTOMATION = "email_automation"