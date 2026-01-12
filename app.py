import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import time

st.set_page_config(page_title="Z-score Fear & Greed", layout="centered")
st.title("📈 주식 시장 심리 분석기 (Z-score)")

def get_cnn_data():
    # 실제 크롬 브라우저와 거의 동일한 헤더 설정
    headers = {
        'authority': 'production.dataviz.cnn.io',
        'accept': '*/*',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'origin': 'https://www.cnn.com',
        'referer': 'https://www.cnn.com/',
    }
    url = "https://production.dataviz.cnn.io/index/feargreed/static/data"
    
    try:
