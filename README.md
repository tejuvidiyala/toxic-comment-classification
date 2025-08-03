# toxic-comment-classification
Toxic Comment Classification is a machine learning project designed to detect and classify online comments as toxic or non-toxic. Toxicity includes forms of abusive, rude, disrespectful, or hateful language that can lead to online harassment or negative discourse. 


The project uses the Jigsaw Toxic Comment Classification Challenge dataset from Kaggle.
It contains over 150,000 Wikipedia comments labeled for the following categories:
toxic
severe_toxic
obscene
threat
insult
identity_hate
Each comment may have multiple labels, allowing for multi-label classification.

Objective
The primary goal is to build an automated classifier that can:
Detect toxic language in user-generated text
Classify types of toxicity (optional: insult, threat, obscene, etc.)
Provide a user-friendly interface for real-time input and predictions

Tech Stack:
Python
Scikit-learn for model training
TextBlob for sentiment analysis
Streamlit for frontend UI
Flask (if backend is separate)
Joblib for model persistence

Features
✅ Classify comments as toxic or non-toxic
📈 Supports multiple ML models (Logistic Regression, SVM, Naive Bayes)
💬 Real-time input via a web interface (Streamlit)
💡 Optional: Sentiment analysis and SHAP explainability
🧼 Preprocessing pipeline for cleaning text (stopwords, punctuation, etc.)


🧠 Techniques Used
Text preprocessing: Lowercasing, punctuation removal, stopwords removal, lemmatization
Feature extraction: TF-IDF vectorization
Machine learning models:
Logistic Regression
Multinomial Naive Bayes
Support Vector Machine (SVC)
Decision Tree
Model evaluation: Accuracy, precision, recall, F1-score, confusion matrix
Sentiment analysis: Using TextBlob for positive/negative sentiment
Explainability (optional): SHAP to show feature importance

for output  
.\mynv\Scripts\activate
streamlit run app.py

for precision recall and all
python train_model.py

project/
├── app.py                       # Streamlit web app
├── train_model.py               # Model training script
├── models/                      # Saved models and vectorizer
│   ├── model_loader.py
│   └── ...
├── utils/                       # Text preprocessing, toxicity checkers
│   ├── text_processor.py
│   └── toxicity_checker.py
├── static/                      # (Optional) images, logos, styles
├── requirements.txt             # All dependencies
└── README.md                    # Project documentation

