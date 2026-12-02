import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from database import init_db, create_user, verify_user

st.set_page_config(page_title="Used Car Price Estimator", page_icon="🚗", layout="wide")
init_db()

DATA_PATH = Path(__file__).parent / "data" / "used_cars.csv"

def load_data():
    return pd.read_csv(DATA_PATH)

def show_login():
    st.title("🚗 Used Car Price Estimation")
    st.write("Create an account or log in to explore the used-car dashboard.")
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            if verify_user(username.strip(), password):
                st.session_state["user"] = username.strip()
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")
    with tab2:
        with st.form("signup_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            signed_up = st.form_submit_button("Create Account", use_container_width=True)
        if signed_up:
            if len(new_username.strip()) < 3:
                st.error("Username must contain at least 3 characters.")
            elif len(new_password) < 8:
                st.error("Password must contain at least 8 characters.")
            elif new_password != confirm_password:
                st.error("Passwords do not match.")
            else:
                ok, message = create_user(new_username.strip(), new_password)
                if ok:
                    st.success(message + " You can now log in.")
                else:
                    st.error(message)

if "user" not in st.session_state:
    show_login()
    st.stop()

with st.sidebar:
    st.title("🚘 Car Dashboard")
    st.write(f"Logged in as **{st.session_state['user']}**")
    page = st.radio("Navigation", ["Home", "Dashboard", "Price Estimation", "About"])
    if st.button("Logout", use_container_width=True):
        del st.session_state["user"]
        st.rerun()

df = load_data()

if page == "Home":
    st.title("Used Car Price Estimation Dashboard")
    st.subheader("A simple tool to explore used-car market data")
    st.write(
        "This project demonstrates how car features can be used to estimate a "
        "reasonable second-hand car price. It includes account registration, "
        "login, a SQLite database, data visualizations and a demo estimator."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Cars in sample dataset", len(df))
    c2.metric("Average listed price", f"${df['price'].mean():,.0f}")
    c3.metric("Brands represented", df["brand"].nunique())
    st.info("Note: This assignment version uses sample data and a rule-based demo estimate. No machine-learning model has been trained.")
    st.dataframe(df.head(8), use_container_width=True)

elif page == "Dashboard":
    st.title("📊 Used Car Data Dashboard")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total cars", len(df))
        st.metric("Average price", f"${df['price'].mean():,.0f}")
    with col2:
        st.metric("Average mileage", f"{df['mileage_km'].mean():,.0f} km")
        st.metric("Average model year", f"{df['year'].mean():.0f}")

    st.subheader("Average price by brand")
    brand_prices = df.groupby("brand")["price"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots()
    brand_prices.plot(kind="bar", ax=ax)
    ax.set_ylabel("Average price ($)")
    ax.set_xlabel("Car brand")
    plt.xticks(rotation=30, ha="right")
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Price distribution")
    fig, ax = plt.subplots()
    ax.hist(df["price"], bins=10)
    ax.set_xlabel("Price ($)")
    ax.set_ylabel("Number of cars")
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Filter sample cars")
    brands = st.multiselect("Select brand", sorted(df["brand"].unique()), default=sorted(df["brand"].unique()))
    filtered = df[df["brand"].isin(brands)]
    st.dataframe(filtered, use_container_width=True)

elif page == "Price Estimation":
    st.title("💰 Demo Used Car Price Estimator")
    st.write("Enter the car details below to get a simulated estimate.")
    brands = sorted(df["brand"].unique())
    with st.form("estimate_form"):
        col1, col2 = st.columns(2)
        with col1:
            brand = st.selectbox("Car brand", brands)
            year = st.number_input("Model year", min_value=1995, max_value=2026, value=2018, step=1)
            mileage = st.number_input("Mileage (kilometres)", min_value=0, max_value=500000, value=60000, step=5000)
        with col2:
            fuel = st.selectbox("Fuel type", ["Petrol", "Diesel", "Hybrid", "Electric"])
            transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
        submitted = st.form_submit_button("Estimate Price")
    if submitted:
        # Transparent demo formula; this is not a trained ML model.
        brand_base = float(df[df["brand"] == brand]["price"].median())
        age = max(0, 2026 - int(year))
        estimated = brand_base * (1 - min(age * 0.045, 0.65)) * (1 - min(mileage / 500000 * 0.30, 0.30))
        if fuel in ["Hybrid", "Electric"]:
            estimated *= 1.08
        if transmission == "Automatic":
            estimated *= 1.04
        estimated = max(1200, estimated)
        st.success(f"Demo estimated price: **${estimated:,.0f}**")
        st.caption("This is a simulated educational estimate based on a simple formula, not a market valuation or machine-learning prediction.")

else:
    st.title("ℹ️ About This Project")
    st.write("""
    **Project:** Used Car Price Estimation Dashboard

    **Real-world problem:** People buying or selling a second-hand car may not know
    what price to expect.

    **Current assignment scope:** A Streamlit interface, login/signup, database
    connectivity, data visualizations and simulated output. Model training is
    intentionally not included at this stage.

    **Dataset:** A small illustrative CSV is included in the `data` folder.
    Replace it with a suitable public used-car dataset before conducting formal
    exploratory data analysis or future model training.
    """)
    st.write("**Tools:** Python, Streamlit, Pandas, Matplotlib and SQLite.")
