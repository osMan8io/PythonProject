import streamlit as st
from sqlalchemy import false

# data
menu = ["Espresso", "Cappuccino", "Latte", "Americano"] # list
availableSizes = ["Small", "Medium", "Large"] # list
add_ons = ["Milk", "Sugar", "Both", "None"]
prices = (3.0, 4.5, 5.0, 3.5) # tuple
order = {
    "coffee": None,
    "size": None,
    "milk": None,
    "sugar": None,
    "price": None,
} # dictionary




# order processing
def order_form():

    with st.form("order_form"):

        coffee = st.selectbox("Select Coffee", menu)
        size = st.radio("Select Size", availableSizes)

        price = prices[menu.index(coffee)]
        # valid input
        if size not in availableSizes:
            st.error("Invalid size")
        else:
            order["size"] = size

        if coffee not in menu:
            st.error("Invalid coffee")
        else:
            order["coffee"] = coffee

        # price calculation
        if size.lower() == "large":
            price += 1.0
            order["price"] = price
        elif size.lower() == "medium":
            price += 0.5
            order["price"] = price
        else:
            price += 0.0
            order["price"] = price

        milk = st.checkbox("Milk")
        if milk:
            price += 0.70
            order["milk"] = milk
        else:
            price += 0.0

        sugar = st.checkbox("Sugar")
        if sugar:
            price += 0.50
            order["sugar"] = sugar
        else:
            price += 0.0

        order["coffee"] = coffee
        order["size"] = size
        order["milk"] = milk
        order["sugar"] = sugar
        order["price"] = price

        submitted = st.form_submit_button("Submit")

    if submitted:
        st.success(f"Order submitted successfully: {order}")

order_form()

# voice order processing
def voice_order_form():

    with st.form("voice_order_form"):

        coffee = st.audio_input("Select Coffee")
        if coffee not in menu:
            st.error("Invalid coffee"
                     )
        size = st.audio_input("Select Size")
        if size not in availableSizes:
            st.error("Invalid size")

        add_on = st.audio_input("Add On")
        if add_on not in add_ons:
            st.error("Invalid add_on")

        price = prices[menu.index(coffee)]

        if size == "Large":
            price += 1.0
        elif size == "Medium":
            price += 0.5
        elif size == "Small":
            price += 0.0

        if add_on == "Milk":
            price += 0.70
        elif add_on == "Sugar":
            price += 0.50
        elif add_on == "Both":
            price += 1.20
        else:
            price += 0.0

        order["coffee"] = coffee
        order["size"] = size
        order["milk"] = add_on
        order["sugar"] = add_on
        order["price"] = price

        submitted = st.form_submit_button("Submit")

    if submitted:
        st.success(f"Order submitted successfully: {order}")

voice_order_form()


# GUI
st.set_page_config("Café Babahan")
st.title("Welcome to Babahan Café")
st.markdown("Babahan since 1998")

# sidebar creation
profile_button = st.sidebar.button("Profile")
order_button = st.sidebar.button("Order")
voice_order_button = st.sidebar.button("Voice Order")
last_orders_button = st.sidebar.button("Last Orders")

if "page" not in st.session_state:
    st.session_state.page = "home"

if order_button:
    st.session_state.page = "order"
    order_form()
if voice_order_button:
    st.session_state.page = "voice"
    voice_order_form()
if profile_button:
    st.session_state.page = "profile"
    order_form()
if last_orders_button:
    st.session_state.page = "last"
    order_form()
