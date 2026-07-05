import streamlit as st
from streamlit_autorefresh import st_autorefresh
from modules.camera import get_frame
from modules.prediction import predict_driver
from modules.ui import show_status
from modules.utils import get_time

st.set_page_config(
    page_title="Driver Drowsiness Detection",
    page_icon="🚗",
    layout="wide"
)

st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

div[data-testid="stMetric"]{
    background-color:#1E1E1E;
    border-radius:15px;
    padding:20px;
    border:1px solid #444;
}

</style>
""", unsafe_allow_html=True)



st.sidebar.title("🚗 DriverGuard AI")

st.sidebar.markdown("---")

st.sidebar.success("🟢 Camera Connected")

st.sidebar.info("🤖 AI Model Ready")

st.sidebar.write("Version 1.0")

st.sidebar.markdown("---")


status,fatigue,confidence,recommendation = predict_driver()

frame = get_frame()

st.title("🚗 Driver Drowsiness Detection System")

st.caption("Real Time Driver Monitoring Dashboard")

st.subheader("🕒 Current Time")

st.write(get_time())

st.divider()

left,right = st.columns([2,1])

with left:

    if frame is not None:

        st.image(
    frame,
    caption="📷 Live Driver Camera",
    use_container_width=True
)

with right:

 show_status(status)

st.metric(
    label="😴 Fatigue Score",
    value=f"{fatigue}%"
)

st.metric(
    label="🎯 Prediction Confidence",
    value=f"{confidence}%"
)
st.progress(fatigue/100)

st.subheader("💡 Recommendation")

st.warning(recommendation)

st.divider()

st.markdown("---")

st.success("✅ DriverGuard AI Running Successfully")
