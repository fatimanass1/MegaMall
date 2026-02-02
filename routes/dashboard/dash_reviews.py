from flask import Blueprint, render_template
from routes.auth_guard import login_required


dash_reviews_bp = Blueprint('dash_reviews', __name__)

@dash_reviews_bp.route('/')
@login_required
def dash_reviews():
    return render_template('dashboard/dash-reviews.html')