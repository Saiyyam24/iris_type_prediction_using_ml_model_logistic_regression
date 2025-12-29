import streamlit as st
from model import find

st.title("Iris Flower Prediction")


with st.form("Iris catogorical form"):
    col1 = st.number_input("Enter sepal length size")
    col2 = st.number_input("Enter sepal width size")
    col3 = st.number_input("Enter petal length size")
    col4 = st.number_input("Enter petal width size")
    submit  = st.form_submit_button("Predict")

if submit:
    value = [[col1,col2,col3,col4]]
    result = find(value)
    if result == 0:
        st.write("setosa")
    elif result == 1:
        st.write("vericolor")
    else:
        st.write("virginica")

    
