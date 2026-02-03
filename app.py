from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def chat():
    user_query = ""
    results = []

    if request.method == "POST":
        user_query = request.form.get("message")

        url = "https://api.duckduckgo.com/"
        params = {
            "q": user_query,
            "format": "json"
        }

        response = requests.get(url, params=params)
        data = response.json()

        for item in data.get("RelatedTopics", [])[:5]:
            if "Text" in item:
                results.append(item["Text"])

    return render_template("chat.html", query=user_query, results=results)

if __name__ == "__main__":
    app.run()
