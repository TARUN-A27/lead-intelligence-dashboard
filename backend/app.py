from flask import Flask, render_template, redirect, url_for
from routes.leads import leads_bp

app = Flask(__name__)

# Register API routes
app.register_blueprint(leads_bp, url_prefix="/api")


# -----------------------------
# DEFAULT ROUTE → ADMIN DASHBOARD
# -----------------------------
@app.route("/")
def admin_home():
    return render_template("admin-dashboard.html")


# -----------------------------
# OPTIONAL: EXPLICIT ADMIN PATH
# -----------------------------
@app.route("/admin")
def admin_dashboard():
    return render_template("admin-dashboard.html")


# -----------------------------
# HEALTH CHECK (MOVED)
# -----------------------------
@app.route("/health")
def health_check():
    return {"status": "Backend running"}


if __name__ == "__main__":
    app.run(debug=True)
