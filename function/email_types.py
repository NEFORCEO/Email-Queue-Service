import aiosmtplib
from email.message import EmailMessage
from config.config import Config


msg = EmailMessage()

    
async def send_email(to_email: str, message: str):
    msg["From"] = Config.EMAIL
    msg["To"] = to_email
    msg["Subject"] = Config.MESSAGE
    msg.set_content(message)
    
    await aiosmtplib.send(
        msg,
        hostname= Config.HOST_NAME,
        port= Config.PORT,
        start_tls=True,
        username=Config.USERNAME,
        password= Config.PASSWORD  
        )