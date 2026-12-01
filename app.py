from flask import Flask, render_template, jsonify, request
import pandas as pd

from model.recommendation import ProductRecommender

app = Flask(__name__)

# Load dataset
DATASET_PATH = "dataset/products.csv"
products = pd.read_csv(DATASET_PATH)

# Initialize recommendation model
recommender = ProductRecommender(DATASET_PATH)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/product/<int:product_id>")
def product_page(product_id):
    return render_template("product.html", product_id=product_id)


# API: Get all products (supports search and category filter)
@app.route("/api/products")
def get_products():
    search = request.args.get("search", "").strip().lower()
    category = request.args.get("category", "").strip()

    filtered = products.copy()

    if search:
        searchable = (
            filtered["product_name"].fillna("") + " " +
            filtered["brand"].fillna("") + " " +
            filtered["category"].fillna("") + " " +
            filtered["description"].fillna("") + " " +
            filtered["features"].fillna("")
        ).str.lower()

        filtered = filtered[searchable.str.contains(search, regex=False)]

    if category:
        filtered = filtered[
            filtered["category"].str.lower() == category.lower()
        ]

    return jsonify(filtered.fillna("").to_dict(orient="records"))


# API: Get one product
@app.route("/api/products/<int:product_id>")
def get_product(product_id):
    result = products[products["product_id"] == product_id]

    if result.empty:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(result.iloc[0].fillna("").to_dict())


# API: Get the TOP 5 recommendations
@app.route("/api/products/<int:product_id>/recommendations")
def get_recommendations(product_id):
    result = products[products["product_id"] == product_id]

    if result.empty:
        return jsonify({"error": "Product not found"}), 404

    recommendations = recommender.recommend(product_id, top_n=5)
    return jsonify(recommendations)


if __name__ == "__main__":
    app.run(debug=True)
