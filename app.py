from os import urandom
from flask import Flask, flash, redirect, render_template, request, session, Blueprint
from flask_login import LoginManager, login_user, logout_user, login_required, current_user, UserMixin
from database.database_connect import get_user_by_id
from database.database_connect import get_db_connection, close_db_connection
from routes.home import home_bp
from routes.shops import shops_bp
from routes.shop_page import shop_page_bp
from routes.products import products_bp
from routes.product_page import product_page_bp
from routes.offers import offers_bp
from routes.call import call_bp
from routes.cart import cart_bp
from routes.auth import auth_bp
from routes.dashboard.dashboard import dashboard_bp
from routes.dashboard.dash_products import dash_products_bp
from routes.dashboard.dash_orders import dash_orders_bp
from routes.dashboard.dash_reviews import dash_reviews_bp
from routes.dashboard.dash_customers import dash_customers_bp
from routes.dashboard.dash_settings import dash_setting_bp
from routes.orders import orders_bp
from models.user import User



app = Flask(__name__)
app.secret_key = urandom(24).hex()

login_manager = LoginManager(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    row = get_user_by_id(user_id)
    if row:
        return User(row["user_id"], row["email"], row["role"])
    return None

@app.context_processor
def inject_session():
    return dict(session=session)


app.register_blueprint(home_bp)
app.register_blueprint(shops_bp, url_prefix='/shops')
app.register_blueprint(products_bp, url_prefix='/products')
app.register_blueprint(offers_bp, url_prefix='/offers')
app.register_blueprint(call_bp, url_prefix='/call')
app.register_blueprint(cart_bp, url_prefix='/cart')
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
app.register_blueprint(dash_products_bp, url_prefix='/dashboard/dash_products')
app.register_blueprint(dash_orders_bp, url_prefix='/dashboard/dash_orders') 
app.register_blueprint(dash_reviews_bp, url_prefix='/dashboard/dash_reviews')
app.register_blueprint(dash_customers_bp, url_prefix='/dashboard/dash_customers')
app.register_blueprint(dash_setting_bp, url_prefix='/dashboard/dash_settings')
app.register_blueprint(product_page_bp, url_prefix='/product_page')
app.register_blueprint(shop_page_bp, url_prefix='/shop_page')
app.register_blueprint(orders_bp, url_prefix='/orders')

    
if __name__ == '__main__':
    app.run(debug=True)
