'''import streamlit as st
from model import predict_price

st.title(" House Price Prediction")

area = st.number_input("Enter area (sq ft)", min_value=1000, max_value=5000)

if st.button("Predict Price"):
    price = predict_price(area)
    st.success(f"Estimated Price: ₹ {price:.2f}")

#placement model
    import streamlit as st
from model import predict_price, predict_placement

st.title("ML Prediction App")

# Select option
option = st.selectbox("Choose Prediction Type", 
                      ["House Price", "Placement"])

# HOUSE PRICE
if option == "House Price":
    st.header(" House Price Prediction")
    area = st.number_input("Enter area (sq ft)", 1000, 5000)

    if st.button("Predict Price"):
        price = predict_price(area)
        st.success(f"Estimated Price: ₹ {price:.2f}")

# PLACEMENT
elif option == "Placement":
    st.header(" Placement Prediction")
    cgpa = st.number_input("Enter CGPA", 0.0, 10.0)

    if st.button("Predict Placement"):
        result = predict_placement(cgpa)
        st.success(result)'''

#new
import streamlit as st
from model import predict_price, predict_placement

st.title("ML Prediction App")

option = st.selectbox("Select Prediction", ["House Price", "Placement"])

if option == "House Price":
    area = st.number_input("Enter area", 1000, 5000)
    if st.button("Predict Price"):
        st.write(predict_price(area))

elif option == "Placement":
    cgpa = st.number_input("Enter CGPA", 0.0, 10.0)
    if st.button("Predict Placement"):
        st.write(predict_placement(cgpa))