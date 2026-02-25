from fastapi import FastAPI
import sqlite3
import uuid

app = FastAPI()

conn = sqlite3.connect("telecom.db", check_same_thread=False)


@app.post("/create_order")
def create_order(customer_id: str, plan: str):

    order_id = "ORD-" + str(uuid.uuid4())[:8]

    conn.execute(
        "INSERT INTO orders VALUES (?,?,?,?)",
        (order_id, customer_id, plan, "created")
    )

    conn.commit()

    return {
        "order_id": order_id
    }