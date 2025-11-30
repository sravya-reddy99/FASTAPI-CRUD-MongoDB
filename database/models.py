from pydantic import BaseModel
from datetime import datetime

class ToDo(BaseModel):
    title: str
    description: str | None = None
    is_completed: bool = False
    is_deleted: bool = False
    creation: int = int(datetime.timestamp(datetime.now()))