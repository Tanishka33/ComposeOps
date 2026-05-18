from flask import Flask, request
import os
import socket
from datetime import datetime

app = Flask(__name__)

os.makedirs("data", exist_ok=True)

HOSTNAME = socket.gethostname()

LOG_DIR = f"data/{HOSTNAME}"

os.makedirs(LOG_DIR, exist_ok=True)

DATA_FILE = f"{LOG_DIR}/activities.log"


@app.route("/")
@app.route("/")
def home():

    env = os.getenv("APP_ENV", "development")

    hostname = socket.gethostname()

    html = f"""
    <h1>ComposeOps Activity Logger</h1>

    <p><b>Environment:</b> {env}</p>

    <p><b>Container Hostname:</b> {hostname}</p>

    <p><b>Status:</b> Healthy</p>

    <form method="POST" action="/add">

        <input 
            type="text" 
            name="activity" 
            placeholder="Enter activity" 
            required
            style="
                padding:10px;
                width:300px;
            "
        >

        <button 
            type="submit"
            style="
                padding:10px;
                cursor:pointer;
            "
        >
            Save Activity
        </button>

    </form>
    """

    return html

@app.route("/add", methods=["POST"])
def add_activity():

    activity = request.form.get("activity")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    entry = f"""
Timestamp : {timestamp}
Environment : {os.getenv("APP_ENV", "development")}
Container : {socket.gethostname()}
Activity : {activity}
--------------------------------------------------
"""

    with open(DATA_FILE, "a") as file:
        file.write(entry)

    return """
    <h3>Activity Saved Successfully</h3>

    <a href="/">Go Back</a>
    """


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


app.run(host="0.0.0.0", port=5000)