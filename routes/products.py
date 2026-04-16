from fastapi import APIRouter,Depends
from database import db
from bson import ObjectId
from middleware.auth_middleware import get_current_user

router = APIRouter()
@router.post("/")
async def create_product(product: dict,user=Depends(get_current_user)):
    
    result = await db.products.insert_one(product)

    return {
        "msg": "Product added",
        "id": str(result.inserted_id),
        "created_by": user["id"]
    }
@router.get("/")
async def get_products(user=Depends(get_current_user)):
    products = []
    async for p in db.products.find():
        p["_id"] = str(p["_id"])
        products.append(p)
    return products

@router.get("/{id}")
async def get_product(id: str,user=Depends(get_current_user)):
    product = await db.products.find_one({"_id": ObjectId(id)})

    if not product:
        return {"msg": "Product not found"}
    
    product["_id"] = str(product["_id"])

    return product
    
##{
   ## "name": "KASHMIRI-MIX",
  ##  "description": "XYZ",
   #### "price": 290,
  ##  "stock": 100,
   ## "category": "APPLE"
##}
##{
 ## "product_id": "69df1cd9847c11ad60e47cba",
  ##"quantity": 100
##}