import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.analysis import fetch_customers, build_report

st.set_page_config(page_title="Customer360", page_icon="📊", layout="wide")
st.title("📊 Customer360 – Churn & Revenue Risk Analytics")
st.caption("Portfolio practice project using generated sample telecom customer data.")

try:
    df = fetch_customers()
    summary, contract = build_report(df)
except Exception as exc:
    st.error(f"Could not load data from MySQL: {exc}")
    st.info("Check your .env credentials, start MySQL, then run the setup/load steps in README.md.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total customers", f"{summary['total_customers']:,}")
c2.metric("Churned customers", f"{summary['churned_customers']:,}")
c3.metric("Churn rate", f"{summary['churn_rate_pct']:.2f}%")
c4.metric("Monthly charges of churned customers", f"₹{summary['monthly_charges_of_churned_customers']:,.0f}")

st.subheader("Churn by contract type")
fig, ax = plt.subplots()
sns.barplot(data=contract, x="contract_type", y="churn_rate_pct", ax=ax)
ax.set_ylabel("Churn rate (%)")
ax.set_xlabel("Contract type")
ax.set_title("Contract-wise churn rate")
st.pyplot(fig)
plt.close(fig)

st.subheader("Customer churn distribution")
churn_counts = df["churn"].value_counts().rename_axis("churn").reset_index(name="customers")
st.bar_chart(churn_counts, x="churn", y="customers")

st.subheader("Customer records")
contract_filter = st.selectbox("Filter contract type", ["All"] + sorted(df["contract_type"].dropna().unique().tolist()))
view = df if contract_filter == "All" else df[df["contract_type"] == contract_filter]
st.dataframe(view, use_container_width=True)

st.subheader("Potential attention segment (rule-based, not a predictive model)")
attention = df[(df["contract_type"] == "Month-to-month") & (df["support_calls"] >= 5)]
st.write(f"{len(attention):,} customers meet the selected rule.")
st.dataframe(attention.head(100), use_container_width=True)
st.caption("This rule is an exploratory segment, not a validated churn prediction. Synthetic data patterns are not real-world evidence.")
