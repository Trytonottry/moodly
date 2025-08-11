from transformers import pipeline
import logging

# Загружаем предобученную модель для анализа тональности
classifier = pipeline("sentiment-analysis", model="cardiffnlp/twitter-roberta-base-sentiment-latest")

def analyze_sentiment(text: str) -> dict:
    try:
        result = classifier(text)[0]
        label = result['label']
        score = result['score']
        return {
            "sentiment": "positive" if label == "LABEL_2" else "negative" if label == "LABEL_0" else "neutral",
            "confidence": score
        }
    except Exception as e:
        logging.error(f"Ошибка NLP: {e}")
        return {"sentiment": "neutral", "confidence": 0.0}