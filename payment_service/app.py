from fastapi import FastAPI, HTTPException, Depends, Request
from sqlalchemy.orm import Session
import models
from auth_utils import verify_token
from database import SessionLocal,engine
import requests

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY_SERVICE = "supersecret"
ALGORITHM = "HS256"

def create_service_token():
    payload = {
        "service": "payment_service",
        "exp": datetime.utcnow() + timedelta(minutes=5)
    }
    return jwt.encode(payload, SECRET_KEY_SERVICE, algorithm=ALGORITHM)

@app.post("/payment")
def crate_order(
    order_id: int,
    amount: float,
    request: Request,
    user=Depends(verify_token),
    db: Session = Depends(get_db)
):
    token = create_service_token()

    order = requests.get(
        f"http://localhost:8002/internal/get_order/{order_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    print(order.status_code)

    if order.status_code != 200:
        raise HTTPException(status_code=404, detail="Order not found")

    new_payment = models.Payment(
        order_id=order_id,
        amount=amount,
        status="success",
        user_id=user["sub"]
    )

    db.add(new_payment)
    db.commit()

    return {"message": "Payment created"}