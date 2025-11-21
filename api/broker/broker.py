from faststream.rabbit import RabbitBroker

from function.email_types import send_email
from config.config import QUEUE


broker = RabbitBroker()

@broker.subscriber(QUEUE)
async def email_consumer(data: dict):
    await send_email(to_email=data["email"], message=data["message"])