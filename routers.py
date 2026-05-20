from fastapi import APIRouter,Depends,HTTPException
from schemas import ItemS,ItemResponse
from models import Item
from database import get_db,AsyncSession
from typing import List
from sqlalchemy import select
router=APIRouter()
@router.post("/items",response_model=ItemResponse)
async def create(item:ItemS,db:AsyncSession=Depends(get_db)):
    item=Item(**item.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item
@router.get("/items/{id}",response_model=ItemResponse)
async def read(id:int,db:AsyncSession=Depends(get_db)):
    item=(await db.get(Item,id))
    if not item:
        raise HTTPException(status_code=404,detail="Item not found")
    return item

@router.get("/items",response_model=List[ItemResponse])
async def read_all(db:AsyncSession=Depends(get_db)):
    items=(await db.execute(select(Item))).scalars().all()
    return items

@router.put("/item/{id}")
async def update(id:int,item:ItemS,db:AsyncSession=Depends(get_db)):
    db_item=(await db.get(Item,id))
    if not db_item:
        raise HTTPException(status_code=404,detail="Item not found")
    for key,value in item.model_dump().items():
        setattr(db_item,key,value)
    await db.commit()
    return "Item has been update"
    
@router.delete("/items/{id}")
async def delete(id:int,db:AsyncSession=Depends(get_db)):
    db_item=(await db.get(Item,id))
    if not db_item:
        raise HTTPException(status_code=404,detail="Item not found")
    await db.delete(db_item)
    await db.commit()
    return "Item has been delete"
