import streamlit as st

from ui import apply_rtl

st.set_page_config(page_title="Cloud Data Analytics", page_icon="📊", layout="wide")
apply_rtl()

st.title("📊 Cloud Data Analytics")
st.caption("E-Commerce Data Analytics using Apache Spark on the Cloud")

dataset = st.session_state.get("dataset")

if dataset is None:
    st.info("لسا ما في ملف مرفوع. روحي على صفحة **Upload Dataset** من القائمة الجانبية.")
else:
    st.success(f"الملف الحالي: **{st.session_state['dataset_name']}**")
    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", f"{len(dataset):,}")
    col2.metric("Columns", dataset.shape[1])
    col3.metric("File size", st.session_state["dataset_size"])

st.divider()
st.subheader("صفحات التطبيق")
st.markdown(
    """
| الصفحة | الوظيفة | الحالة |
|---|---|---|
| Upload Dataset | رفع الملف وعرض معلومات أولية | ✅ جاهزة |
| Data Preparation | المقاييس الستة وتنظيف البيانات | ✅ جاهزة |
| Analytics | الخوارزميات الأربع وعرض النتائج | ✅ جاهزة |
| Job History | حالة المهام وسجلها | ✅ جاهزة |
| Performance | نتائج اختبارات الأداء | ✅ جاهزة |
"""
)
