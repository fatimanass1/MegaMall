from flask import Blueprint, render_template,jsonify, request, redirect, url_for, session
from database.database_connect import execute_query, get_db_connection, close_db_connection, select_query
from routes.auth_guard import login_required


cart_bp = Blueprint('cart', __name__)

def get_cart_items(user_id):
    cart_items = select_query('SELECT ci.cart_item_id, p.name, p.price, ci.quantity, pi.image_url FROM cart_items ci ' \
    'JOIN carts c ON ci.cart_id = c.cart_id JOIN products p ON ci.product_id = p.product_id ' \
    'LEFT JOIN product_images pi ON p.product_id = pi.product_id WHERE c.user_id = ?;', (user_id,))
    return cart_items


@cart_bp.route('/')
@login_required
def cart():
    user_id = session['user_id']
    items = get_cart_items(user_id)
    return render_template('cart.html', items=items, subtotal=sum(item['price'] * item['quantity'] for item in items), order=None)

@cart_bp.route('/render')
@login_required
def render_cart():
    query = get_cart_items(session.get('user_id'))
    cart_items = [dict(row) for row in query]
    return jsonify(cart_items)



@cart_bp.route('/update_item', methods=['POST'])
@login_required
def update_item():
    data = request.get_json()
    cart_item_id = data.get("cart_item_id")
    new_quantity = int(data.get("quantity"))

    conn = get_db_connection()
    cur = conn.cursor()

    # Get current item and product stock
    cur.execute("""
        SELECT ci.quantity, p.stock, p.product_id
        FROM cart_items ci
        JOIN products p ON ci.product_id = p.product_id
        WHERE ci.cart_item_id = ?
    """, (cart_item_id,))
    row = cur.fetchone()

    if not row:
        return jsonify({"error": "Item not found"}), 404

    current_qty, stock, product_id = row

    if new_quantity < 1:
        return jsonify({"error": "Quantity must be at least 1"}), 400

    if new_quantity > stock:
        return jsonify({"error": "Not enough stock available"}), 400

    # Update item quantity
    cur.execute("UPDATE cart_items SET quantity = ? WHERE cart_item_id = ?", (new_quantity, cart_item_id))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "quantity": new_quantity})

@cart_bp.route("/remove_item", methods=["POST"])
@login_required
def remove_item():
    data = request.get_json()
    cart_item_id = data.get("cart_item_id")

    conn = get_db_connection()
    cur = conn.cursor()

    # Check if item exists
    cur.execute("SELECT * FROM cart_items WHERE cart_item_id = ?", (cart_item_id,))
    if not cur.fetchone():
        conn.close()
        return jsonify({"error": "Item not found"}), 404

    # Delete from cart_items
    cur.execute("DELETE FROM cart_items WHERE cart_item_id = ?", (cart_item_id,))
    conn.commit()
    conn.close()

    return jsonify({"success": True})

@cart_bp.route('/add_item', methods=['POST'])
@login_required
def add_item():
    user_id = session['user_id']
    product_id = request.json["product_id"]
    quantity = int(request.json.get("quantity", 1))

    rows = select_query("SELECT cart_id FROM carts WHERE user_id = ?", (user_id,))
    if rows:
        cart_id = rows[0]['cart_id']
    else:
        cart_id = execute_query("INSERT INTO carts (user_id) VALUES (?)", (user_id,))

    product = select_query("SELECT price, stock FROM products WHERE product_id = ?", (product_id,))
    if not product:
        return jsonify({"error": "Product not found"}), 404

    price = product[0]['price']
    stock = product[0]['stock']
    # ... insert / update logic ...
    if quantity < 1:
        return jsonify({"error": "Quantity must be at least 1"}), 400

    if quantity > stock:
        return jsonify({"error": "Not enough stock available"}), 400
        
    existing_rows = select_query("""
        SELECT cart_item_id, quantity 
        FROM cart_items 
        WHERE cart_id = ? AND product_id = ?
        """, (cart_id, product_id))

    if existing_rows:
        existing = existing_rows[0]
        cart_item_id = existing['cart_item_id']
        current_qty = existing['quantity']
        new_qty = current_qty + quantity
        if new_qty > stock:
            return jsonify({"error": "Not enough stock to add more"}), 400
        execute_query("""
            UPDATE cart_items
            SET quantity = ?
            WHERE cart_item_id = ?
        """, (new_qty, cart_item_id))
    else:
        execute_query("""
            INSERT INTO cart_items (cart_id, product_id, quantity, price)
            VALUES (?, ?, ?, ?)
        """, (cart_id, product_id, quantity, price))

    return jsonify({"success": True, "message": "Item added"})