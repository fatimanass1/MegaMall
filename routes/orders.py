from flask import Blueprint, render_template, request, redirect, url_for, session
from database.database_connect import get_db_connection, execute_query, select_query
from routes.auth_guard import login_required


orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/')
def orders():
    return render_template('orders.html')

@orders_bp.route('/confirm', methods=['POST'])
@login_required
def confirm_order():
    data = {key: value for key, value in request.form.items()}
    user_id = session.get("user_id")
    # Pass params as tuple
    cart = select_query("SELECT cart_id FROM carts WHERE user_id = ?", (user_id,))
    if not cart:
        return "No active cart found.", 400

    cart_id = cart[0]["cart_id"]
    items = select_query("SELECT product_id, quantity, price FROM cart_items WHERE cart_id = ?", (cart_id,))
    if not items:
        return "Cart is empty.", 400

    subtotal = sum(item["price"] * item["quantity"] for item in items)

    payment_method = data.get("payment_method", "").lower()
    if payment_method in ["cash_on_delivery", "cash on delivery", "cod"]:
        delivery_cost = 5.0
    else:
        delivery_cost = 0.0

    # Final total = subtotal + delivery
    total_amount = subtotal + delivery_cost
    shop_id = select_query("""SELECT shop_id
        FROM products
        WHERE product_id = ?;""", (items[0]["product_id"],))
    if not shop_id:
        return "Shop not found for the product.", 400
    shop_id = shop_id[0]["shop_id"]
    #  Create one order
    order_id = execute_query("""
        INSERT INTO orders (user_id, total_amount, status, full_name, phone, address, payment_method, shop_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        total_amount,
        "Pending",
        data["full_name"],
        data["phone"],
        data["address"],
        data["payment_method"],
        shop_id,
    ))

    #  Add all order items
    for item in items:
        execute_query("""
            INSERT INTO order_items (order_id, product_id, quantity, price)
            VALUES (?, ?, ?, ?)
        """, (order_id, item["product_id"], item["quantity"], item["price"]))

    #  Clean up cart
    execute_query("DELETE FROM cart_items WHERE cart_id = ?", (cart_id,))
    execute_query("DELETE FROM carts WHERE cart_id = ?", (cart_id,))

    username = select_query("SELECT username FROM users WHERE user_id = ?", (user_id,))
    total_amount = f"{total_amount:,.2f}"

    print(f" Order {order_id} created for user {user_id}, total = {total_amount}")
    return render_template(
    "cart.html",
        items=[],
        subtotal=0,
    order={
        'username' : username[0]["username"] if username else "Guest",
        'order_id' : order_id,
        'total_amount' : total_amount,
    },
)
