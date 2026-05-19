from fastapi import FastAPI, HTTPException
import uuid

app = FastAPI()

d = {}

@app.post("/post_order")
def crate_order(value, product_name):
    order_id = str(uuid.uuid1())
    d[order_id] = {"value": value, "product_name": product_name}
    return "Your Order has created"

@app.get("/get_order")
def get_all_orders():
    return d

@app.get("/get_order/{id}")
def get_specific_order(id: str):
    if id not in d:
        raise HTTPException(status_code=404, detail="Order not found")
    return d[id]

    

