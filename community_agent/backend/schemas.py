from pydantic import BaseModel
from typing import Optional, List

class EventRequest(BaseModel):
    user_query: str
    event_data: Optional[List[dict]] = None

class EventResponse(BaseModel):
    response_text: str
    source_data: Optional[List[dict]] = None