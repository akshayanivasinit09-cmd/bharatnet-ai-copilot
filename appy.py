import matplotlib.pyplot as plt
import plotly.express as px
import streamlit as st
import pandas as pd
st.set_page_config(
    page_title="BharatNet AI Copilot",
    page_icon="🚀",
    layout="wide"
)
st.title("🌐 BharatNet AI Copilot")
st.markdown("### Intelligent Network Monitoring & Analysis System")
st.sidebar.title("⚙️ Navigation")

page = st.sidebar.radio(
    "Select Section",
    ["Dashboard", "AI Insights", "Reports"]
)



st.title("🚀 BharatNet AI Copilot")

st.subheader("Smart India Hackathon 2026")
question = st.text_input("Ask a Question", key="question_input")


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Network Health", "95%")

with col2:
    st.metric("Active Devices", "120")

with col3:
    st.metric("Risk Score", "12%")

st.divider()

st.header("📊 Network Monitoring Dashboard")

st.success("All Systems Running Normally")

st.line_chart([10,20,15,25,30,28,35])

st.header("🤖 AI Copilot")

question = st.text_input("Ask a Question")



uploaded_file = st.file_uploader("Upload Network Dataset", type=["csv"])
uploaded_file = st.file_uploader(
    "Upload Network Dataset",
    type=["csv"],
    key="network_csv"
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Uploaded Dataset")
    st.dataframe(df)
    st.subheader("📈 Data Visualization")

    fig, ax = plt.subplots()
    df.plot(ax=ax)
    st.pyplot(fig)
    st.subheader("🤖 AI Insights")

    avg_latency = df["Latency"].mean()
    avg_packetloss = df["PacketLoss"].mean()
    avg_bandwidth = df["Bandwidth"].mean()
    if question:
        q = question.lower()

        if "latency" in q:
            st.success(f"Average Latency = {df['Latency'].mean():.2f}")

        elif "packet" in q:
            st.success(f"Average Packet Loss = {df['PacketLoss'].mean():.2f}")

        elif "bandwidth" in q:
            st.success(f"Average Bandwidth = {df['Bandwidth'].mean():.2f}")

        elif "health" in q:
            st.success("Network is Healthy")

        else:
            st.warning("Question not recognized")
    
    st.subheader("📊 Dataset Summary")

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.write("Column Names:")
    st.write(df.columns.tolist())

    st.subheader("📈 Statistical Summary")
    st.dataframe(df.describe())
    import matplotlib.pyplot as plt
    avg_latency = df["Latency"].mean()
    avg_packetloss = df["PacketLoss"].mean()
    avg_bandwidth = df["Bandwidth"].mean()

    score = 100

    col1, col2, col3 = st.columns(3)

    col1.metric("Latency", f"{avg_latency:.2f} ms")
    col2.metric("Packet Loss", f"{avg_packetloss:.2f} %")
    col3.metric("Bandwidth", f"{avg_bandwidth:.2f} Mbps")
    score = 100

    if avg_latency > 25:
        score -= 20

    if avg_packetloss > 2:
        score -= 30

    if avg_bandwidth < 50:
        score -= 20
    st.metric("Health Score", f"{score}/100")            
    st.subheader("🥧 Network Health Distribution")

    health_data = {
        "Status": ["Healthy", "Risk"],
        "Value": [score, 100-score]
    }

    fig = px.pie(
        names=health_data["Status"],
        values=health_data["Value"],
        title="Network Health Overview"
    )

    st.plotly_chart(fig)
    if avg_latency > 25:
        st.warning("High Latency detected. Network response may be slow.")
    else:
        st.success("Latency is within acceptable range.")

    if avg_packetloss > 1.5:
        st.warning("Packet Loss is high. Check network stability.")
    else:
        st.success("Packet Loss is normal.")

    if avg_bandwidth < 85:
        st.warning("Bandwidth is low. Consider upgrading capacity.")
    else:
        st.success("Bandwidth is sufficient.")
    st.subheader("💡 Recommendations")
    st.subheader("📊 Network Health Score")

    score = 100
    avg_latency = df["Latency"].mean()
    avg_packetloss = df["PacketLoss"].mean()
    avg_bandwidth = df["Bandwidth"].mean()
    score -= avg_latency * 0.5
    score -= avg_packetloss * 10

    score = max(0, min(100, score))

    st.metric("Health Score", f"{score:.0f}/100")
    if score >= 80:
        st.success("🟢 Excellent Network")
    elif score >= 60:
        st.warning("🟡 Moderate Network")
    else:
        st.error("🔴 Poor Network")


    if avg_latency > 25:
        st.write("🔹 Reduce network congestion")
    else:
        st.write("✅ Latency is under control")

    if avg_packetloss > 2:
        st.write("🔹 Check router and cable connections")
    else:
        st.write("✅ Packet loss is acceptable")

    if avg_bandwidth < 50:
        st.write("🔹 Consider upgrading bandwidth")
    else:
        st.write("✅ Bandwidth is sufficient")
        st.subheader("📥 Download Report")

    report = f"""
    Network Health Report
    st.subheader("🔮 Future Prediction")

    if avg_latency > 25:
        st.warning("Network may face congestion in the future.")
    else:
        st.success("No immediate risk predicted.")

    if avg_packetloss > 2:
        st.warning("Packet loss may increase if not addressed.")
    else:
        st.success("Packet loss is expected to remain stable.")
    Average Latency: {avg_latency:.2f} ms
    Average Packet Loss: {avg_packetloss:.2f} %
    Average Bandwidth: {avg_bandwidth:.2f} Mbps
    """

    st.download_button(
        label="📄 Download Network Report",
        data=report,
        file_name="network_report.txt",
        mime="text/plain"
    )
    avg_latency = df["Latency"].mean()
    avg_packetloss = df["PacketLoss"].mean()
    avg_bandwidth = df["Bandwidth"].mean()

    if avg_latency < 50 and avg_packetloss < 2:
        st.success("✅ Network is Healthy")
    else:
        st.error("❌ Network Performance Issue Detected")

    st.write(f"Average Latency: {avg_latency:.2f} ms")
    st.write(f"Average Packet Loss: {avg_packetloss:.2f} %")
    st.write(f"Average Bandwidth: {avg_bandwidth:.2f} Mbps")

if question:

    q = question.lower()

    if "latency" in q:
        st.success(f"Average Latency = {df['Latency'].mean():.2f}")

    elif "packet" in q:
        st.success(f"Average Packet Loss = {df['PacketLoss'].mean():.2f}")

    elif "bandwidth" in q:
        st.success(f"Average Bandwidth = {df['Bandwidth'].mean():.2f}")

    elif "health" in q:
        st.success("Network is Healthy")

    else:
        st.warning("Question not recognized")
    
