# 🛒 E-Commerce API (FastAPI + MongoDB + Stripe)

A production-ready backend for an e-commerce application built with FastAPI.
This API supports authentication, product management, cart operations, and Stripe-based checkout.

---

## 📸 API Preview

> Swagger UI available at:
> http://127.0.0.1:8000/docs

(Add your Swagger screenshot here after uploading to GitHub)

---

## 🚀 Features

* 🔐 JWT Authentication (Register / Login)
* 👤 User Management
* 🛍️ Product Management (CRUD)
* 🛒 Cart System (Add / View items)
* 💳 Stripe Checkout Integration
* 🔒 Protected routes using middleware
* ⚡ Async MongoDB operations

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Database:** MongoDB (Motor)
* **Authentication:** JWT (python-jose)
* **Password Hashing:** bcrypt (passlib)
* **Payments:** Stripe API
* **Validation:** Pydantic

---

## 📁 Project Structure

```
.
├── middleware/
│   └── auth_middleware.py
├── models/
│   ├── user.py
│   ├── product.py
│   ├── cart.py
│   └── order.py
├── routes/
│   ├── auth.py
│   ├── products.py
│   ├── cart.py
│   └── order.py
├── schemas/
│   ├── user_schema.py
│   ├── product_schema.py
│   ├── cart_schema.py
│   └── order_schema.py
├── utils/
│   ├── auth.py
│   ├── stripe.py
│   └── database.py
├── main.py
├── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ecom-api
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install fastapi uvicorn motor python-dotenv passlib bcrypt python-jose stripe
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```env
JWT_SECRET=your_secret_key
STRIPE_SECRET_KEY=your_stripe_secret
```

---

### 5. Run the server

```bash
uvicorn main:app --reload
```

---

## 📌 API Endpoints

## 🔐 Authentication

### ➤ Register

```
POST /auth/register
```

### ➤ Login

```
POST /auth/login
```

---

## 🛍️ Products

### ➤ Get All Products

```
GET /products/
```

### ➤ Create Product 🔒

```
POST /products/
```

### ➤ Get Single Product

```
GET /products/{id}
```

---

## 🛒 Cart

### ➤ Add to Cart 🔒

```
POST /cart/add
```

**Body:**

```json
{
  "product_id": "string",
  "quantity": 1
}
```

---

### ➤ Get Cart 🔒

```
GET /cart/
```

---

## 💳 Orders / Payments

### ➤ Checkout 🔒

```
POST /order/checkout
```

**Response:**

```json
{
  "checkout_url": "https://stripe.com/..."
}
```

---

### ➤ Payment Success

```
GET /order/success?session_id=...
```

---

## 🔐 Authorization

Protected routes require:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## 🧠 Workflow

1. User registers or logs in
2. Receives JWT token
3. Uses token to access protected routes
4. Adds products to cart
5. Proceeds to checkout via Stripe
6. Payment success is verified

---


---

## 🧪 API Docs

After running the server:

```
http://127.0.0.1:8000/docs
```

