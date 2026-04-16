from fastapi import APIRouter, HTTPException,Depends
from database import db
from bson import ObjectId
from middleware.auth_middleware import get_current_user

router = APIRouter()

@router.post("/add")
async def add_to_cart(data: dict, user=Depends(get_current_user)):

    user_id = user["id"]

    product = await db.products.find_one({
        "_id": ObjectId(data["product_id"])
    })

    if not product:
        return {"msg": "Product not found"}

    existing = await db.carts.find_one({
        "user_id": user_id,
        "items.product_id": data["product_id"]
    })

    if existing:
        await db.carts.update_one(
            {
                "user_id": user_id,
                "items.product_id": data["product_id"]
            },
            {
                "$inc": {"items.$.quantity": data["quantity"]}
            }
        )
    else:
        await db.carts.update_one(
            {"user_id": user_id},
            {
                "$push": {
                    "items": {
                        "product_id": data["product_id"],
                        "quantity": data["quantity"]
                    }
                }
            },
            upsert=True
        )

    return {"msg": "Cart updated successfully"}

@router.get("/")
async def get_cart(user=Depends(get_current_user)):

    user_id = user["id"]

    cart = await db.carts.find_one({
        "user_id": user_id
    })

    if not cart:
        return {"msg": "Cart not found"}

    cart["_id"] = str(cart["_id"])
    return cart