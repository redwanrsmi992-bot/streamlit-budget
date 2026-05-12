import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="لوحة الموازنة", page_icon="📊", layout="wide")

# كلمة المرور المباشرة
CORRECT_PASSWORD = "123456"

# حالة تسجيل الدخول
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center;'>🔐 لوحة الموازنة</h1>", unsafe_allow_html=True)
    password = st.text_input("كلمة المرور", type="password")
    if st.button("دخول"):
        if password == CORRECT_PASSWORD:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ كلمة المرور خاطئة")
    st.stop()

# الواجهة الرئيسية
st.title("📊 تحليل الموازنة العامة")
uploaded_file = st.file_uploader("رفع ملف Excel", type=['xlsx', 'xls'])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    st.subheader("📋 معاينة البيانات")
    st.dataframe(df.head(10))
    st.success(f"✅ تم رفع الملف بنجاح - {len(df)} صف و {len(df.columns)} عمود")