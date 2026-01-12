from typing import TypedDict,Optional
from pydantic import BaseModel
 
class EmailState(TypedDict):
    raw_email: str
    parsed_email: Optional[str] = None
    intent: Optional[str] = None
    result: Optional[str] = None