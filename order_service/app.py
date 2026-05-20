from fastapi import FastAPI, HTTPException, Depends, Request
from sqlalchemy.orm import Session
import models
from jose import jwt
from auth_utils import verify_token, verify_service
from database import SessionLocal,engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




@app.post("/post_order")
def crate_order(value, product_name, quantity, user=Depends(verify_token), db: Session=Depends(get_db)):
    new_order = models.Order(
        price=value,
        item_name=product_name,
        quantity=quantity,
        user_id=user["sub"]
    )

    db.add(new_order)
    db.commit()

    return {"message": "Order created"}

@app.get("/get_order")
def get_all_orders(user=Depends(verify_token), db: Session= Depends(get_db)):

    orders = db.query(models.Order).filter(
        models.Order.user_id == user["sub"]
    ).all()
    return orders

@app.get("/get_order/{orderid}")
def get_specific_order(orderid: str, user=Depends(verify_token), db:Session = Depends(get_db)):

    order = db.query(models.Order).filter(models.Order.id == orderid).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.get("/internal/get_order/{orderid}")
def get_order_internal(
    orderid: int,
    db: Session = Depends(get_db),
    service=Depends(verify_service)
):
    order = db.query(models.Order).filter(models.Order.id == orderid).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order
    

    

