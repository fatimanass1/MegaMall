from database.database_connect import select_query, execute_query
from flask import Blueprint, render_template, session, request, redirect
from routes.auth_guard import login_required


dash_setting_bp = Blueprint('dash_settings', __name__)

@dash_setting_bp.route('/')
@login_required
def dash_settings():
    user_id =  session.get('user_id')
    print("User ID in session:", user_id)
    shop = select_query("""
        SELECT shop_id, name, category, address
        FROM shops
        WHERE owner_id = ?
    """, (user_id,))

    shop = shop[0] if shop else None

    # Get user account info
    user = select_query("""
        SELECT username, email
        FROM users
        WHERE user_id = ?
    """, (user_id,))

    user = user[0] if user else None
    return render_template('dashboard/dash-settings.html', shop=shop, user=user)
    

@dash_setting_bp.route('/update', methods=['POST'])
@login_required
def save_settings():
    user_id =  session.get('user_id')
    shop_name = request.form.get("shop_name")
    category = request.form.get("category")
    address = request.form.get("address")
    email = request.form.get("email")

    username = request.form.get("username")
    password = request.form.get("password")
    confirm = request.form.get("confirm_password")
    print("Received form data:", shop_name, category, address, email, username, password, confirm)
    # Update shop info
    execute_query("""
        UPDATE shops
        SET name = ?, category = ?, address = ?
        WHERE owner_id = ?
    """, (shop_name, category, address, user_id))

    # Update user email + username
    execute_query("""
        UPDATE users
        SET username = ?, email = ?
        WHERE user_id = ?
    """, (username, email, user_id))

    if password:
        if password != confirm:
            return "Passwords do not match", 400
        execute_query("""
            UPDATE users
            SET password_hash = ?
            WHERE user_id = ?
        """, (password, user_id))
    return redirect('/dashboard/dash_settings')