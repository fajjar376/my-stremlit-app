import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Company Orders Dashboard", layout="wide")

st.title("📦 Company Orders Dashboard")
st.write("This is a starting template for your company order system.")

# --- Sidebar for adding orders ---
st.sidebar.header("Add New Order")

customer_name = st.sidebar.text_input("Customer Name")
product_name = st.sidebar.text_input("Product Name")
quantity = st.sidebar.number_input("Quantity", min_value=1, step=1)
price = st.sidebar.number_input("Price per unit", min_value=0.0, step=0.01)

if st.sidebar.button("Add Order"):
    if customer_name and product_name:
        new_order = {"Customer": customer_name,
                     "Product": product_name,
                     "Quantity": quantity,
                     "Price": price,
                     "Total": quantity*price}
        # Save in session state
        if "orders" not in st.session_state:
            st.session_state.orders = pd.DataFrame(columns=new_order.keys())
        st.session_state.orders = pd.concat([st.session_state.orders, pd.DataFrame([new_order])], ignore_index=True)
        st.success("Order added successfully!")
    else:
        st.warning("Please enter Customer Name and Product Name.")

# --- Display orders ---
st.header("📋 Current Orders")

if "orders" in st.session_state and not st.session_state.orders.empty:
    st.dataframe(st.session_state.orders)

    # --- Summary Metrics ---
    total_orders = len(st.session_state.orders)
    total_revenue = st.session_state.orders["Total"].sum()
    total_quantity = st.session_state.orders["Quantity"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Orders", total_orders)
    col2.metric("Total Quantity", total_quantity)
    col3.metric("Total Revenue ($)", f"${total_revenue:.2f}")

    # --- Simple chart ---
    st.subheader("Revenue by Product")
    revenue_chart = st.session_state.orders.groupby("Product")["Total"].sum().reset_index()
    st.bar_chart(revenue_chart.set_index("Product"))

else:
    st.info("No orders added yet. Use the sidebar to add orders.")
