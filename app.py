import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)

# Page Title
st.title("📈 Real-Time Stock Market Dashboard")
st.caption("Built using Python, Streamlit, Plotly and Yahoo Finance API")

# Date & Time
current_time = datetime.now().strftime("%d %B %Y, %I:%M %p")
st.write(f"🕒 Last Updated: {current_time}")

# User Input
st.sidebar.title("Dashboard Settings")

stock_symbol = st.sidebar.text_input(
    "Enter Stock Symbol",
    "AAPL"
)

# Get Stock Data
stock = yf.Ticker(stock_symbol)
info = stock.info

company_name = info.get("longName", stock_symbol)
sector = info.get("sector", "N/A")
industry = info.get("industry", "N/A")
country = info.get("country", "N/A")
website = info.get("website", "N/A")

st.header(company_name)
st.write(f"**Sector:** {sector}")
st.write(f"**Industry:** {industry}")
st.write(f"**Country:** {country}")
st.write(f"**Website:** {website}")

# Select Time Period
period = st.sidebar.selectbox(
    "Select Time Period",
    ["5d", "1mo", "3mo", "6mo", "1y"]
)
if st.sidebar.button("🔄 Reset Dashboard"):
    st.rerun()

# Download Data
data = stock.history(period=period)
data["Moving Average"] = data["Close"].rolling(window=5).mean()

if not data.empty:

    latest = data.iloc[-1]

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Current Price", f"${latest['Close']:.2f}")
    col2.metric("Open", f"${latest['Open']:.2f}")
    col3.metric("High", f"${latest['High']:.2f}")
    col4.metric("Low", f"${latest['Low']:.2f}")
    col5.metric("Volume", f"{int(latest['Volume']):,}")

    st.subheader("📊 Closing Price Chart")

    fig = go.Figure()

    fig.add_trace(
    go.Scatter(
        x=data.index,
        y=data["Close"],
        mode="lines+markers",
        name="Close Price"
    )
)

    fig.add_trace(
    go.Scatter(
        x=data.index,
        y=data["Moving Average"],
        mode="lines",
        name="5-Day Moving Average"
    )
)

    fig.update_layout(
    title=f"{company_name} Stock Price",
    xaxis_title="Date",
    yaxis_title="Price ($)",
    template="plotly_dark",
    hovermode="x unified",
    height=500
)

    st.plotly_chart(fig, use_container_width=True)

    period_names = {
    "5d": "Last 5 Days",
    "1mo": "Last 1 Month",
    "3mo": "Last 3 Months",
    "6mo": "Last 6 Months",
    "1y": "Last 1 Year"
}

    st.subheader(f"📋 {period_names[period]} Stock Data") 
    st.dataframe(data)
    csv = data.to_csv().encode("utf-8")

    st.download_button(
        label="📥 Download Stock Data",
        data=csv,
        file_name=f"{stock_symbol}_stock_data.csv",
        mime="text/csv",
    )

else:
    st.error("❌ Invalid Stock Symbol!")

# ---------------------------------
# Footer
# ---------------------------------

st.markdown("---")

st.markdown(
    """
    <div style='text-align: center; color: red;'>
        <h4>📈 Stock Market Dashboard</h4>
        <p>Developed by Krishna Maheshwari</p>
        <p>July 2026</p>
    </div>
    """,
    unsafe_allow_html=True
)