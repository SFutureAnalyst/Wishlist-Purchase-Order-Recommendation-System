# 🛒 Wishlist Purchase Order Recommendation System

## 📌 Project Overview
Online shopping platforms such as Myntra allow users to save multiple products in a wishlist.  
However, users often face difficulty in deciding **which item to purchase first** due to varying prices, discounts, ratings, and reviews.

This project addresses that problem by building a **Wishlist Purchase Order Recommendation System** that suggests the **best item to buy first** using a **multi-criteria weighted scoring approach**.  
The system also includes a **budget-based recommendation mode** for practical decision-making.

---

## 🎯 Objectives
- Recommend the optimal purchase order from a wishlist  
- Consider multiple decision factors:
  - Price
  - Discount percentage
  - Product rating
  - Number of user reviews
- Provide a **budget-based recommendation**
- Present results through a **simple and interactive Streamlit UI**

---

## 🧠 Problem Statement
Users often add multiple products to an e-commerce wishlist but are unsure which product offers the best value for money at a given time.  
There is no built-in mechanism to prioritize wishlist items based on affordability, quality, and popularity.  
This project aims to solve this problem by intelligently ranking wishlist items.

---

## ⚙️ Methodology
1. Wishlist product data is collected manually to ensure ethical usage  
2. Numeric attributes are normalized to bring them to a common scale  
3. Weights are assigned to each factor based on importance  
4. A final score is computed for each product  
5. Products are ranked based on the score  
6. The highest-scoring product is recommended for purchase  

---

## 📐 Recommendation Formula
Score =
(0.35 × Discount) +
(0.30 × Rating) +
(0.20 × Reviews) -
(0.15 × Price)


The product with the **highest score** is considered the best purchase option.

---

## 🧰 Technology Stack
- **Programming Language:** Python  
- **Libraries:** Pandas, Streamlit  
- **Frontend Framework:** Streamlit  
- **Data Source:** Manually collected Myntra wishlist data  
- **Development Tools:** Jupyter Notebook, VS Code  

---

## 📂 Project Structure
Wishlist_project/
│
├── wishlist.csv # Dataset containing wishlist items
├── app.py # Streamlit web application
├── notebook.ipynb # Data processing and logic testing
└── README.md # Project documentation

---

## 🖥️ Features
- Multi-factor wishlist ranking
- Value-based recommendation (not just cheapest item)
- Budget-based recommendation mode
- Clear “Buy First” suggestion
- Interactive and user-friendly UI
- Deterministic and explainable output

---

## ▶️ How to Run the Project

### 1️⃣ Install required libraries
```bash
pip install pandas streamlit
Navigate to the project directory
cd Wishlist_project
3️⃣ Run the Streamlit application
streamlit run app.py
