import streamlit as st

from sentiment_model import analyze_sentiment
from database import init_db, save_sentiment, get_recent

# Khởi tạo DB khi app khởi động
init_db()

st.set_page_config(page_title="Trợ lý phân loại cảm xúc tiếng Việt", layout="centered")

st.title("Trợ lý phân loại cảm xúc tiếng Việt")
st.write("Nhập một câu tiếng Việt để phân loại: TÍCH CỰC / TRUNG TÍNH / TIÊU CỰC.")

# Ô nhập văn bản
text = st.text_area("Nhập câu:", height=100, placeholder="VD: Hôm nay tôi rất vui")

col1, col2 = st.columns(2)
with col1:
    classify_btn = st.button("Phân loại cảm xúc")
with col2:
    clear_btn = st.button("Xóa")

if clear_btn:
    st.experimental_rerun()

if classify_btn:
    if not text or len(text.strip()) < 5:
        st.error("Câu quá ngắn! Vui lòng nhập ít nhất 5 ký tự.")
    else:
        with st.spinner("Đang phân tích..."):
            label_vi, label_raw, score = analyze_sentiment(text.strip())

        st.success(f"Kết quả: {label_vi} (độ tin cậy: {score:.2f})")
        # lưu lịch sử
        save_sentiment(text.strip(), label_vi, score)

st.subheader("Lịch sử phân loại gần đây")
rows = get_recent(limit=50)
if rows:
    # rows: (text, sentiment, score, created_at)
    for text_i, sent_i, score_i, ts in rows:
        st.write(f"- [{ts}] **{sent_i}** ({score_i:.2f}): {text_i}")
else:
    st.info("Chưa có bản ghi nào.")
