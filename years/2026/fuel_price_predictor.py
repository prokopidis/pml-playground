# Γιώργο Μαμούδης Αλέξανδρος Ραφαήλ Τσιτίνης

import asyncio
import edge_tts
import streamlit as st
from llm import get_active_model, query_llm
from datetime import datetime,timedelta
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
TITLE = "Unleaded 95 Price predictor"

lpath = "https://raw.githubusercontent.com/iMEdD-Lab/fuel_prices_data/refs/heads/main/national/prices_of_petrol.csv"
df = pd.read_csv(lpath)
df = df.dropna().copy()
df['date'] = pd.to_datetime(df['date'], format='%d-%m-%y')
df = df.sort_values('date', ascending=True).reset_index(drop=True)
latest_date = df['date'].max().to_pydatetime()
latest_date_str = latest_date.strftime('%Y-%m-%d')
date_40d = latest_date - timedelta(40)
date_40d_str = date_40d.strftime('%Y-%m-%d')

df = df[df['date'] >= '2025-01-01'].reset_index(drop=True)

def test(day_to_test):
    start_date = day_to_test - timedelta(days=8)
    y_test_df = df[(df['date'] > start_date) & (df['date'] <= day_to_test)]['unleaded_95']
    n_days = len(y_test_df)
    preds = []
    for d in range(1, n_days + 1):
        temp = df[['date', 'unleaded_95']].copy()
        temp['u95_d']   = temp['unleaded_95'].shift(d)
        temp['u95_d_7'] = temp['unleaded_95'].shift(d + 7)
        temp = temp.dropna()

        train_k = temp[(temp['date'] <= start_date) & (temp['date'] >= start_date - timedelta(days=365))]
        model_k = LinearRegression()
        model_k.fit(train_k[['u95_d', 'u95_d_7']], train_k['unleaded_95'])

        x_k = pd.DataFrame([{
            'u95_d':   train_k['unleaded_95'].iloc[-1],
            'u95_d_7': train_k['unleaded_95'].iloc[-8]
        }])
        preds.append(float(model_k.predict(x_k)[0]))
    
    return preds,y_test_df
def train():

    d_trains = []
    for d in range(1, 9):

        temp = df[['date', 'unleaded_95']].copy()
        temp['u95_d']   = temp['unleaded_95'].shift(d)
        temp['u95_d_7'] = temp['unleaded_95'].shift(d + 7)
        temp = temp.dropna()
        train_k = temp[(temp['date'] <= latest_date) & (temp['date'] >= latest_date - timedelta(days=365))]
        model_k = LinearRegression()
        model_k.fit(train_k[['u95_d', 'u95_d_7']], train_k['unleaded_95'])
        d_trains.append(model_k)
    return d_trains

def predict(d_trains,day_to_predict):
    days_count = (day_to_predict - latest_date).days
    preds = []
    anchor_df = df[df['date'] <= latest_date]
    for index in range(days_count):
        model_k = d_trains[index]
        x_k = pd.DataFrame([{
            'u95_d':   anchor_df['unleaded_95'].iloc[-1],
            'u95_d_7': anchor_df['unleaded_95'].iloc[-8]
        }])
        preds.append(float(model_k.predict(x_k)[0]))

    return preds, days_count




def run(api_key: str, api_endpoint: str):
    st.header("Fuel Price Predictor")
    st.caption("Γιώργος Μαμούδης, Αλέξανδρος Τσιτίνης")
    st.write("Predicts unleaded 95 prices for the next 8 days.")
    
   
    mode = st.selectbox(
            "Task",
            ["Test", "Predict"],
        )


    if mode == "Predict":
        predict_date = st.date_input("Enter the date to predict",value=latest_date+timedelta(8),min_value=latest_date+timedelta(1),max_value=latest_date+timedelta(8))
        if st.button("Predict"):
            if not predict_date:
                st.warning("Please select a date first.")
                return
            d_trains = train()
            pd_predict_date = pd.Timestamp(predict_date)
            predictions,days_count = predict(d_trains,pd_predict_date)

            result = f'Predicted price = {predictions[-1]:.3f}'
            st.subheader("Result")
            st.markdown(result)
            fig, ax = plt.subplots(figsize=(10, 4.5))
            ax.plot(
                [i for i in range(days_count)],
                predictions,
                label='Predicted Price (€/L)',
                color='#1f77b4',
                linewidth=2.5,
                marker='o')
            ax.set_title("Unleaded 95 Price Trend (€/L)", fontsize=14, fontweight='bold')
            ax.set_ylabel("Price (€/L)")
            ax.grid(True, linestyle=':', alpha=0.6)
            ax.legend()
            plt.tight_layout()
            st.pyplot(fig)
    elif mode == "Test":
        test_date = st.date_input("Enter the date to test",value=latest_date,min_value='2026-01-01',max_value=latest_date)
        pd_test_date = pd.Timestamp(test_date)
        if st.button("Test"):
            if not test_date:
                    st.warning("Please select a date first.")
                    return
            preds, y_test = test(pd_test_date)
            mae2 = mean_absolute_error(y_test, preds)
            st.subheader("Result")
            st.markdown(f"Mean Absolute Error (MAE): €{mae2:.3f}, Actual Price = {y_test.iloc[-1]}, Predicted price = {(preds[-1]):.3f}")

            fig, ax3 = plt.subplots(figsize=(12, 7))

            ax3.plot(y_test.values, label='Actual Price', color='blue', linewidth=2)
            ax3.plot(preds, label='Predicted Price', color='orange', linestyle='--', linewidth=2)
            ax3.set_title('Actual vs. Predicted Fuel Prices')
            ax3.set_ylabel('Price')
            ax3.legend()
            ax3.grid(True, alpha=0.3)
            min_val = min(y_test.min(), min(preds))
            max_val = max(y_test.max(), max(preds))
            ax3.set_ylim(min_val-0.015,max_val+0.015)
            plt.tight_layout()
            st.pyplot(fig)