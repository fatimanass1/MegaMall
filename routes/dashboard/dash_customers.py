from flask import Blueprint, render_template
from routes.auth_guard import login_required


dash_customers_bp = Blueprint('dash_customers', __name__)

@dash_customers_bp.route('/')
@login_required
def dash_customers():
    return render_template('dashboard/dash-customers.html')