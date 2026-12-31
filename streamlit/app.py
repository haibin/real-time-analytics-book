import os

import streamlit as st
import requests

st.set_page_config(layout="wide")
st.header("Pizza App Dashboard")

orders_api_url = os.environ.get("ORDERS_API_URL", "http://localhost:8080")

response = requests.get(f"{orders_api_url}/orders/overview2").json()
st.write(response)

current = response["currentTimePeriod"]
prev = response["previousTimePeriod"]

metric1, metric2, metric3 = st.columns(3)

metric1.metric(
    label="# of Orders",
    value="{:,}".format(current["orders"]),
    delta="{:,}".format(int(current["orders"] - prev["orders"]))
)

metric2.metric(
    label="Revenue in",
    value="{:,}".format(current["totalPrice"]),
    delta="{:,}".format(int(current["totalPrice"] - prev["totalPrice"]))
)

ave_order_value_1min = current["totalPrice"] / int(current["orders"])
ave_order_value_1min_2min = (prev["totalPrice"] / int(prev["orders"]))

metric3.metric(
    label="Average order value",
    value="{:,.2f}".format(ave_order_value_1min),
    delta="{:,.2f}".format(ave_order_value_1min - ave_order_value_1min_2min) 
)