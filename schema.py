from pydantic import BaseModel
from typing import Optional


class Receipt(BaseModel):
    store_name : Optional[str]
    date : Optional[str]   # ISO format : YYYY-MM-DD
    total_amount : Optional[float]
