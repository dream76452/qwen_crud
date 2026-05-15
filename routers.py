from fastapi import APIRouter,Depends,HTTPException,FastAPI
from shemas import ItemS,ItemResponse
from models import Item
from database import get_db,AsyncSession
router=APIRouter()
@router.post("/items",response_model=ItemResponse)
async def create(item:ItemS,db:AsyncSession=Depends(get_db)):
    item=Item(**item.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh()
    return item
# @router.get("/items/{id}",response_model=ItemResponse)
# async def read(id:int,db:AsyncSession=Depends(get_db)):
#     item=(await db.get(Item,id))
#     if not item:
#         raise HTTPException(status_code=404,detail="Item not found")
#     return item
