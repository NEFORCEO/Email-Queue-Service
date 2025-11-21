from fastapi import APIRouter

from api.broker.broker import broker
from schemas.response_schema import ResponseSchema
from schemas.types_schema import EmailSchema
from config.config import QUEUE


router = APIRouter(tags=["Отправка смс"], prefix="/email")



@router.post('/send', response_model=ResponseSchema)
async def send_message_to_email(param: EmailSchema):
    await broker.publish(
        param.model_dump(),
        queue=QUEUE
    )
    return {"status_code": 200, "message": f"Сообщение было отправлено на почту {param.email}"}