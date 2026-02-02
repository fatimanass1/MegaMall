from database.database_connect import select_query
from flask import Blueprint, render_template, session
from routes.auth_guard import login_required


dash_orders_bp = Blueprint('dash_orders', __name__)

@dash_orders_bp.route('/')
@login_required
def dash_orders():
    user_id =  session.get('user_id')
    try:
        orders =  select_query("""SELECT 
            o.id AS id,
            o.full_name AS customer,
            (SELECT COUNT(*)
                FROM order_items oi
                WHERE oi.order_id = o.id) AS products,
            DATE(o.created_at) AS date,
            o.total_amount AS total,
            o.status AS status
        FROM orders o
        WHERE o.shop_id = ?
        ORDER BY o.created_at DESC;
                """, (user_id,))
    except Exception as e:
        print("Error fetching products:", e)
        orders = []
    print(orders)
    return render_template('dashboard/dash-orders.html', orders=orders)