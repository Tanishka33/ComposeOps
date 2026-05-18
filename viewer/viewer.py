from flask import Flask
import os

app = Flask(__name__)

LOGS_DIR = "/shared-logs"


@app.route("/")
@app.route("/view")
def view_logs():

    html = "<h1>ComposeOps Log Viewer</h1>"

    if os.path.exists(LOGS_DIR):

        containers = os.listdir(LOGS_DIR)

        for container in containers:

            container_path = f"{LOGS_DIR}/{container}/activities.log"

            if os.path.exists(container_path):

                with open(container_path, "r") as file:

                    logs = file.read()

                html += f"""
                <h2>{container}</h2>

                <div style='
                    background:#f4f4f4;
                    padding:10px;
                    margin-bottom:20px;
                    border-left:5px solid green;
                '>

                <pre>{logs}</pre>

                </div>
                """

    return html


app.run(host="0.0.0.0", port=5001)