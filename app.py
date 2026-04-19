from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import json, os, uuid
from datetime import datetime

app = Flask(__name__)
app.secret_key = "buildmart_secret_2024"

# ── In-memory data store (replace with DB in production) ─────────────────────
PRODUCTS = [
    # Bricks & Blocks
    {"id":"p001","name":"Red Clay Bricks","category":"Bricks & Blocks","price":8500,"unit":"per 1000 bricks","stock":500,"rating":4.5,"reviews":128,"img":"🧱","brand":"IndoBrick","description":"Standard red clay bricks, ISI marked. Size: 230×115×75mm. Load-bearing capacity: 3.5 N/mm².","tags":["popular","bestseller"]},
    {"id":"p002","name":"Fly Ash Bricks","category":"Bricks & Blocks","price":6200,"unit":"per 1000 bricks","stock":800,"rating":4.3,"reviews":95,"img":"🧱","brand":"EcoBuild","description":"Eco-friendly fly ash bricks. Lightweight, high compressive strength. 20% lighter than clay bricks.","tags":["eco","popular"]},
    {"id":"p003","name":"AAC Blocks (600×200×200mm)","category":"Bricks & Blocks","price":4200,"unit":"per cubic metre","stock":300,"rating":4.7,"reviews":210,"img":"🪨","brand":"Siporex","description":"Autoclaved Aerated Concrete blocks. Excellent thermal insulation, fire resistant. Ideal for high-rise buildings.","tags":["premium","bestseller"]},
    {"id":"p004","name":"Hollow Concrete Blocks","category":"Bricks & Blocks","price":3800,"unit":"per cubic metre","stock":250,"rating":4.2,"reviews":67,"img":"🪨","brand":"StructPro","description":"400×200×200mm hollow blocks. Great for partition walls and compound walls.","tags":[]},

    # Cement
    {"id":"p005","name":"UltraTech OPC 53 Grade Cement","category":"Cement","price":390,"unit":"per 50kg bag","stock":2000,"rating":4.8,"reviews":456,"img":"🏗️","brand":"UltraTech","description":"Ordinary Portland Cement 53 Grade. Best for RCC, precast, and prestressed concrete structures.","tags":["bestseller","popular"]},
    {"id":"p006","name":"ACC Gold Water Shield Cement","category":"Cement","price":410,"unit":"per 50kg bag","stock":1500,"rating":4.6,"reviews":312,"img":"🏗️","brand":"ACC","description":"Premium water-resistant cement. Ideal for basements, bathrooms, water tanks.","tags":["premium"]},
    {"id":"p007","name":"Ambuja Plus Roof Special Cement","category":"Cement","price":420,"unit":"per 50kg bag","stock":1200,"rating":4.7,"reviews":289,"img":"🏗️","brand":"Ambuja","description":"Specially formulated for roof slabs. Superior workability and durability.","tags":["premium","popular"]},
    {"id":"p008","name":"Shree PPC Cement","category":"Cement","price":360,"unit":"per 50kg bag","stock":1800,"rating":4.4,"reviews":178,"img":"🏗️","brand":"Shree Cement","description":"Portland Pozzolana Cement. Cost-effective with good durability for general construction.","tags":[]},

    # Steel & TMT Bars
    {"id":"p009","name":"TATA Tiscon TMT Fe 500D – 12mm","category":"Steel & TMT","price":68000,"unit":"per tonne","stock":100,"rating":4.9,"reviews":523,"img":"⚙️","brand":"TATA Steel","description":"Fe 500D grade TMT bar. Superior ductility, earthquake resistant. BIS certified.","tags":["bestseller","popular","premium"]},
    {"id":"p010","name":"JSW Neosteel TMT Fe 500 – 8mm","category":"Steel & TMT","price":64500,"unit":"per tonne","stock":150,"rating":4.7,"reviews":341,"img":"⚙️","brand":"JSW Steel","description":"High strength TMT bar. Corrosion resistant, weldable. Ideal for beams and columns.","tags":["popular"]},
    {"id":"p011","name":"Kamdhenu TMT Fe 415 – 16mm","category":"Steel & TMT","price":62000,"unit":"per tonne","stock":200,"rating":4.5,"reviews":195,"img":"⚙️","brand":"Kamdhenu","description":"Fe 415 grade TMT bar. Good bendability, suitable for residential construction.","tags":[]},

    # Sand & Aggregates
    {"id":"p012","name":"M-Sand (Manufactured Sand)","category":"Sand & Aggregates","price":1800,"unit":"per tonne","stock":500,"rating":4.4,"reviews":142,"img":"⏳","brand":"SandMaster","description":"Processed manufactured sand. Cubical particles, free from silt. Better for concrete than river sand.","tags":["popular","eco"]},
    {"id":"p013","name":"River Sand (Fine Aggregate)","category":"Sand & Aggregates","price":2200,"unit":"per tonne","stock":300,"rating":4.3,"reviews":98,"img":"⏳","brand":"NaturaBuild","description":"Natural river sand, washed and graded. Ideal for plastering and masonry work.","tags":[]},
    {"id":"p014","name":"20mm Crushed Stone Aggregate","category":"Sand & Aggregates","price":1400,"unit":"per tonne","stock":600,"rating":4.5,"reviews":167,"img":"🪨","brand":"RockSolid","description":"Crushed granite aggregate. Angular shape, clean surface for high-strength concrete.","tags":["popular"]},
    {"id":"p015","name":"40mm Coarse Aggregate","category":"Sand & Aggregates","price":1200,"unit":"per tonne","stock":400,"rating":4.2,"reviews":89,"img":"🪨","brand":"RockSolid","description":"40mm graded coarse aggregate for mass concrete works and foundation fills.","tags":[]},

    # Roofing
    {"id":"p016","name":"Mangalore Roof Tiles (Box of 100)","category":"Roofing","price":5500,"unit":"per box","stock":200,"rating":4.6,"reviews":134,"img":"🏠","brand":"Kerala Tiles","description":"Traditional Mangalore pattern clay tiles. Weather resistant, 30+ year lifespan.","tags":["popular"]},
    {"id":"p017","name":"Galvanized Iron Corrugated Sheet (8ft)","category":"Roofing","price":1850,"unit":"per sheet","stock":500,"rating":4.4,"reviews":211,"img":"🏠","brand":"JSW Steel","description":"0.35mm GI corrugated sheet. Zinc coated, rust proof. Ideal for sheds and temporary structures.","tags":[]},
    {"id":"p018","name":"UPVC Roofing Sheet (10ft)","category":"Roofing","price":2400,"unit":"per sheet","stock":350,"rating":4.7,"reviews":189,"img":"🏠","brand":"Tuftop","description":"UV stabilized UPVC corrugated sheet. Lightweight, high tensile strength, fire retardant.","tags":["premium","popular"]},

    # Paints & Finishes
    {"id":"p019","name":"Asian Paints Apex Exterior Emulsion (20L)","category":"Paints & Finishes","price":4800,"unit":"per 20L bucket","stock":300,"rating":4.8,"reviews":378,"img":"🎨","brand":"Asian Paints","description":"Weatherproof exterior wall paint. UV resistant, anti-algae. Coverage: 80-100 sq.ft/litre.","tags":["bestseller","popular"]},
    {"id":"p020","name":"Berger Weathercoat Anti Dust (10L)","category":"Paints & Finishes","price":3200,"unit":"per 10L bucket","stock":250,"rating":4.6,"reviews":245,"img":"🎨","brand":"Berger","description":"Exterior paint with anti-dust technology. Smooth finish, crack bridging properties.","tags":["popular"]},
    {"id":"p021","name":"Fevicol SH White Adhesive (5kg)","category":"Paints & Finishes","price":850,"unit":"per 5kg pack","stock":600,"rating":4.9,"reviews":512,"img":"🪣","brand":"Fevicol","description":"Professional grade white adhesive for woodwork and laminate bonding. Water resistant.","tags":["bestseller"]},

    # Plumbing
    {"id":"p022","name":"Astral CPVC Pipe 1 inch (3m)","category":"Plumbing","price":380,"unit":"per pipe","stock":800,"rating":4.7,"reviews":298,"img":"🔧","brand":"Astral","description":"CPVC pipe for hot and cold water. Pressure rating: 25 kg/cm². Lead-free, safe for drinking water.","tags":["popular","bestseller"]},
    {"id":"p023","name":"Supreme UPVC Column Pipe 4 inch","category":"Plumbing","price":620,"unit":"per 3m pipe","stock":400,"rating":4.5,"reviews":156,"img":"🔧","brand":"Supreme","description":"UPVC column pipe for borewell and submersible pump installations.","tags":[]},
    {"id":"p024","name":"Parryware Jive EWC Toilet Suite","category":"Plumbing","price":8500,"unit":"per set","stock":150,"rating":4.6,"reviews":203,"img":"🚿","brand":"Parryware","description":"European WC with concealed cistern. Water efficient 3/6 litre dual flush. Easy-clean surface.","tags":["premium","popular"]},

    # Electrical
    {"id":"p025","name":"Havells 2.5 sqmm FRLS Wire (90m)","category":"Electrical","price":3200,"unit":"per roll","stock":500,"rating":4.8,"reviews":412,"img":"⚡","brand":"Havells","description":"Fire resistant low smoke PVC wire. ISI marked. For general house wiring applications.","tags":["bestseller","popular"]},
    {"id":"p026","name":"Legrand 6A Modular Switch (10-pack)","category":"Electrical","price":1800,"unit":"per pack","stock":600,"rating":4.7,"reviews":334,"img":"⚡","brand":"Legrand","description":"Premium modular switches with piano key design. High grade polycarbonate body.","tags":["popular"]},

    # Flooring
    {"id":"p027","name":"Kajaria Eternity Vitrified Tiles 600×600mm","category":"Flooring","price":85,"unit":"per sq.ft","stock":5000,"rating":4.8,"reviews":567,"img":"🟫","brand":"Kajaria","description":"Double-charged vitrified tiles. High abrasion resistance, low water absorption. Anti-skid finish.","tags":["bestseller","popular","premium"]},
    {"id":"p028","name":"Johnson Endura Floor Tiles 300×300mm","category":"Flooring","price":55,"unit":"per sq.ft","stock":3000,"rating":4.5,"reviews":289,"img":"🟫","brand":"Johnson","description":"Ceramic floor tiles, anti-skid. Suitable for kitchen, bathroom, outdoor areas.","tags":["popular"]},
    {"id":"p029","name":"Epoxy Tile Grout (2kg)","category":"Flooring","price":650,"unit":"per 2kg pack","stock":800,"rating":4.6,"reviews":178,"img":"🟫","brand":"Laticrete","description":"Stain proof, chemical resistant epoxy grout. Available in 20+ shades.","tags":[]},

    # Tools & Safety
    {"id":"p030","name":"Stanley FatMax Toolbox Set (65-piece)","category":"Tools & Safety","price":4500,"unit":"per set","stock":200,"rating":4.7,"reviews":289,"img":"🔨","brand":"Stanley","description":"Complete toolbox with hammers, screwdrivers, pliers, tape measure, and more.","tags":["popular"]},
    {"id":"p031","name":"3M Safety Helmet (Pack of 5)","category":"Tools & Safety","price":1200,"unit":"per 5 pack","stock":400,"rating":4.8,"reviews":312,"img":"⛑️","brand":"3M","description":"ISI certified safety helmets. ABS shell, sweat-resistant liner. Meets IS:2925 standards.","tags":["popular","bestseller"]},
    {"id":"p032","name":"Concrete Mixer Machine (350L Electric)","category":"Tools & Safety","price":28000,"unit":"per unit","stock":50,"rating":4.6,"reviews":134,"img":"⚙️","brand":"Jaypee","description":"350 litre electric concrete mixer. 1HP motor, mild steel drum. Suitable for site use.","tags":["premium"]},
]

CATEGORIES = sorted(set(p["category"] for p in PRODUCTS))

ORDERS = []
USERS = {
    "demo@buildmart.in": {"name":"Rajesh Kumar","password":"demo123","phone":"9876543210","address":"123, MG Road, Bengaluru 560001"}
}

# ── Helpers ───────────────────────────────────────────────────────────────────
def get_cart():
    return session.get("cart", {})

def cart_count():
    return sum(v["qty"] for v in get_cart().values())

def cart_total():
    cart = get_cart()
    total = 0
    for pid, item in cart.items():
        p = next((x for x in PRODUCTS if x["id"]==pid), None)
        if p:
            total += p["price"] * item["qty"]
    return total

# ── Routes ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    featured = [p for p in PRODUCTS if "bestseller" in p.get("tags",[])][:6]
    popular  = [p for p in PRODUCTS if "popular" in p.get("tags",[])][:8]
    return render_template("index.html", featured=featured, popular=popular,
                           categories=CATEGORIES, cart_count=cart_count())

@app.route("/products")
def products():
    cat   = request.args.get("category","")
    q     = request.args.get("q","").lower()
    sort  = request.args.get("sort","")
    minp  = request.args.get("minp", type=int)
    maxp  = request.args.get("maxp", type=int)

    filtered = PRODUCTS[:]
    if cat:
        filtered = [p for p in filtered if p["category"]==cat]
    if q:
        filtered = [p for p in filtered if q in p["name"].lower() or q in p["description"].lower() or q in p["brand"].lower()]
    if minp:
        filtered = [p for p in filtered if p["price"]>=minp]
    if maxp:
        filtered = [p for p in filtered if p["price"]<=maxp]
    if sort=="price_asc":
        filtered.sort(key=lambda x: x["price"])
    elif sort=="price_desc":
        filtered.sort(key=lambda x: x["price"], reverse=True)
    elif sort=="rating":
        filtered.sort(key=lambda x: x["rating"], reverse=True)

    return render_template("products.html", products=filtered, categories=CATEGORIES,
                           selected_cat=cat, query=q, sort=sort, cart_count=cart_count())

@app.route("/product/<pid>")
def product_detail(pid):
    p = next((x for x in PRODUCTS if x["id"]==pid), None)
    if not p:
        return redirect(url_for("products"))
    related = [x for x in PRODUCTS if x["category"]==p["category"] and x["id"]!=pid][:4]
    return render_template("product_detail.html", product=p, related=related,
                           categories=CATEGORIES, cart_count=cart_count())

@app.route("/cart")
def cart():
    cart_data = get_cart()
    items = []
    for pid, info in cart_data.items():
        p = next((x for x in PRODUCTS if x["id"]==pid), None)
        if p:
            items.append({**p, "qty": info["qty"], "subtotal": p["price"]*info["qty"]})
    return render_template("cart.html", items=items, total=cart_total(),
                           categories=CATEGORIES, cart_count=cart_count())

@app.route("/checkout")
def checkout():
    if cart_count()==0:
        return redirect(url_for("cart"))
    cart_data = get_cart()
    items = []
    for pid, info in cart_data.items():
        p = next((x for x in PRODUCTS if x["id"]==pid), None)
        if p:
            items.append({**p, "qty": info["qty"], "subtotal": p["price"]*info["qty"]})
    user = USERS.get(session.get("user_email",""))
    return render_template("checkout.html", items=items, total=cart_total(),
                           user=user, categories=CATEGORIES, cart_count=cart_count())

@app.route("/order/place", methods=["POST"])
def place_order():
    data = request.json
    cart_data = get_cart()
    if not cart_data:
        return jsonify({"success":False,"message":"Cart is empty"})
    order = {
        "id": "BM"+str(uuid.uuid4())[:8].upper(),
        "items": [],
        "total": cart_total(),
        "name": data.get("name"),
        "phone": data.get("phone"),
        "address": data.get("address"),
        "payment": data.get("payment","COD"),
        "status": "Confirmed",
        "date": datetime.now().strftime("%d %b %Y, %I:%M %p")
    }
    for pid, info in cart_data.items():
        p = next((x for x in PRODUCTS if x["id"]==pid), None)
        if p:
            order["items"].append({**p, "qty":info["qty"]})
    ORDERS.append(order)
    session["cart"] = {}
    session["last_order"] = order["id"]
    return jsonify({"success":True, "order_id": order["id"]})

@app.route("/order/success")
def order_success():
    oid = session.get("last_order","")
    order = next((o for o in ORDERS if o["id"]==oid), None)
    return render_template("order_success.html", order=order, categories=CATEGORIES, cart_count=0)

@app.route("/orders")
def my_orders():
    return render_template("orders.html", orders=list(reversed(ORDERS)),
                           categories=CATEGORIES, cart_count=cart_count())

# ── Cart API ──────────────────────────────────────────────────────────────────
@app.route("/api/cart/add", methods=["POST"])
def api_cart_add():
    data = request.json
    pid  = data.get("product_id")
    qty  = int(data.get("qty", 1))
    p    = next((x for x in PRODUCTS if x["id"]==pid), None)
    if not p:
        return jsonify({"success":False,"message":"Product not found"})
    cart = get_cart()
    if pid in cart:
        cart[pid]["qty"] += qty
    else:
        cart[pid] = {"qty": qty}
    session["cart"] = cart
    return jsonify({"success":True, "cart_count": cart_count(), "message": f"{p['name']} added to cart!"})

@app.route("/api/cart/update", methods=["POST"])
def api_cart_update():
    data = request.json
    pid  = data.get("product_id")
    qty  = int(data.get("qty", 1))
    cart = get_cart()
    if qty <= 0:
        cart.pop(pid, None)
    else:
        cart[pid] = {"qty": qty}
    session["cart"] = cart
    p = next((x for x in PRODUCTS if x["id"]==pid), None)
    subtotal = (p["price"]*qty) if p and qty>0 else 0
    return jsonify({"success":True, "cart_count": cart_count(), "cart_total": cart_total(), "subtotal": subtotal})

@app.route("/api/cart/remove", methods=["POST"])
def api_cart_remove():
    pid  = request.json.get("product_id")
    cart = get_cart()
    cart.pop(pid, None)
    session["cart"] = cart
    return jsonify({"success":True, "cart_count": cart_count(), "cart_total": cart_total()})

@app.route("/api/search")
def api_search():
    q = request.args.get("q","").lower()
    if not q or len(q)<2:
        return jsonify([])
    results = [{"id":p["id"],"name":p["name"],"category":p["category"],"price":p["price"],"img":p["img"]}
               for p in PRODUCTS if q in p["name"].lower() or q in p["brand"].lower()][:8]
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
