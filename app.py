from flask import Flask, request, jsonify, render_template
import sqlite3
import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "scores.db")

app = Flask(__name__)


def get_db():
	conn = sqlite3.connect(DB_PATH)
	conn.row_factory = sqlite3.Row
	return conn


def init_db():
	conn = get_db()
	conn.execute(
		"""
		CREATE TABLE IF NOT EXISTS scores (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			username TEXT NOT NULL,
			time REAL NOT NULL,
			date TEXT NOT NULL
		)
		"""
	)
	conn.commit()
	conn.close()


@app.route("/", methods=["GET"])
def index():
	return render_template("index.html")


@app.route("/save-score", methods=["POST"])
def save_score():
	if not request.is_json:
		return jsonify({"error": "Expected JSON"}), 400
	data = request.get_json()
	username = data.get("username")
	time_val = data.get("time")
	if not username or time_val is None:
		return jsonify({"error": "Missing 'username' or 'time'"}), 400
	try:
		time_val = float(time_val)
	except (TypeError, ValueError):
		return jsonify({"error": "Invalid 'time' value"}), 400

	date_str = datetime.datetime.utcnow().isoformat() + "Z"
	conn = get_db()
	cur = conn.execute(
		"INSERT INTO scores (username, time, date) VALUES (?, ?, ?)",
		(username, time_val, date_str),
	)
	conn.commit()
	score_id = cur.lastrowid
	conn.close()
	return jsonify({"id": score_id, "username": username, "time": time_val, "date": date_str}), 201


@app.route("/leaderboard", methods=["GET"])
def leaderboard():
	conn = get_db()
	cur = conn.execute(
		"SELECT username, time, date FROM scores ORDER BY time ASC, date ASC LIMIT 10"
	)
	rows = cur.fetchall()
	conn.close()
	results = [dict(row) for row in rows]
	return jsonify(results)


if __name__ == "__main__":
	init_db()
	app.run(host="0.0.0.0", port=5000, debug=True)
