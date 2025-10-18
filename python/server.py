# server.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

data_store = {"message": "Hello from Python FastAPI"}

@app.get("/data")
async def get_data():
    return data_store

@app.post("/data")
async def post_data(request: Request):
    new_data = await request.json()
    data_store.update(new_data)
    print("Received data in Python server:", new_data)
    return JSONResponse({"status": "success", "received": new_data})

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
