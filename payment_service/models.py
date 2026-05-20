from sqlalchemy import Column, Integer, String
from database import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String)  # comes from JWT
    order_id = Column(String)
    status = Column(String)
    amount = Column(Integer)
