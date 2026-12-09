from typing import List, Optional
from app.schemas.item import ItemCreate, ItemResponse


class ItemService:
    def __init__(self) -> None:
        self._items: List[ItemResponse] = [
            ItemResponse(id=1, title="Sample Item", description="Initial item", price=19.99)
        ]
        self._counter = 1

    def get_all(self) -> List[ItemResponse]:
        return self._items

    def get_by_id(self, item_id: int) -> Optional[ItemResponse]:
        return next((item for item in self._items if item.id == item_id), None)

    def create(self, item_in: ItemCreate) -> ItemResponse:
        self._counter += 1
        new_item = ItemResponse(id=self._counter, **item_in.model_dump())
        self._items.append(new_item)
        return new_item


item_service = ItemService()
