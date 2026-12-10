# Γιώργος Μαμούδης, Αλέξανδρος Ραφαήλ Τσιτίνης

from datetime import timedelta
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

TITLE = "Unleaded 95 Price predictor"

DATA_URL = "https://raw.githubusercontent.com/iMEdD-Lab/fuel_prices_data/refs/heads/main/national/prices_of_petrol.csv"


@st.cache_data(ttl=3600, show_spinner=False)
def load_fuel_data():
    """Fetch and preprocess national unleaded 95 fuel price data."""
    df = pd.read_csv(DATA_URL).dropna().copy()
    df["date"] = pd.to_datetime(df["date"], format="%d-%m-%y")
    df = df.sort_values("date", ascending=True).reset_index(drop=True)
    latest_date = df["date"].max().to_pydatetime()
    df = df[df["date"] >= "2025-01-01"].reset_index(drop=True)
    return df, latest_date


def fit_ols(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Fit linear regression with intercept using NumPy."""
    X_design = np.column_stack([X, np.ones(len(X))])
    coeffs, _, _, _ = np.linalg.lstsq(X_design, y, rcond=None)
    return coeffs


def predict_ols(coeffs: np.ndarray, x: np.ndarray) -> float:
    return float(np.dot(x, coeffs[:-1]) + coeffs[-1])


def test(df: pd.DataFrame, day_to_test):
    start_date = day_to_test - timedelta(days=8)
    y_test_df = df[(df["date"] > start_date) & (df["date"] <= day_to_test)]["unleaded_95"]
    n_days = len(y_test_df)
    preds = []
    for d in range(1, n_days + 1):
        temp = df[["date", "unleaded_95"]].copy()
        temp["u95_d"] = temp["unleaded_95"].shift(d)
        temp["u95_d_7"] = temp["unleaded_95"].shift(d + 7)
        temp = temp.dropna()

        train_k = temp[
            (temp["date"] <= start_date)
            & (temp["date"] >= start_date - timedelta(days=365))
        ]
        coeffs = fit_ols(
            train_k[["u95_d", "u95_d_7"]].to_numpy(),
            train_k["unleaded_95"].to_numpy(),
        )

        x_k = np.array([train_k["unleaded_95"].iloc[-1], train_k["unleaded_95"].iloc[-8]])
        preds.append(predict_ols(coeffs, x_k))

    return preds, y_test_df


def train(df: pd.DataFrame, latest_date):
    d_trains = []
    for d in range(1, 9):
        temp = df[["date", "unleaded_95"]].copy()
        temp["u95_d"] = temp["unleaded_95"].shift(d)
        temp["u95_d_7"] = temp["unleaded_95"].shift(d + 7)
        temp = temp.dropna()
        train_k = temp[
            (temp["date"] <= latest_date)
            & (temp["date"] >= latest_date - timedelta(days=365))
        ]
        coeffs = fit_ols(
            train_k[["u95_d", "u95_d_7"]].to_numpy(),
            train_k["unleaded_95"].to_numpy(),
        )
        d_trains.append(coeffs)
    return d_trains


def predict(df: pd.DataFrame, latest_date, d_trains, day_to_predict):
    days_count = (day_to_predict - latest_date).days
    preds = []
    anchor_df = df[df["date"] <= latest_date]
    x_k = np.array([anchor_df["unleaded_95"].iloc[-1], anchor_df["unleaded_95"].iloc[-8]])
    for index in range(days_count):
        preds.append(predict_ols(d_trains[index], x_k))

    return preds, days_count


def run(api_key: str, api_endpoint: str):
    st.header("Fuel Price Predictor")
    st.caption("Γιώργος Μαμούδης, Αλέξανδρος Τσιτίνης")
    st.write("Predicts unleaded 95 prices for the next 8 days.")

    with st.spinner("Loading fuel price dataset..."):
        df, latest_date = load_fuel_data()

    mode = st.selectbox("Task", ["Test", "Predict"])

    if mode == "Predict":
        predict_date = st.date_input(
            "Enter the date to predict",
            value=latest_date + timedelta(8),
            min_value=latest_date + timedelta(1),
            max_value=latest_date + timedelta(8),
        )
        if st.button("Predict"):
            if not predict_date:
                st.warning("Please select a date first.")
                return
            d_trains = train(df, latest_date)
            pd_predict_date = pd.Timestamp(predict_date)
            predictions, days_count = predict(df, latest_date, d_trains, pd_predict_date)

            st.subheader("Result")
            st.markdown(f"Predicted price = {predictions[-1]:.3f}")
            fig, ax = plt.subplots(figsize=(10, 4.5))
            ax.plot(
                list(range(days_count)),
                predictions,
                label="Predicted Price (€/L)",
                color="#1f77b4",
                linewidth=2.5,
                marker="o",
            )
            ax.set_title("Unleaded 95 Price Trend (€/L)", fontsize=14, fontweight="bold")
            ax.set_ylabel("Price (€/L)")
            ax.grid(True, linestyle=":", alpha=0.6)
            ax.legend()
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    elif mode == "Test":
        test_date = st.date_input(
            "Enter the date to test",
            value=latest_date,
            min_value="2026-01-01",
            max_value=latest_date,
        )
        pd_test_date = pd.Timestamp(test_date)
        if st.button("Test"):
            if not test_date:
                st.warning("Please select a date first.")
                return
            preds, y_test = test(df, pd_test_date)
            mae2 = float(np.mean(np.abs(y_test.to_numpy() - np.array(preds))))
            st.subheader("Result")
            st.markdown(
                f"Mean Absolute Error (MAE): €{mae2:.3f}, Actual Price = {y_test.iloc[-1]}, Predicted price = {preds[-1]:.3f}"
            )

            fig, ax3 = plt.subplots(figsize=(12, 7))
            ax3.plot(y_test.values, label="Actual Price", color="blue", linewidth=2)
            ax3.plot(preds, label="Predicted Price", color="orange", linestyle="--", linewidth=2)
            ax3.set_title("Actual vs. Predicted Fuel Prices")
            ax3.set_ylabel("Price")
            ax3.legend()
            ax3.grid(True, alpha=0.3)
            min_val = min(y_test.min(), min(preds))
            max_val = max(y_test.max(), max(preds))
            ax3.set_ylim(min_val - 0.015, max_val + 0.015)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
