from sentiment_model import analyze_sentiment

tests = [
    ("Hôm nay tôi rất vui", "TÍCH CỰC"),
    ("Bộ phim này quá hay", "TÍCH CỰC"),
    ("Tôi yêu công việc hiện tại", "TÍCH CỰC"),
    ("Dịch vụ ở đây tệ kinh khủng", "TIÊU CỰC"),
    ("Món ăn này dở quá", "TIÊU CỰC"),
    ("Tôi cảm thấy thất vọng về sản phẩm", "TIÊU CỰC"),
    ("Thời tiết hôm nay bình thường", "TRUNG TÍNH"),
    ("Tôi chỉ đang xem thử thôi", "TRUNG TÍNH"),
    ("Giá cũng được, không rẻ không đắt", "TRUNG TÍNH"),
    ("Cuộc họp diễn ra như kế hoạch", "TRUNG TÍNH"),
]

correct = 0
for text, expected in tests:
    pred_vi, _, _ = analyze_sentiment(text)
    is_correct = pred_vi == expected
    correct += int(is_correct)
    print(f"Text: {text}")
    print(f"  Expected: {expected}, Predicted: {pred_vi}, Correct: {is_correct}")

acc = correct / len(tests)
print(f"Accuracy: {acc * 100:.1f}%")
