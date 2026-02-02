from flask import Blueprint, render_template
from database.database_connect import get_db_connection, close_db_connection, select_query

home_bp = Blueprint('home', __name__)


# when adding a rating data
# SELECT s.shop_id, s.name, s.category, s.description, s.badge, s.address, si.image_url, sr.rating FROM shops s
# INNER JOIN shop_images si ON s.shop_id = si.shop_id 
# INNER JOIN shop_reviews sr ON s.shop_id = sr.shop_id  LIMIT 10;

@home_bp.route('/')
def home():
    shops = select_query('SELECT s.shop_id, s.name, s.category, s.description, s.badge, s.address, si.image_url FROM shops s ' \
    'INNER JOIN shop_images si ON s.shop_id = si.shop_id LIMIT 4;')
    products = select_query("""
          SELECT 
               p.product_id,
               p.name,
               p.description,
               CAST(p.price AS INTEGER) AS price,
               pi.image_url
          FROM products p
          INNER JOIN product_images pi
               ON p.product_id = pi.product_id LIMIT 4;
          """)
    return render_template('home.html', shops=shops, products=products)
