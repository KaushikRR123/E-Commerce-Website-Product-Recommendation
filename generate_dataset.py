
import pandas as pd

products = []

# Generate laptop products
laptops = [
    ("HP Pavilion", "HP", 55000, "Intel i5 16GB RAM 512GB SSD"),
    ("Dell Inspiron", "Dell", 56000, "Intel i5 16GB RAM 512GB SSD"),
    ("Lenovo IdeaPad", "Lenovo", 54000, "Intel i5 16GB RAM 512GB SSD"),
    ("ASUS Vivobook", "ASUS", 53000, "Intel i5 16GB RAM 512GB SSD"),
    ("Acer Aspire", "Acer", 52000, "Intel i5 16GB RAM 512GB SSD"),
    ("HP Envy", "HP", 62000, "Intel i7 16GB RAM 1TB SSD"),
    ("Dell Vostro", "Dell", 60000, "Intel i7 16GB RAM 512GB SSD"),
    ("Lenovo ThinkBook", "Lenovo", 61000, "Intel i7 16GB RAM 512GB SSD"),
    ("ASUS Zenbook", "ASUS", 65000, "Intel i7 16GB RAM 1TB SSD"),
    ("Acer Swift", "Acer", 59000, "Intel i5 16GB RAM 1TB SSD"),
    ("HP Victus", "HP", 75000, "Ryzen 7 16GB RAM 512GB SSD"),
    ("ASUS TUF", "ASUS", 78000, "Ryzen 7 16GB RAM 1TB SSD"),
    ("Lenovo LOQ", "Lenovo", 80000, "Intel i7 16GB RAM 1TB SSD"),
    ("Acer Nitro", "Acer", 82000, "Intel i7 16GB RAM 512GB SSD"),
    ("Dell G15", "Dell", 85000, "Ryzen 7 16GB RAM 1TB SSD"),
    ("HP 15s", "HP", 48000, "Intel i3 8GB RAM 512GB SSD"),
    ("ASUS ExpertBook", "ASUS", 49000, "Intel i3 8GB RAM 512GB SSD"),
    ("Lenovo V15", "Lenovo", 47000, "Intel i3 8GB RAM 512GB SSD"),
    ("Acer Extensa", "Acer", 46000, "Intel i3 8GB RAM 512GB SSD"),
    ("Dell Vostro 3520", "Dell", 50000, "Intel i3 8GB RAM 512GB SSD"),
]

for name, brand, price, features in laptops:
    products.append({
        "product_name": name,
        "category": "Laptop",
        "brand": brand,
        "price": price,
        "description": f"{brand} laptop for everyday computing",
        "features": features
    })


# Generate products for other categories
categories = {
    "Mobile": [
        ("Samsung Galaxy", "Samsung", 45000, "8GB RAM 128GB storage 50MP camera"),
        ("iPhone", "Apple", 70000, "8GB RAM 128GB storage 48MP camera"),
        ("Redmi Note", "Xiaomi", 18000, "8GB RAM 128GB storage 108MP camera"),
        ("OnePlus Nord", "OnePlus", 30000, "12GB RAM 256GB storage 50MP camera"),
        ("Realme GT", "Realme", 28000, "8GB RAM 256GB storage 50MP camera"),
    ],
    "Headphones": [
        ("Sony WH", "Sony", 25000, "Bluetooth noise cancellation 30 hours battery"),
        ("Boat Rockerz", "Boat", 2000, "Bluetooth 20 hours battery"),
        ("JBL Tune", "JBL", 5000, "Bluetooth deep bass 40 hours battery"),
        ("Bose QuietComfort", "Bose", 28000, "Bluetooth noise cancellation 24 hours battery"),
        ("Sennheiser HD", "Sennheiser", 12000, "Wireless audio noise cancellation"),
    ],
    "Shoes": [
        ("Nike Air Max", "Nike", 8000, "Running breathable mesh cushioned sole"),
        ("Adidas Ultraboost", "Adidas", 9000, "Running mesh upper cushioned sole"),
        ("Puma Runner", "Puma", 4000, "Sports lightweight breathable sole"),
        ("Reebok Classic", "Reebok", 3500, "Casual comfortable leather shoes"),
        ("ASICS Gel", "ASICS", 7500, "Running gel cushioning support"),
    ],
    "Watch": [
        ("Casio G Shock", "Casio", 7000, "Digital water resistant shock resistant"),
        ("Apple Watch", "Apple", 30000, "Smartwatch fitness heart rate GPS"),
        ("Samsung Galaxy Watch", "Samsung", 25000, "Smartwatch fitness GPS health tracking"),
        ("Titan Analog", "Titan", 5000, "Analog stainless steel quartz watch"),
        ("Noise Smartwatch", "Noise", 3000, "Smartwatch Bluetooth fitness tracking"),
    ]
}

for category, items in categories.items():
    for name, brand, price, features in items:
        for i in range(4):
            products.append({
                "product_name": f"{name} {i + 1}",
                "category": category,
                "brand": brand,
                "price": price + (i * 500),
                "description": f"{brand} {category} for everyday use",
                "features": features
            })


df = pd.DataFrame(products)

df.insert(0, "product_id", range(1, len(df) + 1))

df.to_csv("dataset/products.csv", index=False)

print("Dataset created successfully!")
print("Total products:", len(df))
print("\nProducts by category:")
print(df["category"].value_counts())
