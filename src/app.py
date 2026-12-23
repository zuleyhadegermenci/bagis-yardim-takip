import logging
import os
import sqlite3
from datetime import date

from flask import Flask, g, jsonify, request

SCHEMA = """
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS donations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_name TEXT NOT NULL,
    amount REAL NOT NULL CHECK (amount > 0),
    category_id INTEGER NOT NULL REFERENCES categories(id),
    donated_at TEXT NOT NULL,
    note TEXT
);
CREATE TABLE IF NOT EXISTS distributions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    beneficiary TEXT NOT NULL,
    amount REAL NOT NULL CHECK (amount > 0),
    category_id INTEGER NOT NULL REFERENCES categories(id),
    distributed_at TEXT NOT NULL,
    note TEXT
);
"""

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("bagis-takip")


def create_app(db_path=None):
    app = Flask(__name__)
    app.config["DATABASE"] = db_path or os.environ.get("DATABASE", "data.db")

    def get_db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory = sqlite3.Row
            g.db.execute("PRAGMA foreign_keys = ON")
        return g.db

    @app.teardown_appcontext
    def close_db(_exc):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    with app.app_context():
        get_db().executescript(SCHEMA)

    def error(message, status=400):
        return jsonify({"error": message}), status

    def parse_amount(value):
        try:
            amount = float(value)
        except (TypeError, ValueError):
            return None
        return amount if amount > 0 else None

    def category_exists(category_id):
        row = get_db().execute(
            "SELECT 1 FROM categories WHERE id = ?", (category_id,)
        ).fetchone()
        return row is not None

    # ---- Sağlık kontrolü -------------------------------------------------
    @app.get("/health")
    def health():
        try:
            get_db().execute("SELECT 1")
        except sqlite3.Error:
            log.exception("Health check başarısız")
            return jsonify({"status": "error"}), 500
        return jsonify({"status": "ok"})

    @app.get("/")
    def index():
        return jsonify({
            "service": "Bağış ve Yardım Takip Sistemi",
            "ui": "/ui",
            "endpoints": ["/health", "/categories", "/donations",
                          "/distributions", "/summary"],
        })

    # ---- Web arayüzü ------------------------------------------------------
    @app.get("/ui")
    def ui():
        return app.send_static_file("index.html")

    # ---- Fonksiyon 1: Yardım kategorisi ---------------------------------
    @app.get("/categories")
    def list_categories():
        rows = get_db().execute("SELECT id, name FROM categories ORDER BY id")
        return jsonify([dict(r) for r in rows])

    @app.post("/categories")
    def add_category():
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or "").strip()
        if not name:
            return error("name zorunludur")
        db = get_db()
        try:
            cur = db.execute("INSERT INTO categories (name) VALUES (?)", (name,))
            db.commit()
        except sqlite3.IntegrityError:
            return error("Bu kategori zaten var", 409)
        log.info("Kategori eklendi: %s", name)
        return jsonify({"id": cur.lastrowid, "name": name}), 201

    # ---- Fonksiyon 2: Bağış kaydı ---------------------------------------
    @app.get("/donations")
    def list_donations():
        rows = get_db().execute(
            "SELECT * FROM donations ORDER BY donated_at DESC, id DESC"
        )
        return jsonify([dict(r) for r in rows])

    @app.post("/donations")
    def add_donation():
        data = request.get_json(silent=True) or {}
        donor = (data.get("donor_name") or "").strip()
        amount = parse_amount(data.get("amount"))
        category_id = data.get("category_id")
        if not donor:
            return error("donor_name zorunludur")
        if amount is None:
            return error("amount sıfırdan büyük bir sayı olmalıdır")
        if not category_exists(category_id):
            return error("Geçersiz category_id", 404)
        db = get_db()
        cur = db.execute(
            "INSERT INTO donations (donor_name, amount, category_id, donated_at, note)"
            " VALUES (?, ?, ?, ?, ?)",
            (donor, amount, category_id,
             data.get("donated_at") or date.today().isoformat(), data.get("note")),
        )
        db.commit()
        log.info("Bağış kaydedildi: id=%s tutar=%s", cur.lastrowid, amount)
        return jsonify({"id": cur.lastrowid}), 201

    # ---- Fonksiyon 3: Yardım dağıtımı takibi ----------------------------
    @app.get("/distributions")
    def list_distributions():
        rows = get_db().execute(
            "SELECT * FROM distributions ORDER BY distributed_at DESC, id DESC"
        )
        return jsonify([dict(r) for r in rows])

    @app.post("/distributions")
    def add_distribution():
        data = request.get_json(silent=True) or {}
        beneficiary = (data.get("beneficiary") or "").strip()
        amount = parse_amount(data.get("amount"))
        category_id = data.get("category_id")
        if not beneficiary:
            return error("beneficiary zorunludur")
        if amount is None:
            return error("amount sıfırdan büyük bir sayı olmalıdır")
        if not category_exists(category_id):
            return error("Geçersiz category_id", 404)
        db = get_db()
        cur = db.execute(
            "INSERT INTO distributions"
            " (beneficiary, amount, category_id, distributed_at, note)"
            " VALUES (?, ?, ?, ?, ?)",
            (beneficiary, amount, category_id,
             data.get("distributed_at") or date.today().isoformat(), data.get("note")),
        )
        db.commit()
        log.info("Dağıtım kaydedildi: id=%s tutar=%s", cur.lastrowid, amount)
        return jsonify({"id": cur.lastrowid}), 201

    # ---- Fonksiyon 4: Özet rapor ----------------------------------------
    @app.get("/summary")
    def summary():
        rows = get_db().execute(
            """
            SELECT c.id AS category_id, c.name,
                   COALESCE((SELECT SUM(amount) FROM donations d
                             WHERE d.category_id = c.id), 0) AS donated,
                   COALESCE((SELECT SUM(amount) FROM distributions x
                             WHERE x.category_id = c.id), 0) AS distributed
            FROM categories c ORDER BY c.id
            """
        )
        items = []
        for r in rows:
            item = dict(r)
            item["balance"] = item["donated"] - item["distributed"]
            items.append(item)
        return jsonify({
            "categories": items,
            "total_donated": sum(i["donated"] for i in items),
            "total_distributed": sum(i["distributed"] for i in items),
            "total_balance": sum(i["balance"] for i in items),
        })

    return app


app = None


def get_app():
    global app
    if app is None:
        app = create_app()
    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
