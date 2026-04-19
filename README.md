# 🏗️ BuildMart – Construction Materials E-Commerce Platform

India's Amazon/Flipkart-style online marketplace for bricks, cement, TMT bars, tiles, and all construction materials.

---

## 🚀 Quick Start

### 1. Install Python (3.9 or higher)
Download from https://python.org

### 2. Install dependencies
```bash
cd buildmart
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

---

## 📦 Features

### 🛍️ Shopping
- **32+ Products** across 10 categories (Bricks, Cement, TMT Steel, Sand, Roofing, Paints, Plumbing, Electrical, Flooring, Tools)
- **Live Search** with autocomplete dropdown
- **Category Filtering** with sidebar filters
- **Sort** by price, rating, relevance
- **Price Range Filter**

### 🛒 Cart & Checkout
- Add/remove/update cart items (live, no page reload)
- Cart count badge updates in real-time
- Checkout with delivery address form
- **4 Payment Methods**: Cash on Delivery, UPI, Net Banking, Card
- GST invoice details collection
- Free delivery on orders above ₹10,000

### 📦 Orders
- Order placement with confirmation page
- Order tracking steps (Confirmed → Packing → Dispatched → Delivered)
- Full order history page

### 🎨 Design
- Industrial/utilitarian aesthetic with orange accent
- Fully responsive (mobile + desktop)
- Toast notifications for cart actions
- Sticky navbar with live search

---

## 📁 Project Structure

```
buildmart/
├── app.py                  # Flask backend (routes, API, data)
├── requirements.txt        # Python dependencies
├── templates/
│   ├── base.html           # Navbar, footer, shared JS/CSS
│   ├── index.html          # Homepage with hero, featured products
│   ├── products.html       # Product listing + filters
│   ├── product_detail.html # Single product page
│   ├── cart.html           # Shopping cart
│   ├── checkout.html       # Checkout form + order placement
│   ├── order_success.html  # Order confirmation page
│   └── orders.html         # Order history
└── static/                 # For images/custom assets (optional)
```

---

## 🗃️ Adding Real Database (Production Upgrade)

Replace in-memory lists in `app.py` with SQLAlchemy + SQLite/PostgreSQL:

```bash
pip install flask-sqlalchemy
```

```python
from flask_sqlalchemy import SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///buildmart.db'
db = SQLAlchemy(app)
```

---

## 🏗️ Product Categories

| Category | Products |
|---|---|
| Bricks & Blocks | Red Clay, Fly Ash, AAC, Hollow Concrete |
| Cement | UltraTech, ACC, Ambuja, Shree |
| Steel & TMT | TATA, JSW, Kamdhenu |
| Sand & Aggregates | M-Sand, River Sand, Crushed Stone |
| Roofing | Mangalore Tiles, GI Sheets, UPVC |
| Paints & Finishes | Asian Paints, Berger, Fevicol |
| Plumbing | Astral, Supreme, Parryware |
| Electrical | Havells, Legrand |
| Flooring | Kajaria, Johnson, Epoxy Grout |
| Tools & Safety | Stanley, 3M, Jaypee |

---

## 🔧 Customization

- Add products: Edit `PRODUCTS` list in `app.py`
- Add categories: Just add a new `category` value in products
- Integrate payment gateway: Replace COD logic with Razorpay/PayU API
- Add user authentication: Flask-Login + database
- Add admin panel: Flask-Admin package

---

Built with ❤️ using **Python Flask** + **HTML/CSS/JS** – no other languages needed!
