from database.database_connect import select_query
from flask import Blueprint, render_template, session
from routes.auth_guard import login_required


dash_products_bp = Blueprint('dash_products', __name__)

@dash_products_bp.route('/')
@login_required
def dash_products():
    user_id =  session.get('user_id')
    try:
        products =  select_query("""SELECT 
            p.product_id,
            p.name,
            p.description,
            p.price,
            p.stock,
            pi.image_url,
            s.category AS shop_category,
            s.name AS shop_name
        FROM products p
        LEFT JOIN product_images pi 
            ON p.product_id = pi.product_id
        JOIN shops s 
            ON p.shop_id = s.shop_id
        WHERE s.owner_id = ? 
        ORDER BY p.stock ASC
        LIMIT 10;""", (user_id,))
    except Exception as e:
        print("Error fetching products:", e)
        products = []
    print(products)
    return render_template('dashboard/dash-products.html', products=products)