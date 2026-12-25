from fastapi import FastAPI
from enum import StrEnum
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

class ModelName(StrEnum):
    alexnet = "alexnet"
    strnet = "strnet"
    lenet = "lenet"

app = FastAPI()

@app.post("/items/")
async def get_item(item: Item):
    net = item.price + (item.tax or 0)
    item_dict = item.model_dump()
    item_dict["total_price"] = net
    
    return item_dict

fake_items_db = [{"item_name": "foo"}, {"item_name": "bazz"}, {"item_name": "bar"}]

@app.get("/user/{user_id}/items/{item_id}")
async def read_items(user_id: int, item_id: str, q: str, short: bool = False):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({ "q": q})
    if not short:
        item.update(
            {"description": "This is an amazing product that has a long description"}
        )
    return item
    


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


