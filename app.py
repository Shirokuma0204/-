import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

st.title("💰 未来の年収予測AI")
st.write("今の勉強時間から、将来の年収を予測します！")

# 入力フォーム
input_temp = st.number_input("今の勉強時間（時間）", min_value=0, max_value=24, value=10)
# AI学習
temps = np.array([[1], [3], [5], [10]])
sales = np.array([300, 400, 600, 1000])
model = LinearRegression()
model.fit(temps, sales)

# 予測ボタン
if st.button("年収を予測する"):
    prediction = model.predict([[input_temp]])
    st.success(f"あなたの将来の年収は... {prediction[0]:.0f} 万円になりそうです！")