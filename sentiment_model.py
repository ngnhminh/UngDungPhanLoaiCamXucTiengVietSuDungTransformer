from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

MODEL_NAME = "wonrax/phobert-base-vietnamese-sentiment"

_classifier = None 

def get_classifier():
    global _classifier
    if _classifier is None:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
        _classifier = pipeline(
            "sentiment-analysis",
            model=model,
            tokenizer=tokenizer,
            return_all_scores=False,
        )
    return _classifier

VI_LABELS = {
    "POS": "TÍCH CỰC",
    "NEG": "TIÊU CỰC",
    "NEU": "TRUNG TÍNH",
}

def analyze_sentiment(text: str):
    """
    Trả về (label_vi, label_raw, score_float)
    """
    clf = get_classifier()
    result = clf(text)[0]
    raw_label = result["label"]
    score = float(result["score"])
    label_vi = VI_LABELS.get(raw_label, raw_label)
    return label_vi, raw_label, score
