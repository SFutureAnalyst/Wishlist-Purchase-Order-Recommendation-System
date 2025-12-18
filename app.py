import streamlit as st
import pandas as pd

st.set_page_config(page_title="Wishlist Purchase Recommendation", layout="wide")

st.title("🛒 Wishlist Purchase Order Recommendation System")
st.write("This system recommends which shirt to buy first based on price, discount, rating, and reviews.")

# Load data
df = pd.read_csv("wishlist_pro.csv")

# Normalize function
def normalize(col):
    return (col - col.min()) / (col.max() - col.min())

df["price_n"] = normalize(df["price"])
df["discount_n"] = normalize(df["discount"])
df["rating_n"] = normalize(df["rating"])
df["reviews_n"] = normalize(df["reviews"])

# Weights
w_discount = 0.35
w_rating = 0.30
w_reviews = 0.20
w_price = 0.15

# Score
df["score"] = (
    w_discount * df["discount_n"] +
    w_rating * df["rating_n"] +
    w_reviews * df["reviews_n"] -
    w_price * df["price_n"]
)

# Sort
df_sorted = df.sort_values(by="score", ascending=False)

# Show full wishlist
st.subheader("📋 Wishlist Items")
st.dataframe(df_sorted[[
    "brand", "product_name", "price", "discount", "rating", "reviews"
]])

# Top recommendation
top = df_sorted.iloc[0]

st.subheader("✅ Recommended to Buy First")
st.success(f"""
**Brand:** {top['brand']}  
**Product:** {top['product_name']}  
**Price:** ₹{top['price']}  
**Discount:** {top['discount']}%  
**Rating:** {top['rating']} ⭐  
**Reviews:** {top['reviews']}  
""")

# Ranking table
st.subheader("📊 Purchase Priority Order")
st.dataframe(df_sorted[[
    "brand", "product_name", "score"
]])
