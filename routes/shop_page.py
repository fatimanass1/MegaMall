from database.database_connect import select_query
from flask import Blueprint, render_template

shop_page_bp = Blueprint('shop_page', __name__)

@shop_page_bp.route('/<int:shop_id>')
def shop_page(shop_id):
    shop = select_query("""SELECT 
            s.shop_id,
            s.name,
            s.address,
            s.badge,
            s.description,
            si.banr_url
        FROM shops s
        LEFT JOIN shop_images si ON s.shop_id = si.shop_id
        WHERE s.shop_id = ?;""", (shop_id,))
    products = select_query("""SELECT 
            p.product_id,
            p.name,
            p.description,
            p.price,
            p.stock,
            pi.image_url
        FROM products p
        LEFT JOIN product_images pi ON p.product_id = pi.product_id
        WHERE p.shop_id = ?;""", (shop_id,) )
    print(products)
    print(shop)
    return render_template('shop_page.html', shop=shop[0], products=products)
