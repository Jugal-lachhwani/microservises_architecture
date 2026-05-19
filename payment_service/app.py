from fastapi import FastAPI,  HTTPException
import uuid
import requests
from logging import Logger

app = FastAPI()

d = {}

@app.post("/payment")
def crate_order(payment_method, order_id):
    payment_id = str(uuid.uuid1())
    print("The Payment Id is created", payment_id)
    print(order_id)
    print(f"http://localhost:8001/get_order/{order_id}")
    try:
        order = requests.get(f"http://localhost:8001/get_order/{order_id}")
    except:
        print("The url is not working or not valid")
    print("The url is fine", order)
    if order.status_code != 200:
        raise HTTPException(status_code=404, detail="Order not found")
    print("We got the order", order)
    order_data = order.json()
    payable_amount = order_data["value"]
    d[payment_id] = {"payment_id": payment_id,"paymnet_method": payment_method, "order_id": order_id}
    return f"Your payable amount is {payable_amount}"
