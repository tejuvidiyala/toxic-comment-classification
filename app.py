import streamlit as st
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np
from textblob import TextBlob
import matplotlib.pyplot as plt

# Load model and tokenizer once and cache
@st.cache_resource(show_spinner=True)
def load_model():
    tokenizer = AutoTokenizer.from_pretrained("unitary/toxic-bert")
    model = AutoModelForSequenceClassification.from_pretrained("unitary/toxic-bert")
    model.eval()
    return tokenizer, model

tokenizer, model = load_model()

TOXIC_LABELS = ['toxic', 'severe_toxic', 'obscene', 'threat', 'insult', 'identity_hate']
THRESHOLD = 0.3

def predict(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    logits = outputs.logits[0]
    probs = torch.sigmoid(logits).numpy()
    return probs

def sentiment_analysis(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "Positive 😊"
    elif polarity < -0.1:
        return "Negative 😠"
    else:
        return "Neutral 😐"


st.title("🧠 Toxic Comment Classification")


input_text = st.text_area("Enter comment here:", height=120)

if st.button("Analyze") and input_text.strip():
    with st.spinner("Analyzing comment..."):
        probs = predict(input_text)
        toxic_scores = {label: score for label, score in zip(TOXIC_LABELS, probs)}
        toxic_labels = {label: score for label, score in toxic_scores.items() if score > THRESHOLD}

        if toxic_labels:
            st.error("⚠️ Toxic content detected in the following categories:")
            for label, score in toxic_labels.items():
                st.write(f"**{label.replace('_', ' ').title()}** — Confidence: {score:.2f}")
        else:
            st.success("✅ The comment seems clean and respectful!")

        if toxic_labels:
            fig, ax = plt.subplots()
            ax.bar(toxic_labels.keys(), toxic_labels.values(), color='red')
            ax.set_ylim(0, 1)
            ax.set_ylabel("Confidence")
            ax.set_title("Toxicity Confidence Scores")
            st.pyplot(fig)

        sentiment = sentiment_analysis(input_text)
        st.markdown(f"### Sentiment Analysis: {sentiment}")
