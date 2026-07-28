from pydantic import BaseModel
from typing import Optional

class ComplaintRequest(BaseModel):
    prompt: str

class ComplaintResponse(BaseModel):
    customer_name: Optional[str] = None
    product_name: Optional[str] = None
    strength: Optional[str] = None
    batch_number: Optional[str] = None
    manufacturing_date: Optional[str] = None
    expiry_date: Optional[str] = None
    complaint_description: Optional[str] = None
    severity: Optional[str] = None
    priority: Optional[str] = None
    next_action: Optional[str] = None
    
class ComplaintEditRequest(BaseModel):
    complaint: dict
    instruction: str
    
    