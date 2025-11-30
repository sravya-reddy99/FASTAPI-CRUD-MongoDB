from datetime import datetime
from bson import ObjectId
from fastapi import FastAPI, APIRouter, HTTPException
from configurations import collection
from database.schemas import all_data
from database.models import ToDo

app = FastAPI()
router = APIRouter()


@router.get("/")
async def get_all_items():
    data = collection.find({"is_deleted": False})
    return all_data(data)

@router.post("/")
async def create_item(item: ToDo):
    try: 
        result = collection.insert_one(dict(item))
        return {"status Code": 201, "inserted_id": str(result.inserted_id)}
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
    
@router.put("/{item_id}")
async def update_item(item_id: str, item: ToDo):
    try:
        id = ObjectId(item_id)
        existing_doc = collection.find_one({"_id": id, "is_deleted": False})
        if not existing_doc:
            raise HTTPException(status_code=404, detail="Item not found")
        item.creation = int(datetime.timestamp(datetime.now()))
        result = collection.update_one(
            {"_id": id},
            {"$set": dict(item)}
        )
        return {"status Code": 200, "modified_count": result.modified_count}
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{item_id}")
async def delete_item(item_id: str):
    try:
        id = ObjectId(item_id)
        existing_doc = collection.find_one({"_id": id, "is_deleted": False})
        if not existing_doc:
            raise HTTPException(status_code=404, detail="Item not found")
        result = collection.update_one(
            {"_id": id},
            {"$set": {"is_deleted": True}}
        )
        return {"status Code": 200, "modified_count": result.modified_count}
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))

app.include_router(router)


