from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from response import api_response
from schemas import MenuItemCreate
from schemas import MenuItemUpdate
from services import (
    create_menu_item,
    get_all_menu_items,
    get_menu_item_by_id,
    update_menu_item,
    delete_menu_item
)

router = APIRouter(
    prefix="/menu-items",
    tags=["Menu Items"]
)


@router.post("")
def create(
    item: MenuItemCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    menu_item = create_menu_item(db, item)

    return api_response(
        status_code=201,
        message="Thêm món ăn thành công",
        error=None,
        data=menu_item,
        path=str(request.url.path)
    )


@router.get("")
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):
    menu_items = get_all_menu_items(db)

    return api_response(
        status_code=200,
        message="Lấy danh sách món ăn thành công",
        error=None,
        data=menu_items,
        path=str(request.url.path)
    )


@router.get("/{item_id}")
def get_by_id(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    menu_item = get_menu_item_by_id(db, item_id)

    return api_response(
        status_code=200,
        message="Lấy thông tin món ăn thành công",
        error=None,
        data=menu_item,
        path=str(request.url.path)
    )


@router.put("/{item_id}")
def update(
    item_id: int,
    item: MenuItemUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    menu_item = update_menu_item(
        db,
        item_id,
        item
    )

    return api_response(
        status_code=200,
        message="Cập nhật món ăn thành công",
        error=None,
        data=menu_item,
        path=str(request.url.path)
    )


@router.delete("/{item_id}")
def delete(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    delete_menu_item(db, item_id)

    return api_response(
        status_code=200,
        message="Xóa món ăn thành công",
        error=None,
        data=None,
        path=str(request.url.path)
    )