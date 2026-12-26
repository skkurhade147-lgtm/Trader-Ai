from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Trader-Ai")

@app.get("/")
def home():
    return {
        "software": "Trader-Ai",
        "status": "Running",
        "message": "Welcome to Trader-Ai"
    }

@app.get("/health")
def health():
    return {
        "status": "OK",
        "time": datetime.now().isoformat()
    }

@app.get("/market")
def market():
    return {
        "symbol": "NIFTY",
        "data_status": "Not Connected",
        "price": None
    }

@app.get("/signal")
def signal():
    return {
        "symbol": "NIFTY",
        "signal": "WAIT",
        "message": "Live market data not connected"
    }
