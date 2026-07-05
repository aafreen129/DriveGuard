import streamlit as st

def show_status(status):

    if status=="ALERT":

        st.success("🟢 DRIVER ALERT")

    else:

        st.error("🔴 DRIVER DROWSY")