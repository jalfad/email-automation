import smtplib
import os
import schedule
import time
from dotenv import load_dotenv
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

env_path = Path("C:/Users/jalfad/Desktop/automation/.env")
load_dotenv(dotenv_path=env_path)
def log(msg):
    with open("log.txt","a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}\n")

def send_email():
    log("Script started")
    email_sender = os.getenv("EMAIL_USER")
    email_password = os.getenv("EMAIL_PASS")
    email_receiver = os.getenv("EMAIL_TO")
    file_path = os.getenv("FILE_PATH")

    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT"))
    msg = MIMEMultipart()
    msg["From"] = email_sender
    msg["To"] = email_receiver
    msg["Subject"] = "Weekly Task Report"
     
    body = "Good day, Sir Rene,\n\n\n" \
           "Attached excel file is my Weekly task. \n\n\n" \
           "Thank you, \n" \
           "Jo"
    msg.attach(MIMEText(body, "plain"))
    
    try:
        with open(file_path, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())

        encoders.encode_base64(part)
        part.add_header(
            "Content-Disposition",
            f"attachment; filename={file_path}"
        )
        msg.attach(part)
    except Exception as e:
        #print("File error",e)
        log(f"File error: {e}")
        return
    
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(email_sender, email_password)
        server.sendmail(email_sender,email_receiver,msg.as_string())
        server.quit()
        #print("Email sent with attachment!")
        log("Email sent with attachment!")
    except Exception as e:
        #print("Email Error", e)
        log(f"Email Error: {e}")

if __name__ == "__main__":
    send_email()

#schedule.every(10).seconds.do(send_email)
#print("Waiting for friday...")
        

#while True:
   # schedule.run_pending()
    #time.sleep(60)
