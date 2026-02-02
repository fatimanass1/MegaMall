from flask import Blueprint, jsonify, render_template, request, session, url_for, redirect, flash
from flask_login import login_user, logout_user
from models.user import User
from database.database_connect import get_db_connection
from routes.auth_guard import login_required

auth_bp = Blueprint('auth_bp', __name__)


# صفحة auth الرئيسية (تسجيل دخول / تسجيل جديد)
@auth_bp.route('/', methods=['GET'])
def auth():
    return render_template('auth.html')


# API تسجيل الدخول
@auth_bp.route('/login', methods=['GET', 'POST'])
def api_login_handler():
    data = request.get_json()

    # لما يصير GET بدون JSON (احتياط)
    if not data:
        return jsonify({"message": "Invalid request."}), 400

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Please enter both email and password"}), 400

    conn = get_db_connection()
    user = conn.execute(
        'SELECT * FROM users WHERE email = ? AND password_hash = ?',
        (email, password)
    ).fetchone()
    conn.close()

    if user:
        print("Login successful for user:", email)

        # ✅ نخزن المعلومات في الـ session
        session['user_id'] = user['user_id']
        session['email'] = user['email']
        session['role'] = user['role']
        session['username'] = user['username']   # ← اسم المستخدم للبروفايل / الأفاتار

        # Flask-Login
        login_user(User(user["user_id"], user["email"], user["role"]))

        return jsonify({
            "message": "Login successful!",
            "redirect": url_for('home.home')
        }), 200

    else:
        return jsonify({
            "message": "Login failed. Please check your credentials."
        }), 401


# API التسجيل
@auth_bp.route('/register', methods=['POST'])
def api_register_handler():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request."}), 400

    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not email or not password or not username:
        return jsonify({"message": "Please enter username, email and password"}), 400
    else:
        conn = get_db_connection()
        try:
            cursor = conn.execute(
                'INSERT INTO users (email, username, password_hash) VALUES (?, ?, ?)',
                (email, username, password)
            )
            print("from cursor:", cursor)

            if cursor.rowcount == 1:
                conn.commit()

                # نرجع نجيب المستخدم اللي انضاف
                user = conn.execute(
                    'SELECT * FROM users WHERE email = ? AND password_hash = ?',
                    (email, password)
                ).fetchone()

                # ✅ نخزن المعلومات في الـ session
                session['user_id'] = user['user_id']
                session['email'] = user['email']
                session['role'] = user['role']
                session['username'] = user['username']   # ← حتى يظهر الاسم فوق بعد التسجيل

                # Flask-Login
                login_user(User(user["user_id"], user["email"], user["role"]))

                return jsonify({
                    "message": "Registration successful!",
                    "redirect": url_for('home.home')
                }), 201
            else:
                return jsonify({"message": "Registration failed unexpectedly."}), 500

        except Exception as e:
            print(f"Database error during registration: {e}")
            error_str = str(e)

            if 'UNIQUE constraint failed' in error_str or 'duplicate key value' in error_str:
                return jsonify({"message": "Registration failed. That email or username is already in use."}), 409
            else:
                return jsonify({"message": "A server error occurred during registration."}), 500

        finally:
            if 'conn' in locals() and conn:
                conn.close()


# صفحة البروفايل
@auth_bp.route('/profile')
@login_required
def profile():
    user_id = session.get('user_id')

    if not user_id:
        return redirect(url_for('auth_bp.auth'))

    conn = get_db_connection()
    user = conn.execute(
        'SELECT * FROM users WHERE user_id = ?',
        (user_id,)
    ).fetchone()
    conn.close()

    if not user:
        return redirect(url_for('home.home'))

    # يرسل بيانات اليوزر لملف profile.html
    return render_template('profile.html', user=user)


# تسجيل الخروج
@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    session.clear()
    return redirect(url_for('home.home'))
