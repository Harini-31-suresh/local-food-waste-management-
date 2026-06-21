import plotly.express as px
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="Local Food Wastage Management System",
    layout="wide"
)

conn = sqlite3.connect("food_waste.db")

st.title("🍲 Local Food Wastage Management System")

menu = st.sidebar.selectbox(
    "Select Menu",
    [
         "Home",
         "Providers",
        "Receivers",
        "Food Listings",
        "Claims",
        "SQL Analysis",
        "Visualizations",
        "Provider Contacts",
        "Add Food"
    ]
)
if menu == "Home":

    st.header("Welcome")

    st.write("""
### Project Objective

The Local Food Wastage Management System helps reduce food waste by connecting:

- Food Providers
- NGOs
- Charitable Organizations
- Individuals in Need

### Features

✅ Provider Management

✅ Receiver Management

✅ Food Listings

✅ Claims Tracking

✅ SQL Analysis

✅ Interactive Visualizations

✅ Food Search & Filtering
""")

elif menu == "Providers":

    data = pd.read_sql(
        "SELECT * FROM providers",
        conn
    )

    st.dataframe(data)

elif menu == "Receivers":

    data = pd.read_sql(
        "SELECT * FROM receivers",
        conn
    )

    st.dataframe(data)

elif menu == "Food Listings":

    food = pd.read_sql(
        "SELECT * FROM food_listings",
        conn
    )

    st.header("Food Listings")

    city = st.selectbox(
        "City",
        sorted(food["Location"].unique())
    )

    food_type = st.selectbox(
        "Food Type",
        sorted(food["Food_Type"].unique())
    )

    filtered = food[
        (food["Location"] == city) &
        (food["Food_Type"] == food_type)
    ]

    st.dataframe(filtered)

elif menu == "Claims":

    data = pd.read_sql(
        "SELECT * FROM claims",
        conn
    )

    st.dataframe(data)
elif menu == "SQL Analysis":

    query = """
    SELECT Location,
           COUNT(*) AS Listings
    FROM food_listings
    GROUP BY Location
    ORDER BY Listings DESC
    """

    result = pd.read_sql(query, conn)

    st.dataframe(result)

elif menu == "Provider Contacts":

    contacts = pd.read_sql(
        "SELECT Name, City, Contact FROM providers",
        conn
    )

    st.dataframe(contacts)

elif menu == "Add Food":

    st.header("Add Food")

    food_name = st.text_input("Food Name")
    quantity = st.number_input("Quantity")

    if st.button("Add"):
        st.success("Food Added Successfully")
        
elif menu == "Visualizations":

    st.header("Project Visualizations")

    # Food Type Distribution
    food_type = pd.read_sql("""
    SELECT Food_Type,
           COUNT(*) AS Count
    FROM food_listings
    GROUP BY Food_Type
    """, conn)

    fig1 = px.pie(
        food_type,
        names="Food_Type",
        values="Count",
        title="Food Type Distribution"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Meal Type Distribution
    meal_type = pd.read_sql("""
    SELECT Meal_Type,
           COUNT(*) AS Count
    FROM food_listings
    GROUP BY Meal_Type
    """, conn)

    fig2 = px.bar(
        meal_type,
        x="Meal_Type",
        y="Count",
        title="Meal Type Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Claims Status
    status = pd.read_sql("""
    SELECT Status,
           COUNT(*) AS Count
    FROM claims
    GROUP BY Status
    """, conn)

    fig3 = px.pie(
        status,
        names="Status",
        values="Count",
        title="Claim Status Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

