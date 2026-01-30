from flask import Flask, render_template, request

app = Flask(__name__)

products = [
    {"name": "Smart Watch", "category": "electronics", "price": 1999, "image": "images/watch.png"},
    {"name": "Mobile Phone", "category": "mobiles", "price": 12999, "image": "images/mobile.png"},
    {"name": "Laptop", "category": "laptops", "price": 45999, "image": "images/laptop.png"},
    {"name": "Wireless Headphone", "category": "electronics", "price": 1999, "image": "images/headphone.png"},
    {"name": "DSLR Camera", "category": "electronics", "price": 35999, "image": "images/camera.png"},
]

@app.route("/")
def home():
    category = request.args.get("category")
    search = request.args.get("search")

    filtered = products

    if category:
        filtered = [p for p in filtered if p["category"] == category]

    if search:
        filtered = [p for p in filtered if search.lower() in p["name"].lower()]

    return render_template("index.html", products=filtered)

@app.route("/profile")
def profile():
    return render_template("profile.html")

if __name__ == "__main__":
    app.run(debug=True)
