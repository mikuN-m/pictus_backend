from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Pictus backend is running!"}

@app.get("/status")
def get_status():
    return {"status": "ok", "detail": "Server is healthy"}