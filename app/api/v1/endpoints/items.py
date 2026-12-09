from typing import List
from fastapi import APIRouter, HTTPException, status
from app.schemas.item import ItemCreate, ItemResponse
from app.services.item_service import item_service

router = APIRouter()


@router.get("", response_model=List[ItemResponse])
async def list_items():
    return item_service.get_all()


@router.post("", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item_in: ItemCreate):
    return item_service.create(item_in)


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    item = item_service.get_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )
    return item
