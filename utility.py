import app
import task as task
import task as taskstatus
import taskdetails as taskdetails
import fileprocess as fileprocess

class send_email:
    def __init__(self,to_mail,from_mail,subject,body):
        self.to_mail = to_mail
        self.from_mail = from_mail
        self.subject = subject
        self.body = body

