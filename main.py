from fastapi import FastAPI
from routes import auth, products, cart, order

app = FastAPI()

app.include_router(auth.router, prefix="/auth")
app.include_router(products.router, prefix="/products")
app.include_router(cart.router, prefix="/cart")
app.include_router(order.router, prefix="/order")