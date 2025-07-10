from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

nums = {}
@app.post("/calculate/{Sum}")
async def root(num1: int, num2: int):
    return {f"result: {num1 + num2}"}