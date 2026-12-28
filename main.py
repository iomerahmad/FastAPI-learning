from fastapi import FastAPI,Query,Path
from enum import StrEnum
from pydantic import BaseModel
from typing import Annotated
from pydantic import AfterValidator

class ItemResponse(BaseModel):
    item_id: int
    query: str
    size: float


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

@app.get("/item/{item_id}")
def read_item(item_id: Annotated[int, Path(title="Item_id", ge=1, le=1000)], 
            query: Annotated[str, Query(alias="q", min_length=1)],
            size: Annotated[float, Query(gt=0, le=12)]
            ) -> ItemResponse:
    return ItemResponse(item_id=item_id, query=query, size=size)

def id_check(id: str):
    if not id.startswith(("imdb-", "isbn-")):
        raise ValueError("Invalid ID!")
    return id

@app.get("/id/")
async def read_id(id: Annotated[str | None, AfterValidator(id_check)] = None):
    return {"id": id}

@app.post("/item/")
async def read_items(q: Annotated[str | None, Query(title="search query", description="search for query by names", min_length=3, max_length=50, deprecated=False)] = None):
    return {"q": q}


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


@app.get("/items/")
async def get_item(q: Annotated[str | None, Query(min_length=3, max_length=30)] = None, lim: Annotated[int | None, Query(ge=1, le=100)] = 10):
    if not q:
        return {"message": "No query was provided"}

    return {"q": q, "limit": lim}



