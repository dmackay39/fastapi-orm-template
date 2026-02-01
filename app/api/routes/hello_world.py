import uuid
from fastapi import APIRouter, HTTPException
from app.api.models.models import Message

router = APIRouter(prefix="/helloworld")

@router.get("/", response_model=Message)
async def get_hello_world():
    try:
        message = Message(id=uuid.uuid4(), content="Hello, World!")
        return message
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))