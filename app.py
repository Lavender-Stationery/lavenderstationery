import os
import psycopg2

from flask import Flask, request, render_template

app = Flask(__name__, static_url_path='/static')

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/subscribe", methods=["POST"])
def subscribe():
    email = request.form.get("email")
    print(email, flush=True)
    response_text = f"Subscribed {email}!"
    with psycopg2.connect(os.environ.get("DATABASE_URL")) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM subscribers WHERE email = %s", (email,))
            response = cur.fetchone()
            if response:
                response_text = f"You are already subscribed. You're all good!"
            else:
                cur.execute("INSERT INTO subscribers (email) VALUES (%s) ON CONFLICT (email) DO NOTHING", (email,))
                conn.commit()
    return response_text

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=os.environ.get("PORT", 5000), debug=os.environ.get("FLASK_DEBUG", "0") == "1")
