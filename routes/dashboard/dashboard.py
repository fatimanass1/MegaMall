from database.database_connect import select_query
from flask import Blueprint, render_template, session, redirect, url_for
from routes.auth_guard import login_required


dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def dashboard():
    user_id =  session.get('user_id')
    try:
        shop_id = select_query("""SELECT shop_id
            FROM shops
            WHERE owner_id = ?
            LIMIT 1;""", (user_id,) )
    except Exception as e:
        print("Error fetching shop ID:", e)
        shop_id = None
    if shop_id:
        try:
            order_no = select_query("""SELECT COUNT(*) AS total_orders
            FROM orders where shop_id = ?;""", (shop_id,))[0]['total_orders']
        except Exception as e:
            print("Error fetching order count:", e)
            order_no = 0
        try:
            users_no = select_query("""SELECT COUNT(*) AS total_users
            FROM users;""")[0]['total_users']
        except Exception as e:
            print("Error fetching user count:", e)
            users_no = 0
        try:
            low_stock_products = select_query("""SELECT 
                p.product_id,
                p.name,
                p.stock,
                p.price,
                s.name AS shop_name
            FROM products p
            JOIN shops s ON p.shop_id = s.shop_id
            WHERE p.stock < 10
            ORDER BY p.stock ASC LIMIT 4;""")
        except Exception as e:
            print("Error fetching low stock products:", e)
            low_stock_products = []
        try:
            recent_orders = select_query("""SELECT 
                o.id AS order_id,
                o.created_at,
                o.status,
                o.total_amount,
                o.full_name,
                o.phone,
                o.address,
                u.username,
                oi.order_item_id,
                oi.quantity,
                oi.price AS item_price,
                p.product_id,
                p.name AS product_name,
                p.shop_id,
                s.name AS shop_name
            FROM orders o
            JOIN users u ON o.user_id = u.user_id
            JOIN order_items oi ON oi.order_id = o.id
            JOIN products p ON oi.product_id = p.product_id
            JOIN shops s ON p.shop_id = s.shop_id
            ORDER BY o.created_at DESC LIMIT 5;""")
        except Exception as e:
            print("Error fetching recent orders:", e)
            recent_orders = []
        try:
            recent_orders = select_query("""SELECT 
                o.id AS order_id,
                o.created_at,
                o.status,
                o.total_amount,
                o.full_name,
                o.phone,
                o.address,
                u.username,
                oi.order_item_id,
                oi.quantity,
                oi.price AS item_price,
                p.product_id,
                p.name AS product_name,
                p.shop_id,
                s.name AS shop_name
            FROM orders o
            JOIN users u ON o.user_id = u.user_id
            JOIN order_items oi ON oi.order_id = o.id
            JOIN products p ON oi.product_id = p.product_id
            JOIN shops s ON p.shop_id = s.shop_id
            ORDER BY o.created_at DESC LIMIT 5;""")
        except Exception as e:
            print("Error fetching recent orders:", e)
            recent_orders = []
    else:
        return render_template("auth.html")
     
    return render_template('dashboard/dashboard.html', 
        order_no=order_no,
        users_no=users_no,
        low_stock_products=low_stock_products,
        recent_orders=recent_orders)
