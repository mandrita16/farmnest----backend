# 🌿 Farmnest Backend

> FastAPI + MongoDB backend for **Farmnest** — a farm-fresh produce delivery platform with live order tracking, Razorpay payments, Google OAuth, soil monitoring, and real-time delivery estimates.

---

## 📁 Project Structure

```
farmnest-backend/
│
├── main.py                        # FastAPI app entry point, CORS, route registration
├── requirements.txt               # All Python dependencies
├── seed.py                        # One-time script to seed 17 products into MongoDB
├── .env.example                   # Environment variable template (copy to .env)
│
├── core/                          # App-wide shared utilities
│   ├── config.py                  # Settings loaded from .env via pydantic-settings
│   ├── database.py                # Async MongoDB connection (Motor) + collection helpers
│   └── security.py                # Google OAuth exchange, JWT create/verify, auth guard
│
├── models/                        # Pydantic data models (MongoDB document shapes)
│   ├── user.py                    # User — google_id, email, name, picture
│   ├── product.py                 # Product — title, price, weight, category, rating
│   ├── order.py                   # Order — orderId, cartItems, formData, total, status
│   └── cart.py                    # Cart — user_id, items[]
│
├── data/                          # Static data & helpers (no DB needed)
│   ├── stores.py                  # 45 Farmnest store locations + haversine_km,
│   │                              #   find_nearest_store, get_delivery_label
│   └── soil_database.py           # ICAR soil data — 10 states, 30+ districts
│                                  #   (West Bengal, Maharashtra, UP, Karnataka...)
│
└── routes/                        # All API route handlers
    ├── __init__.py
    ├── auth.py                    # Google OAuth flow → JWT token
    ├── products.py                # Product catalog with filters & search
    ├── cart.py                    # Cart CRUD (add, update qty, remove, clear)
    ├── orders.py                  # Place order, history, status updates, delete
    ├── payments.py                # Full Razorpay integration (create, verify,
    │                              #   capture, refund, webhook)
    ├── delivery.py                # Nearest store, OSRM ETA, all stores list
    └── soil.py                    # Soil data + real-time weather via Open-Meteo
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI 0.115 |
| Database | MongoDB via Motor 3.6 (async) |
| Auth | Google OAuth 2.0 + JWT |
| Payments | Razorpay SDK |
| Weather | Open-Meteo API (free, no key needed) |
| Geocoding | Nominatim / OpenStreetMap (free) |
| Routing | OSRM (free, open-source) |
| Validation | Pydantic v2 |
| Config | pydantic-settings + python-dotenv |

---

## 🚀 Setup & Installation

### 1. Create virtual environment
```bash
cd farmnest-backend
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Fill in your values — see Environment Variables section below
```

### 4. Start MongoDB locally
```bash
# Install: https://www.mongodb.com/docs/manual/installation/
mongod --dbpath ~/data/db
```

### 5. Seed the database
```bash
python seed.py
# Seeds all 17 products into MongoDB
```

### 6. Run the server
```bash
uvicorn main:app --reload --port 8000
```

### 7. View interactive API docs
Open **http://localhost:8000/docs**

---

## 🔐 Environment Variables

```env
# MongoDB
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=farmnest

# Google OAuth
# Get from: https://console.cloud.google.com → APIs & Services → Credentials
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret

# JWT
JWT_SECRET_KEY=your-super-secret-key-minimum-32-chars
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=10080

# Razorpay
# Get from: https://razorpay.com/dashboard → Settings → API Keys
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_razorpay_secret
RAZORPAY_WEBHOOK_SECRET=your_webhook_secret

# App URLs
FRONTEND_URL=http://localhost:5173
BACKEND_URL=http://localhost:8000
```

---

## 🔑 Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a project → **APIs & Services** → **Credentials**
3. Click **Create Credentials** → **OAuth 2.0 Client ID** → Web application
4. Add to **Authorized JavaScript origins:**
   ```
   http://localhost:5173
   https://farmnest.netlify.app
   ```
5. Add to **Authorized redirect URIs:**
   ```
   http://localhost:5173/auth/callback
   https://farmnest.netlify.app/auth/callback
   ```
6. Copy **Client ID** and **Client Secret** into `.env`

---

## 💳 Razorpay Setup

1. Sign up at [razorpay.com](https://razorpay.com)
2. Dashboard → **Settings** → **API Keys** → Generate Test Keys
3. Copy `Key ID` and `Key Secret` into `.env`
4. For webhooks: Dashboard → **Settings** → **Webhooks** → Add URL:
   ```
   https://your-domain.com/payments/webhook
   ```
5. Select events: `payment.captured`, `payment.failed`, `refund.created`

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

## 📡 API Reference

### Health
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Server status |
| GET | `/health` | Health check |

### Auth
| Method | Endpoint | Auth |
|--------|----------|------|
| GET | `/auth/google/url?redirect_uri=` | Get Google OAuth URL | ❌ |
| POST | `/auth/google/callback` | Exchange code for JWT | ❌ |
| GET | `/auth/me` | Current user profile | ✅ |

### Products
| Method | Endpoint | Auth |
|--------|----------|------|
| GET | `/products` | List products (filterable) | ❌ |
| GET | `/products/{id}` | Single product | ❌ |

Query params: `?category=Fruits,Vegetables&min_price=50&max_price=200&min_rating=4&search=guava&sort=priceAsc`

### Cart
| Method | Endpoint | Auth |
|--------|----------|------|
| GET | `/cart` | Get user's cart | ✅ |
| POST | `/cart/add` | Add item | ✅ |
| PUT | `/cart/quantity` | Update quantity | ✅ |
| DELETE | `/cart/item/{title}` | Remove item | ✅ |
| DELETE | `/cart` | Clear cart | ✅ |

### Orders
| Method | Endpoint | Auth |
|--------|----------|------|
| POST | `/orders` | Place order (auto-clears cart) | ✅ |
| GET | `/orders` | Order history, newest first | ✅ |
| GET | `/orders/{orderId}` | Single order | ✅ |
| PATCH | `/orders/{orderId}/status` | Update status | ✅ |
| DELETE | `/orders/{orderId}` | Delete order | ✅ |

Status flow: `confirmed → packed → on_way → delivered`

### Payments (Razorpay)
| Method | Endpoint | Auth |
|--------|----------|------|
| POST | `/payments/create-order` | Create Razorpay order | ✅ |
| POST | `/payments/verify-payment` | Verify HMAC signature | ✅ |
| GET | `/payments/status/{id}` | Live payment status | ✅ |
| POST | `/payments/capture` | Capture payment | ✅ |
| POST | `/payments/refund` | Full or partial refund | ✅ |
| POST | `/payments/webhook` | Razorpay webhook handler | ❌ |

### Delivery
| Method | Endpoint | Auth |
|--------|----------|------|
| GET | `/delivery/nearest-store?lat=&lng=` | Find nearest store | ❌ |
| GET | `/delivery/estimate?city=&state=` | Full ETA with road distance | ❌ |
| GET | `/delivery/stores` | All 45 store locations | ❌ |

### Soil Monitoring
| Method | Endpoint | Auth |
|--------|----------|------|
| GET | `/soil/data?city=&state=` | Soil + weather for location | ❌ |
| GET | `/soil/states` | Supported states list | ❌ |

---

## 🔌 Frontend Integration (Quick Reference)

**Auth — wire Google button in login.jsx:**
```js
const { url } = await fetch('http://localhost:8000/auth/google/url?redirect_uri=http://localhost:5173/auth/callback').then(r => r.json())
window.location.href = url
```

**Products — replace hardcoded allProducts in home.jsx:**
```js
const products = await fetch('http://localhost:8000/products').then(r => r.json())
```

**Orders — replace localStorage in Orders.jsx:**
```js
const orders = await fetch('http://localhost:8000/orders', {
  headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
}).then(r => r.json())
```

**Razorpay — update payment.jsx:**
```js
const { razorpayOrderId, key_id } = await fetch('http://localhost:8000/payments/create-order', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
  body: JSON.stringify({ amount: total * 100 })   // in paise
}).then(r => r.json())
```

**Delivery — replace OSRM calls in checkout.jsx:**
```js
const est = await fetch(`http://localhost:8000/delivery/estimate?city=${city}&state=${state}`).then(r => r.json())
// est.label.time, est.distKm, est.storeName
```

**Soil — replace soilDatabase.js calls in soilmonitoringsystem.jsx:**
```js
const data = await fetch(`http://localhost:8000/soil/data?city=${address.city}&state=${address.state}`).then(r => r.json())
// data.computed.moisture, data.computed.ph, data.recommendedCrops
```

---

## 🗄️ MongoDB Collections

| Collection | Purpose |
|---|---|
| `users` | Google OAuth user profiles |
| `products` | 17 farm products (run seed.py once) |
| `carts` | One cart per user |
| `orders` | All placed orders |

---

## 🛡️ Security Checklist

- [ ] `.env` added to `.gitignore`
- [ ] `RAZORPAY_KEY_SECRET` never sent to frontend
- [ ] Payment verification uses HMAC-SHA256 (never skip)
- [ ] All cart/order/payment routes protected by JWT
- [ ] Webhook verifies `X-Razorpay-Signature` header
- [ ] Use `rzp_live_` keys only in production

---

## 🏃 Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env      # add your keys
python seed.py             # seed products
uvicorn main:app --reload  # → http://localhost:8000/docs
```
