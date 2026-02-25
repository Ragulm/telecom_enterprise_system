from fastapi import FastAPI
import sqlite3

app = FastAPI()

conn = sqlite3.connect("telecom.db", check_same_thread=False)


@app.post("/activate_service")
def activate_service(order_id: str):

    conn.execute(
        "UPDATE orders SET status=? WHERE order_id=?",
        ("activated", order_id)
    )

    conn.commit()

    return {
        "status": "activated"
    }