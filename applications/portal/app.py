import os
import pymysql
from flask import Flask, jsonify, request, session, render_template, redirect, url_for
from flask import Flask, jsonify, request, session

from werkzeug.security import check_password_hash

from functools import wraps
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Flask session security
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY")

# Require an authenticated session
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return jsonify({
                "status": "error",
                "message": "Authentication required"
            }), 401

        return f(*args, **kwargs)

    return decorated_function


# Restrict access based on user role
def role_required(*allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "user_id" not in session:
                return jsonify({
                    "status": "error",
                    "message": "Authentication required"
                }), 401

            if session.get("role") not in allowed_roles:
                return jsonify({
                    "status": "error",
                    "message": "Access denied"
                }), 403

            return f(*args, **kwargs)

        return decorated_function

    return decorator
# MySQL connection function
def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor,
        charset="utf8mb4"
    )


# Main welcome endpoint
# Main homepage
@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return render_template("login.html")
# Employee dashboard
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("home"))

    return render_template("dashboard.html")
# Application health check
@app.route("/api/health")
def health():
    return jsonify({
        "application": "NEXORA",
        "status": "Healthy",
        "service": "Flask Backend"
    })

# Employee login
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({
            "status": "error",
            "message": "Username and password are required"
        }), 400

    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    u.user_id,
                    u.username,
                    u.password_hash,
                    u.role,
                    u.is_active,
                    e.employee_id,
                    e.full_name,
                    e.department_id,
                    d.department_name
                FROM users u
                JOIN employees e ON u.employee_id = e.employee_id
                JOIN departments d ON e.department_id = d.department_id
                WHERE u.username = %s
            """, (username,))

            user = cursor.fetchone()

        if not user or not user["is_active"]:
            return jsonify({
                "status": "error",
                "message": "Invalid username or password"
            }), 401

        if not check_password_hash(user["password_hash"], password):
            return jsonify({
                "status": "error",
                "message": "Invalid username or password"
            }), 401

        session.clear()
        session["user_id"] = user["user_id"]
        session["username"] = user["username"]
        session["role"] = user["role"]
        session["employee_id"] = user["employee_id"]
        session["department_id"] = user["department_id"]

        return jsonify({
            "status": "success",
            "message": "Login successful",
            "user": {
                "username": user["username"],
                "name": user["full_name"],
                "department": user["department_name"],
                "role": user["role"]
            }
        })

    except pymysql.MySQLError:
        app.logger.exception("Login database error")
        return jsonify({
            "status": "error",
            "message": "Authentication service unavailable"
        }), 503

    finally:
        if connection:
            connection.close()
# Verify current employee session
@app.route("/api/me", methods=["GET"])
def current_user():
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401

    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    u.user_id,
                    u.username,
                    u.role,
                    u.is_active,
                    e.employee_id,
                    e.full_name,
                    e.job_title,
                    d.department_name
                FROM users u
                JOIN employees e
                    ON u.employee_id = e.employee_id
                JOIN departments d
                    ON e.department_id = d.department_id
                WHERE u.user_id = %s
            """, (session["user_id"],))

            user = cursor.fetchone()

        if not user:
            session.clear()
            return jsonify({
                "status": "error",
                "message": "User account not found"
            }), 404

        return jsonify({
            "status": "success",
            "user": user
        })

    except pymysql.MySQLError:
        app.logger.exception("Current user lookup failed")
        return jsonify({
            "status": "error",
            "message": "Unable to retrieve user information"
        }), 503

    finally:
        if connection:
            connection.close()
# Employee logout
@app.route("/api/logout", methods=["POST"])
def logout():
    session.clear()

    return jsonify({
        "status": "success",
        "message": "Logged out successfully"
    })
# IT admin: View registered user accounts
@app.route("/api/admin/users", methods=["GET"])
@login_required
@role_required("it_admin")
def admin_users():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    user_id,
                    username,
                    role,
                    is_active,
                    employee_id
                FROM users
                ORDER BY user_id
            """)
            users = cursor.fetchall()

        return jsonify({
            "status": "success",
            "users": users
        })

    finally:
        connection.close()
# Retrieve departments from MySQL
@app.route("/api/departments")
def get_departments():
    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT department_id, department_name, description "
                "FROM departments ORDER BY department_id"
            )
            departments = cursor.fetchall()

        return jsonify({
            "status": "success",
            "count": len(departments),
            "departments": departments
        })

    except pymysql.MySQLError:
        return jsonify({
            "status": "error",
            "message": "Database connection failed"
        }), 503

    finally:
        if connection:
            connection.close()
# Retrieve employees with their department information
@app.route("/api/employees")
def get_employees():
    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    e.employee_id,
                    e.employee_code,
                    e.full_name,
                    e.email,
                    e.job_title,
                    e.employment_status,
                    d.department_name
                FROM employees e
                JOIN departments d
                    ON e.department_id = d.department_id
                ORDER BY e.employee_id
            """)

            employees = cursor.fetchall()

        return jsonify({
            "status": "success",
            "count": len(employees),
            "employees": employees
        })

    except pymysql.MySQLError:
        return jsonify({
            "status": "error",
            "message": "Unable to retrieve employee records"
        }), 503

    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
