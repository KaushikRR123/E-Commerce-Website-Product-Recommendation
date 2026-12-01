import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ProductRecommender:

    def __init__(self, dataset_path):
        self.products = pd.read_csv(dataset_path)

        # Keep the existing content-based recommendation approach.
        self.products["combined_features"] = (
            self.products["description"].fillna("") + " " +
            self.products["features"].fillna("")
        )

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.feature_matrix = self.vectorizer.fit_transform(
            self.products["combined_features"]
        )

        self.similarity_matrix = cosine_similarity(self.feature_matrix)
        print("Recommendation model initialized!")

    def recommend(self, product_id, top_n=5):
        matches = self.products[
            self.products["product_id"] == product_id
        ]

        if matches.empty:
            return []

        product_index = matches.index[0]
        selected_product = self.products.iloc[product_index]

        # Preserve the existing same-category recommendation rule.
        category_products = self.products[
            self.products["category"] == selected_product["category"]
        ]

        recommendations = []

        for index, product in category_products.iterrows():
            # Do not recommend the product the user is already viewing.
            if product["product_id"] == product_id:
                continue

            # Existing scoring weights are unchanged:
            # Feature similarity 50%, price similarity 30%, brand 20%.
            feature_score = self.similarity_matrix[product_index, index]

            selected_price = float(selected_product["price"])
            other_price = float(product["price"])
            max_price = max(selected_price, other_price)

            price_score = (
                1 - abs(selected_price - other_price) / max_price
                if max_price else 0
            )

            brand_score = (
                1.0
                if selected_product["brand"] == product["brand"]
                else 0.0
            )

            final_score = (
                (feature_score * 0.50) +
                (price_score * 0.30) +
                (brand_score * 0.20)
            )

            recommendations.append({
                "product_id": int(product["product_id"]),
                "product_name": product["product_name"],
                "category": product["category"],
                "brand": product["brand"],
                "price": float(product["price"]),
                "description": product.get("description", ""),
                "features": product.get("features", ""),
                "image_url": product.get("image_url", ""),
                "feature_similarity": round(float(feature_score) * 100, 2),
                "price_similarity": round(float(price_score) * 100, 2),
                "final_score": round(float(final_score) * 100, 2)
            })

        # Highest-scoring products first; return only the top N.
        recommendations.sort(
            key=lambda item: item["final_score"],
            reverse=True
        )

        return recommendations[:top_n]
