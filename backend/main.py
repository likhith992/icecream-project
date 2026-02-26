from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


icecreams = [
    {"id": 1, "name": "Vanilla", "price": 5000},
    {"id": 2, "name": "Chocolate", "price": 700000},
    {"id": 3, "name": "Strawberry", "price": 60000},
]

orders = []
order_id_counter = 1


@app.get("/icecreams")
def get_icecreams():
    return icecreams



@app.post("/orders")
def create_order(order: dict):
    global order_id_counter

    new_order = {
        "id": order_id_counter,
        "customer_name": order["customer_name"],
        "items": order["items"],
        "total": order["total"],
        "status": "pending",
    }

    orders.append(new_order)
    order_id_counter += 1

    return new_order



@app.get("/orders")
def get_orders():
    return orders



@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")



@app.put("/orders/{order_id}")
def update_order(order_id: int, updated: dict):
    for order in orders:
        if order["id"] == order_id:
            order["status"] = updated.get("status", order["status"])
            return order
    raise HTTPException(status_code=404, detail="Order not found")

@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    for order in orders:
        if order["id"] == order_id:
            orders.remove(order)
            return {"message": "Order deleted"}
    raise HTTPException(status_code=404, detail="Order not found")