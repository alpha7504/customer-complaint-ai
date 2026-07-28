from sqlalchemy import Column, Integer, String

from app.database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    customer_name = Column(String)
    product_name = Column(String)
    strength = Column(String)
    batch_number = Column(String)
    manufacturing_date = Column(String)
    expiry_date = Column(String)
    complaint_description = Column(String)
    severity = Column(String)
    priority = Column(String)
    next_action = Column(String)