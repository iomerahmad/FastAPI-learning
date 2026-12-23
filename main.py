from fastapi import FastAPI
from enum import StrEnum

class ModelName(StrEnum):
    alexnet = "alexnet"
    strnet = "strnet"
    lenet = "lenet"

app = FastAPI()

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "Message": "Deeplearning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    return {"model_name": model_name, "message": "Have some residuals"}

@app.get("/file/{file_path:path}")
async def read_path(file_path: str):
    return {"file_path": file_path}


