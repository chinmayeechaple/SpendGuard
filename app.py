import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="SpendGuard", layout="wide")

st.markdown("""
<style>
.big-font {
    font-size:22px !important;
    font-weight:600;
}
</style>
""", unsafe_allow_html=True)

st.title("💸 SpendGuard - Subscription & Micro-Spending Intelligence")
st.markdown('<p class="big-font">Transforming Transaction Data into Behavioral Financial Intelligence</p>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload Bank Statement CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Transaction Preview")
        st.dataframe(df)

    # Recurring Detection
    subscription = df.groupby("Description")["Amount"].agg(["count", "mean"])
    recurring = subscription[subscription["count"] >= 2]

    with col2:
        st.subheader("🔁 Recurring Subscriptions")
        if not recurring.empty:
            st.dataframe(recurring)
        else:
            st.write("No recurring subscriptions detected.")

    # Micro Spending
    st.subheader("🧾 Micro-Spending Analysis")

    micro = df[df["Amount"] < 300]
    monthly_micro = micro["Amount"].sum()
    annual_loss = monthly_micro * 12

    col3, col4 = st.columns(2)

    with col3:
        st.metric("Monthly Micro-Spending", f"₹ {monthly_micro}")

    with col4:
        st.metric("Projected Annual Loss", f"₹ {annual_loss}")

    # Chart Section
    st.subheader("📊 Spending Distribution")

    spending_summary = df.groupby("Description")["Amount"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(8,4))
    spending_summary.plot(kind="bar", ax=ax, color="#4CAF50")

    ax.set_ylabel("Total Spending (₹)")
    ax.set_xlabel("Category")
    ax.set_title("Category-wise Spending")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    # AI Insight
    st.subheader("🤖 AI Financial Insight Engine")

    if annual_loss > 5000:
        st.success(f"Behavioral Pattern Detected: You are spending ₹{annual_loss} annually on low-visibility recurring expenses.")

        future_value = annual_loss * ((1.12**10 - 1) / 0.12)

        st.info(f"If invested at 12% CAGR, this could grow to approximately ₹{int(future_value)} in 10 years.")

        st.warning("Recommendation: Review recurring subscriptions and consolidate digital services.")
    else:
        st.success("Spending behavior is optimized. Continue disciplined monitoring.")

    # What-If Simulation
    st.subheader("🔮 What-If Savings Simulator")

    cut_amount = st.slider("How much monthly expense will you reduce?", 0, 2000, 100)
    st.write(f"💵 Annual Savings: ₹ {cut_amount * 12}")
