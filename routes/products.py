from database.database_connect import select_query
from flask import Blueprint, render_template, request, jsonify

products_bp = Blueprint('products', __name__)

@products_bp.route('/')
def products():
    initial_search = request.args.get("search", "")
    products = []
    try:
        products = select_query("""
            SELECT 
               p.product_id,
               p.name,
               p.description,
               p.price,
               pi.image_url
          FROM products p
          INNER JOIN product_images pi
               ON p.product_id = pi.product_id;
          """
        )
    except Exception as e:
          print(f"Database error in products route: {e}")
    try:
        categories = select_query('SELECT DISTINCT category FROM shops')
    except Exception as e:
        print(f"Database error in products route: {e}")
        categories = []
    categories = [row['category'] for row in categories]
    return render_template('products.html', products=products, product_filter=categories, initial_search=initial_search )


@products_bp.route("/search", methods=["GET"])
def product_search():
    search = request.args.get("search", "").lower()
    filters = request.args.getlist("filters[]")  
    print("Search term:", search)
    print("Filters:", filters)
    params = []
    query = """
    SELECT 
        p.product_id,
        p.name,
        p.description,
        p.price,
        pi.image_url,
        s.category
    FROM products p
    LEFT JOIN product_images pi 
        ON p.product_id = pi.product_id
    JOIN shops s 
        ON p.shop_id = s.shop_id
    WHERE 1=1
    """

    if search:
        query += " AND (LOWER(p.name) LIKE ? OR LOWER(s.category) LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    if filters:
        placeholders = ",".join("?" for _ in filters)
        query += f" AND LOWER(s.category) IN ({placeholders})"
        params.extend([f.lower() for f in filters])

    query += " ORDER BY p.name ASC"
    products = select_query(query, params)
    products = [dict(row) for row in products]
    return jsonify(products)
