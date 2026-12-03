from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.post("/health")
def health():
    return {
        "status": "ok",
        "message": "ok"
    }