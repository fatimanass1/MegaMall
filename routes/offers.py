from flask import Blueprint, render_template
from database.database_connect import select_query

offers_bp = Blueprint('offers', __name__)

@offers_bp.route('/')
def offers():
    try:
        flash_products = select_query("""
            SELECT 
            *
            FROM offers WHERE CAST(product_id AS INTEGER) < 149;
          """
        )
        offer_products = select_query("""
        SELECT 
            *
            FROM offers WHERE CAST(product_id AS INTEGER) > 148;
        """)
    except Exception as e:
          print(f"Database error in products route: {e}")
    print(flash_products)
    
    return render_template('offers.html', flash_products=flash_products, offer_products=offer_products)
