import streamlit as st
import requests

st.title("Mushroom Classifier")

st.write("This app predicts whether a mushroom is edible or poisonous based on its characteristics.")

# Define the input fields for the mushroom characteristics
odor = st.selectbox("Odor", ['n', 'f', 'y', 'l', 'c', 'a', 's', 'p', 'm'])
gillsize = st.selectbox("Gill Size", ['b', 'n'])
stalk_surface_below_ring = st.selectbox("Stalk Surface Below Ring", ['s', 'k', 'f', 'y'])
stalk_surface_above_ring = st.selectbox("Stalk Surface Above Ring", ['s', 'k', 'f', 'y'])

if st.button("Predict"):
    # Prepare the input data for the API request
    params = {
        "odor": odor,
        "gillsize": gillsize,
        "stalksurfacebelowring": stalk_surface_below_ring,
        "stalksurfaceabovering": stalk_surface_above_ring
    }

    URL = 'https://mush-detector-2263-459825881583.europe-west1.run.app/predict'

    # Send a get Request
    response = requests.get(URL, params=params)

    if response.status_code == 200:
        prediction = response.json().get("prediction")
        st.write(f"{prediction}")
    else:
        st.write("Error in prediction. Please try again.")
