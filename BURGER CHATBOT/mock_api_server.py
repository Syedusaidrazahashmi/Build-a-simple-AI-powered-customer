"""
Run in a separate terminal for local testing (no real API needed):
    python mock_api_server.py
Then set BASE_API_URL=http://localhost:9000 in your .env
"""
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mock API")

ORDERS = {
    "ORD-1234": {"order_id": "ORD-1234", "status": "In Transit",
                 "estimated_delivery": "2026-04-25", "carrier": "FedEx"},
    "ORD-5678": {"order_id": "ORD-5678", "status": "Delivered",
                 "delivered_on": "2026-04-10"},
}
USERS = {
    "USR-001": {"user_id": "USR-001", "name": "Alice", "email": "alice@example.com", "plan": "Premium"},
    "USR-002": {"user_id": "USR-002", "name": "Bob",   "email": "bob@example.com",   "plan": "Free"},
}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in ORDERS:
        raise HTTPException(404, f"Order {order_id} not found")
    return ORDERS[order_id]

@app.get("/users/{user_id}")
def get_user(user_id: str):
    if user_id not in USERS:
        raise HTTPException(404, f"User {user_id} not found")
    return USERS[user_id]

class RefundReq(BaseModel):
    order_id: str
    reason: str

@app.post("/refund")
def refund(req: RefundReq):
    if req.order_id not in ORDERS:
        raise HTTPException(404, f"Order {req.order_id} not found")
    return {"refund_id": f"REF-{req.order_id}", "status": "Approved",
            "credit_days": "3-5 business days"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)
