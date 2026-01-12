from pydantic import BaseModel
from typing import Optional


class Receipt(BaseModel):
    store_name : Optional[str]
    date : Optional[str]
    total_amount : Optional[float]
