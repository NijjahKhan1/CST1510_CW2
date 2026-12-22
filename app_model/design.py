import streamlit as st

def apply_design():
    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(135deg, #fce7f3, #e9d5ff, #dbeafe);
        color: #21182f;
    }

    h1, h2, h3 {
        color: #581c87 !important;
    }

    p, label {
        color: #21182f !important;
    }

    [data-testid="stHeader"] {
        background-color: #fce7f3;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #e9d5ff, #dbeafe);
    }

    [data-testid="stSidebar"] span {
        color: #21182f !important;
    }

    [data-testid="stWidgetLabel"] p {
        color: #21182f !important;
    }

   [data-testid="stAlertContainer"][role="status"]  {
    background-color: #db2777 !important;
    color: white !important;
    border-radius: 12px;
    }

    [data-testid="stAlertContainer"][role="status"]  p {
    color: white !important;
    }

    [data-testid="stForm"] {
        background-color: #fff5fc;
        border: 2px solid #d8b4fe;
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 5px 20px #d8b4fe;
    }

    input {
        background-color: white !important;
        color: #21182f !important;
    }

    .stFormSubmitButton button,
    .stButton button {
        background-color: #9333ea;
        color: white;
        border-radius: 12px;
        transition: 0.3s;
    }

    .stFormSubmitButton button p,
    .stButton button p {
        color: white !important;
    }

    .stFormSubmitButton button:hover,
    .stButton button:hover {
        background-color: #ec4899;
        color: white;
    }

    [data-testid="stMetric"] {
        background-color: #ffffff;
        border: 2px solid #c4b5fd;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 5px 15px #d8b4fe;
    }

    [data-testid="stMetricValue"] {
        color: #581c87 !important;
    }

    [data-testid="stDataFrame"] {
    background-color: #ffffff;
    border: 2px solid #c084fc;
    border-radius: 15px;
    padding: 10px;
    box-shadow: 0 5px 20px #d8b4fe;
    overflow: hidden;
    }

    .stTabs [role="tab"] {
        background-color: #e9d5ff;
        border-radius: 10px;
        padding: 10px 20px;
    }

    .stTabs [role="tab"] p {
        color: #581c87 !important;
    }

    .stTabs [aria-selected="true"] {
        background-color: #f9a8d4;
    }

    </style>
    """, unsafe_allow_html=True)