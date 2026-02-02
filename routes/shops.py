from database.database_connect import select_query
from flask import Blueprint, render_template, request, jsonify


shops_bp = Blueprint('shops', __name__)

@shops_bp.route('/')
def shops():
    shops = select_query('SELECT s.shop_id, s.name, s.category, s.description, s.badge, s.address, si.image_url FROM shops s ' \
    'INNER JOIN shop_images si ON s.shop_id = si.shop_id ')
    categories = select_query('SELECT DISTINCT category FROM shops')
    categories = [row['category'] for row in categories]
    print("Available shop categories:", categories)
    return render_template('shops.html', shops=shops, shop_filters=categories)

@shops_bp.route("/search", methods=["GET"])
def shop_search():
    search = request.args.get("search", "").lower()
    filters = request.args.getlist("filters[]")  
    print("Search term:", search)
    print("Filters:", filters)
    params = []
    query = """
            SELECT s.shop_id, s.name, s.category, s.address, s.description, s.badge,
                si.image_url
            FROM shops s
            LEFT JOIN shop_images si ON s.shop_id = si.shop_id
            WHERE 1=1
        """

    if search:
        query += " AND (LOWER(name) LIKE ? OR LOWER(category) LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    if filters:
        placeholders = ",".join("?" for _ in filters)
        query += f" AND LOWER(s.category) IN ({placeholders})"
        params.extend([f.lower() for f in filters])

    query += " ORDER BY s.name ASC"
    shops = select_query(query, params)
    shops = [dict(row) for row in shops]
    print("Filtered shops:", shops) 
    return jsonify(shops)