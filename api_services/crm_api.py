from fastapi import FastAPI, HTTPException
import sqlite3

app = FastAPI()

# Ensure DB and table exist on import/startup
conn = sqlite3.connect("telecom.db", check_same_thread=False)
cur = conn.cursor()
cur.execute(
    "CREATE TABLE IF NOT EXISTS customers (customer_id TEXT PRIMARY KEY, mobile TEXT)"
)
conn.commit()


@app.post("/validate_customer")
def validate_customer(mobile: str):
    try:
        customer_id = "CUST-" + mobile[-4:]

        conn.execute(
            "INSERT OR REPLACE INTO customers (customer_id, mobile) VALUES (?,?)",
            (customer_id, mobile)
        )

        conn.commit()

        return {"customer_id": customer_id}
    except Exception as e:
        # Return a JSON error rather than a plain 500 body
        raise HTTPException(status_code=500, detail=str(e))