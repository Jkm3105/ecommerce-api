from fastapi import APIRouter,Depends
from utils.stripe import create_checkout_session
from database import db 
from middleware.auth_middleware import get_current_user
router = APIRouter()

from fastapi import APIRouter
from bson import ObjectId
import stripe

router = APIRouter()

@router.post("/checkout")
async def checkout(user=Depends(get_current_user)):

    user_id = user["id"]

    cart = await db.carts.find_one({"user_id": user_id})

    if not cart or not cart.get("items"):
        return {"msg": "Cart is empty"}

    line_items = []

    for item in cart["items"]:
        product = await db.products.find_one({
            "_id": ObjectId(item["product_id"])
        })

        if product:
            line_items.append({
                "price_data": {
                    "currency": "inr",
                    "product_data": {
                        "name": product["name"],
                    },
                    "unit_amount": int(product["price"] * 100)
                },
                "quantity": item["quantity"]
            })

    if not line_items:
        return {"msg": "No valid items in cart"}

    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=line_items,
        mode="payment",
        success_url="http://localhost:8000/order/success?session_id={CHECKOUT_SESSION_ID}",
        cancel_url="http://localhost:8000/cancel"
    )

    return {"checkout_url": session.url}

@router.get("/success")
async def payment_success(session_id: str):
    import stripe

    stripe.api_key = ""
    try:
        session = stripe.checkout.Session.retrieve(session_id)

        return {
            "status": "Payment successful ✅",
            "session_id": session_id,
            "payment_status": session.payment_status,
            "amount_total": session.amount_total / 100 if session.amount_total else None,
            "currency": session.currency,
            "customer_email": session.customer_email,
        }

    except Exception as e:
        return {"error": str(e)}