from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate


def create_menu_item(db: Session, item: MenuItemCreate):
    # Kiểm tra trùng dish_code
    existing = db.query(MenuItem).filter(
        MenuItem.dish_code == item.dish_code
    ).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dish code already exists"
        )

    menu_item = MenuItem(
        dish_code=item.dish_code,
        dish_name=item.dish_name,
        calorie_count=item.calorie_count,
        price=item.price,
        status=item.status
    )

    db.add(menu_item)
    db.commit()
    db.refresh(menu_item)

    return menu_item


def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()


def get_menu_item_by_id(db: Session, item_id: int):
    menu_item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    return menu_item


def update_menu_item(
    db: Session,
    item_id: int,
    item: MenuItemUpdate
):
    menu_item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    duplicate = db.query(MenuItem).filter(
        MenuItem.dish_code == item.dish_code,
        MenuItem.id != item_id
    ).first()

    if duplicate:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dish code already exists"
        )

    menu_item.dish_code = item.dish_code
    menu_item.dish_name = item.dish_name
    menu_item.calorie_count = item.calorie_count
    menu_item.price = item.price
    menu_item.status = item.status

    db.commit()
    db.refresh(menu_item)

    return menu_item


def delete_menu_item(db: Session, item_id: int):
    menu_item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    db.delete(menu_item)
    db.commit()

    return None