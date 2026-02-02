from database.database_connect import select_query
from flask import Blueprint, render_template


product_page_bp = Blueprint('product_page', __name__)

@product_page_bp.route('/<int:product_id>')
def product_page(product_id):
    product = select_query("""SELECT
            p.product_id,
            p.shop_id,
            p.name,
            p.description,
            p.price,
            p.stock,
            pi.image_url,
            s.category,
            s.name As shop_name
        FROM products p
        LEFT JOIN product_images pi
            ON p.product_id = pi.product_id
        LEFT JOIN shops s
            ON p.shop_id = s.shop_id
        WHERE p.product_id = ?;""", (product_id,))
    return render_template('product_page.html', product=product[0])