from flask import Flask, render_template, request
from utils.jobs_api import fetch_jobs

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    jobs = []
    query = ""
    if request.method == "POST":
        query = request.form.get("query")
        jobs = fetch_jobs(query)
    return render_template("index.html", jobs=jobs, query=query)

if __name__ == "__main__":
    app.run(debug=True)