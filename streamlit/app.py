import os

import streamlit as st
import requests

st.set_page_config(layout="wide")
st.header("Pizza App Dashboard")

orders_api_url = os.environ.get("ORDERS_API_URL", "http://localhost:8080")

response = requests.get(f"{orders_api_url}/orders/overview2").json()
st.write(response)