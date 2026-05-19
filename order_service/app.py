from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import models
from auth_utils import verify_token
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
    orders = db.query(models.Order).filter(models.Order).filter(
        models.Order.user_id == user["sub"]
    )
    return orders
# @app.get("/get_order/{id}")
# def get_specific_order(id: str, user=Depends(verify_token))):
#     if id not in d:
#         raise HTTPException(status_code=404, detail="Order not found")
#     return d[id]

    

