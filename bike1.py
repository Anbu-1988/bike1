import streamlit as st
import pandas as pd
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Car Buy & Sell",
    page_icon="🚗",
    layout="wide"
)

FILE = "cars.csv"

# -----------------------------
# Create CSV if it doesn't exist
# -----------------------------
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=[
        "ID",
        "Brand",
        "Model",
        "Year",
        "Fuel",
        "Transmission",
        "Kilometers",
        "Price",
        "Location",
        "Seller",
        "Phone",
        "Description"
    ])
    df.to_csv(FILE, index=False)

# Load data
cars = pd.read_csv(FILE)

# -----------------------------
# Header
# -----------------------------
st.title("🚗 Car Buy & Sell")
st.subheader("Buy your dream car or sell your car easily!")

# -----------------------------
# Sidebar
# -----------------------------
menu = st.sidebar.radio(
    "Menu",
    ["🏠 Home", "➕ Sell Your Car", "🔍 Find a Car"]
)

# =====================================================
# HOME
# =====================================================
if menu == "🏠 Home":

    st.header("Welcome to Car Buy & Sell")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Cars Available", len(cars))

    with col2:
        st.metric("Available Brands", cars["Brand"].nunique()
                  if len(cars) > 0 else 0)

    with col3:
        st.metric("Locations", cars["Location"].nunique()
                  if len(cars) > 0 else 0)

    st.markdown("---")

    st.write("### 🚘 Latest Cars")

    if len(cars) == 0:
        st.info("No cars listed yet. Go to 'Sell Your Car' to add a car.")
    else:
        for _, car in cars.tail(6).iterrows():

            with st.container(border=True):

                st.subheader(
                    f"🚗 {car['Brand']} {car['Model']} ({int(car['Year'])})"
                )

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.write(f"⛽ Fuel: {car['Fuel']}")
                    st.write(f"⚙️ Transmission: {car['Transmission']}")

                with col2:
                    st.write(f"🛣️ Kilometers: {car['Kilometers']} km")
                    st.write(f"📍 Location: {car['Location']}")

                with col3:
                    st.write(f"💰 Price: ₹{car['Price']:,.0f}")
                    st.write(f"📞 Seller: {car['Seller']}")

                st.write(car["Description"])

# =====================================================
# SELL YOUR CAR
# =====================================================
elif menu == "➕ Sell Your Car":

    st.header("🚘 Sell Your Car")

    with st.form("car_form"):

        col1, col2 = st.columns(2)

        with col1:
            brand = st.text_input("Car Brand")
            model = st.text_input("Car Model")
            year = st.number_input(
                "Manufacturing Year",
                min_value=1990,
                max_value=2026,
                value=2020
            )
            fuel = st.selectbox(
                "Fuel Type",
                ["Petrol", "Diesel", "Electric", "CNG", "Hybrid"]
            )
            transmission = st.selectbox(
                "Transmission",
                ["Manual", "Automatic"]
            )

        with col2:
            kilometers = st.number_input(
                "Kilometers Driven",
                min_value=0,
                value=30000
            )

            price = st.number_input(
                "Selling Price (₹)",
                min_value=10000,
                value=500000,
                step=10000
            )

            location = st.text_input("Location")
            seller = st.text_input("Seller Name")
            phone = st.text_input("Phone Number")

        description = st.text_area(
            "Car Description",
            placeholder="Example: Single owner, good condition..."
        )

        image = st.file_uploader(
            "Upload Car Image",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button(
            "🚀 Publish Car"
        )

    if submit:

        if not brand or not model or not location or not seller or not phone:
            st.error("Please fill all required fields.")

        else:

            new_id = len(cars) + 1

            new_car = pd.DataFrame([{
                "ID": new_id,
                "Brand": brand,
                "Model": model,
                "Year": year,
                "Fuel": fuel,
                "Transmission": transmission,
                "Kilometers": kilometers,
                "Price": price,
                "Location": location,
                "Seller": seller,
                "Phone": phone,
                "Description": description
            }])

            new_car.to_csv(
                FILE,
                mode="a",
                header=False,
                index=False
            )

            st.success(
                "🎉 Your car has been successfully listed!"
            )

            if image:
                st.image(
                    image,
                    caption=f"{brand} {model}",
                    width=400
                )

# =====================================================
# FIND A CAR
# =====================================================
elif menu == "🔍 Find a Car":

    st.header("🔍 Find Your Car")

    if len(cars) == 0:
        st.warning("No cars are currently available.")
        st.stop()

    col1, col2, col3 = st.columns(3)

    with col1:
        brands = ["All"] + sorted(
            cars["Brand"].dropna().unique().tolist()
        )

        selected_brand = st.selectbox(
            "Brand",
            brands
        )

    with col2:
        fuel_filter = st.selectbox(
            "Fuel",
            ["All", "Petrol", "Diesel", "Electric", "CNG", "Hybrid"]
        )

    with col3:
        max_price = st.number_input(
            "Maximum Price (₹)",
            min_value=10000,
            value=int(cars["Price"].max()),
            step=10000
        )

    # Filtering
    result = cars.copy()

    if selected_brand != "All":
        result = result[
            result["Brand"] == selected_brand
        ]

    if fuel_filter != "All":
        result = result[
            result["Fuel"] == fuel_filter
        ]

    result = result[
        result["Price"] <= max_price
    ]

    st.write(
        f"### 🚗 {len(result)} car(s) found"
    )

    # Display cars
    for _, car in result.iterrows():

        with st.container(border=True):

            st.subheader(
                f"🚘 {car['Brand']} {car['Model']}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.write(f"📅 Year: {int(car['Year'])}")
                st.write(
                    f"🛣️ {car['Kilometers']} km"
                )
                st.write(
                    f"⛽ {car['Fuel']}"
                )

            with col2:
                st.write(
                    f"⚙️ {car['Transmission']}"
                )
                st.write(
                    f"📍 {car['Location']}"
                )
                st.write(
                    f"👤 {car['Seller']}"
                )

            with col3:
                st.success(
                    f"₹{car['Price']:,.0f}"
                )

                st.write(
                    f"📞 {car['Phone']}"
                )

            st.write(
                f"*Description:* {car['Description']}"
            )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("🚗 Car Buy & Sell | Built with Python & Streamlit")
