import os
import pymysql
import socket
import json
import base64
from io import BytesIO
from flask import Flask, jsonify, request, session, render_template, redirect, url_for, send_file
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
# Communicate with the HR department file worker
HR_WORKER_SOCKET = "/run/nexora-hr/worker.sock"

def hr_worker_request(payload):
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as worker:
            worker.settimeout(10)
            worker.connect(HR_WORKER_SOCKET)

            message = json.dumps(payload).encode("utf-8") + b"\n"
            worker.sendall(message)

            response = bytearray()

            while b"\n" not in response:
                chunk = worker.recv(65536)

                if not chunk:
                    raise ConnectionError("HR worker closed the connection")

                response.extend(chunk)

                if len(response) > 7 * 1024 * 1024:
                    raise ValueError("HR worker response too large")

            return json.loads(response.split(b"\n", 1)[0].decode("utf-8"))

    except (OSError, ValueError, json.JSONDecodeError):
        app.logger.exception("HR worker communication failed")
        return {
            "status": "error",
            "message": "HR file service is currently unavailable"
        }
# Check whether the logged-in user can access HR files
def hr_access_required():
    if "user_id" not in session:
        return False, (jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401)

    if session.get("department_name") != "HR" and session.get("role") != "it_admin":
        return False, (jsonify({
            "status": "error",
            "message": "Access denied"
        }), 403)

    return True, None
# List HR department documents
@app.route("/api/hr/files", methods=["GET"])
def list_hr_files():
    allowed, error = hr_access_required()

    if not allowed:
        return error

    result = hr_worker_request({
        "operation": "list"
    })

    if result.get("status") != "success":
        return jsonify(result), 503

    return jsonify(result), 200
# Download an HR department document
@app.route("/api/hr/files/<filename>", methods=["GET"])
def download_hr_file(filename):
    allowed, error = hr_access_required()

    if not allowed:
        return error

    result = hr_worker_request({
        "operation": "download",
        "filename": filename
    })

    if result.get("status") != "success":
        return jsonify(result), 404

    try:
        file_data = base64.b64decode(result["content"], validate=True)

        return send_file(
            BytesIO(file_data),
            as_attachment=True,
            download_name=filename
        )

    except (ValueError, KeyError):
        app.logger.exception("Invalid HR file response")
        return jsonify({
            "status": "error",
            "message": "Unable to process requested document"
        }), 500
# Upload an HR department document
@app.route("/api/hr/files", methods=["POST"])
def upload_hr_file():
    allowed, error = hr_access_required()

    if not allowed:
        return error

    data = request.get_json(silent=True) or {}

    filename = data.get("filename")
    content = data.get("content")

    if not filename or not content:
        return jsonify({
            "status": "error",
            "message": "Filename and file content are required"
        }), 400

    if not isinstance(filename, str) or not isinstance(content, str):
        return jsonify({
            "status": "error",
            "message": "Invalid upload data"
        }), 400

    if len(content) > 7 * 1024 * 1024:
        return jsonify({
            "status": "error",
            "message": "Upload exceeds the allowed size"
        }), 413

    result = hr_worker_request({
        "operation": "upload",
        "filename": filename,
        "content": content
    })

    if result.get("status") != "success":
        return jsonify(result), 400

    return jsonify(result), 201
# ==========================================
# FINANCE DEPARTMENT FILE WORKER
# ==========================================

FINANCE_WORKER_SOCKET = "/run/nexora-finance/worker.sock"


# Communicate with the Finance department file worker
def finance_worker_request(payload):
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as worker:
            worker.settimeout(10)
            worker.connect(FINANCE_WORKER_SOCKET)

            message = json.dumps(payload).encode("utf-8") + b"\n"
            worker.sendall(message)

            response = bytearray()

            while b"\n" not in response:
                chunk = worker.recv(65536)

                if not chunk:
                    raise ConnectionError("Finance worker closed the connection")

                response.extend(chunk)

                if len(response) > 7 * 1024 * 1024:
                    raise ValueError("Finance worker response too large")

            return json.loads(response.split(b"\n", 1)[0].decode("utf-8"))

    except (OSError, ValueError, json.JSONDecodeError):
        app.logger.exception("Finance worker communication failed")
        return {
            "status": "error",
            "message": "Finance file service is currently unavailable"
        }


# Check whether the logged-in user can access Finance files
def finance_access_required():
    if "user_id" not in session:
        return False, (jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401)

    if session.get("department_name") != "Finance" and session.get("role") != "it_admin":
        return False, (jsonify({
            "status": "error",
            "message": "Access denied"
        }), 403)

    return True, None


# List Finance department documents
@app.route("/api/finance/files", methods=["GET"])
def list_finance_files():
    allowed, error = finance_access_required()

    if not allowed:
        return error

    result = finance_worker_request({
        "operation": "list"
    })

    if result.get("status") != "success":
        return jsonify(result), 503

    return jsonify(result), 200


# Download a Finance department document
@app.route("/api/finance/files/<filename>", methods=["GET"])
def download_finance_file(filename):
    allowed, error = finance_access_required()

    if not allowed:
        return error

    result = finance_worker_request({
        "operation": "download",
        "filename": filename
    })

    if result.get("status") != "success":
        return jsonify(result), 404

    try:
        file_data = base64.b64decode(result["content"], validate=True)

        return send_file(
            BytesIO(file_data),
            as_attachment=True,
            download_name=filename
        )

    except (ValueError, KeyError):
        app.logger.exception("Invalid Finance file response")
        return jsonify({
            "status": "error",
            "message": "Unable to process requested document"
        }), 500


# Upload a Finance department document
@app.route("/api/finance/files", methods=["POST"])
def upload_finance_file():
    allowed, error = finance_access_required()

    if not allowed:
        return error

    data = request.get_json(silent=True) or {}

    filename = data.get("filename")
    content = data.get("content")

    if not filename or not content:
        return jsonify({
            "status": "error",
            "message": "Filename and file content are required"
        }), 400

    if not isinstance(filename, str) or not isinstance(content, str):
        return jsonify({
            "status": "error",
            "message": "Invalid upload data"
        }), 400

    if len(content) > 7 * 1024 * 1024:
        return jsonify({
            "status": "error",
            "message": "Upload exceeds the allowed size"
        }), 413

    result = finance_worker_request({
        "operation": "upload",
        "filename": filename,
        "content": content
    })

    if result.get("status") != "success":
        return jsonify(result), 400

    return jsonify(result), 201

# ==========================================
# OPERATIONS DEPARTMENT FILE WORKER
# ==========================================

OPERATIONS_WORKER_SOCKET = "/run/nexora-operations/worker.sock"


# Communicate with the Operations department file worker
def operations_worker_request(payload):
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as worker:
            worker.settimeout(10)
            worker.connect(OPERATIONS_WORKER_SOCKET)

            message = json.dumps(payload).encode("utf-8") + b"\n"
            worker.sendall(message)

            response = bytearray()

            while b"\n" not in response:
                chunk = worker.recv(65536)

                if not chunk:
                    raise ConnectionError("Operations worker closed the connection")

                response.extend(chunk)

                if len(response) > 7 * 1024 * 1024:
                    raise ValueError("Operations worker response too large")

            return json.loads(response.split(b"\n", 1)[0].decode("utf-8"))

    except (OSError, ValueError, json.JSONDecodeError):
        app.logger.exception("Operations worker communication failed")
        return {
            "status": "error",
            "message": "Operations file service is currently unavailable"
        }


# Check whether the logged-in user can access Operations files
def operations_access_required():
    if "user_id" not in session:
        return False, (jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401)

    if session.get("department_name") != "Operations" and session.get("role") != "it_admin":
        return False, (jsonify({
            "status": "error",
            "message": "Access denied"
        }), 403)

    return True, None


# List Operations department documents
@app.route("/api/operations/files", methods=["GET"])
def list_operations_files():
    allowed, error = operations_access_required()

    if not allowed:
        return error

    result = operations_worker_request({
        "operation": "list"
    })

    if result.get("status") != "success":
        return jsonify(result), 503

    return jsonify(result), 200


# Download an Operations department document
@app.route("/api/operations/files/<filename>", methods=["GET"])
def download_operations_file(filename):
    allowed, error = operations_access_required()

    if not allowed:
        return error

    result = operations_worker_request({
        "operation": "download",
        "filename": filename
    })

    if result.get("status") != "success":
        return jsonify(result), 404

    try:
        file_data = base64.b64decode(result["content"], validate=True)

        return send_file(
            BytesIO(file_data),
            as_attachment=True,
            download_name=filename
        )

    except (ValueError, KeyError):
        app.logger.exception("Invalid Operations file response")
        return jsonify({
            "status": "error",
            "message": "Unable to process requested document"
        }), 500


# Upload an Operations department document
@app.route("/api/operations/files", methods=["POST"])
def upload_operations_file():
    allowed, error = operations_access_required()

    if not allowed:
        return error

    data = request.get_json(silent=True) or {}

    filename = data.get("filename")
    content = data.get("content")

    if not filename or not content:
        return jsonify({
            "status": "error",
            "message": "Filename and file content are required"
        }), 400

    if not isinstance(filename, str) or not isinstance(content, str):
        return jsonify({
            "status": "error",
            "message": "Invalid upload data"
        }), 400

    if len(content) > 7 * 1024 * 1024:
        return jsonify({
            "status": "error",
            "message": "Upload exceeds the allowed size"
        }), 413

    result = operations_worker_request({
        "operation": "upload",
        "filename": filename,
        "content": content
    })

    if result.get("status") != "success":
        return jsonify(result), 400

    return jsonify(result), 201
MANAGEMENT_WORKER_SOCKET = "/run/nexora-management/worker.sock"


# Communicate with the Management department file worker
def management_worker_request(payload):
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as worker:
            worker.settimeout(10)
            worker.connect(MANAGEMENT_WORKER_SOCKET)

            message = json.dumps(payload).encode("utf-8") + b"\n"
            worker.sendall(message)

            response = bytearray()

            while b"\n" not in response:
                chunk = worker.recv(65536)

                if not chunk:
                    raise ConnectionError("Management worker closed the connection")

                response.extend(chunk)

                if len(response) > 7 * 1024 * 1024:
                    raise ValueError("Management worker response too large")

            return json.loads(response.split(b"\n", 1)[0].decode("utf-8"))

    except (OSError, ValueError, json.JSONDecodeError):
        app.logger.exception("Management worker communication failed")
        return {
            "status": "error",
            "message": "Management file service is currently unavailable"
        }


# Check whether the logged-in user can access Management files
def management_access_required():
    if "user_id" not in session:
        return False, (jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401)

    if session.get("department_name") != "Management" and session.get("role") != "it_admin":
        return False, (jsonify({
            "status": "error",
            "message": "Access denied"
        }), 403)

    return True, None


# List Management department documents
@app.route("/api/management/files", methods=["GET"])
def list_management_files():
    allowed, error = management_access_required()

    if not allowed:
        return error

    result = management_worker_request({
        "operation": "list"
    })

    if result.get("status") != "success":
        return jsonify(result), 503

    return jsonify(result), 200


# Download an Management department document
@app.route("/api/management/files/<filename>", methods=["GET"])
def download_management_file(filename):
    allowed, error = management_access_required()

    if not allowed:
        return error

    result = management_worker_request({
        "operation": "download",
        "filename": filename
    })

    if result.get("status") != "success":
        return jsonify(result), 404

    try:
        file_data = base64.b64decode(result["content"], validate=True)

        return send_file(
            BytesIO(file_data),
            as_attachment=True,
            download_name=filename
        )

    except (ValueError, KeyError):
        app.logger.exception("Invalid Management file response")
        return jsonify({
            "status": "error",
            "message": "Unable to process requested document"
        }), 500


# Upload an Management department document
@app.route("/api/management/files", methods=["POST"])
def upload_management_file():
    allowed, error = management_access_required()

    if not allowed:
        return error

    data = request.get_json(silent=True) or {}

    filename = data.get("filename")
    content = data.get("content")

    if not filename or not content:
        return jsonify({
            "status": "error",
            "message": "Filename and file content are required"
        }), 400

    if not isinstance(filename, str) or not isinstance(content, str):
        return jsonify({
            "status": "error",
            "message": "Invalid upload data"
        }), 400

    if len(content) > 7 * 1024 * 1024:
        return jsonify({
            "status": "error",
            "message": "Upload exceeds the allowed size"
        }), 413

    result = management_worker_request({
        "operation": "upload",
        "filename": filename,
        "content": content
    })

    if result.get("status") != "success":
        return jsonify(result), 400

    return jsonify(result), 201
IT_WORKER_SOCKET = "/run/nexora-it/worker.sock"


# Communicate with the IT department file worker
def it_worker_request(payload):
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as worker:
            worker.settimeout(10)
            worker.connect(IT_WORKER_SOCKET)

            message = json.dumps(payload).encode("utf-8") + b"\n"
            worker.sendall(message)

            response = bytearray()

            while b"\n" not in response:
                chunk = worker.recv(65536)

                if not chunk:
                    raise ConnectionError("IT worker closed the connection")

                response.extend(chunk)

                if len(response) > 7 * 1024 * 1024:
                    raise ValueError("IT worker response too large")

            return json.loads(response.split(b"\n", 1)[0].decode("utf-8"))

    except (OSError, ValueError, json.JSONDecodeError):
        app.logger.exception("IT worker communication failed")
        return {
            "status": "error",
            "message": "IT file service is currently unavailable"
        }


# Check whether the logged-in user can access IT files
def it_access_required():
    if "user_id" not in session:
        return False, (jsonify({
            "status": "error",
            "message": "Authentication required"
        }), 401)

    if session.get("department_name") != "IT" and session.get("role") != "it_admin":
        return False, (jsonify({
            "status": "error",
            "message": "Access denied"
        }), 403)

    return True, None


# List IT department documents
@app.route("/api/it/files", methods=["GET"])
def list_it_files():
    allowed, error = it_access_required()

    if not allowed:
        return error

    result = it_worker_request({
        "operation": "list"
    })

    if result.get("status") != "success":
        return jsonify(result), 503

    return jsonify(result), 200


# Download an IT department document
@app.route("/api/it/files/<filename>", methods=["GET"])
def download_it_file(filename):
    allowed, error = it_access_required()

    if not allowed:
        return error

    result = it_worker_request({
        "operation": "download",
        "filename": filename
    })

    if result.get("status") != "success":
        return jsonify(result), 404

    try:
        file_data = base64.b64decode(result["content"], validate=True)

        return send_file(
            BytesIO(file_data),
            as_attachment=True,
            download_name=filename
        )

    except (ValueError, KeyError):
        app.logger.exception("Invalid IT file response")
        return jsonify({
            "status": "error",
            "message": "Unable to process requested document"
        }), 500


# Upload an IT department document
@app.route("/api/it/files", methods=["POST"])
def upload_it_file():
    allowed, error = it_access_required()

    if not allowed:
        return error

    data = request.get_json(silent=True) or {}

    filename = data.get("filename")
    content = data.get("content")

    if not filename or not content:
        return jsonify({
            "status": "error",
            "message": "Filename and file content are required"
        }), 400

    if not isinstance(filename, str) or not isinstance(content, str):
        return jsonify({
            "status": "error",
            "message": "Invalid upload data"
        }), 400

    if len(content) > 7 * 1024 * 1024:
        return jsonify({
            "status": "error",
            "message": "Upload exceeds the allowed size"
        }), 413

    result = it_worker_request({
        "operation": "upload",
        "filename": filename,
        "content": content
    })

    if result.get("status") != "success":
        return jsonify(result), 400

    return jsonify(result), 201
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

# Employee document management page
@app.route("/documents")
def documents():
    if "user_id" not in session:
        return redirect(url_for("home"))

    return render_template("documents.html")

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
        session["department_name"] = user["department_name"]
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
