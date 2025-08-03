import os
import glob
import pandas as pd
import numpy as np
import nltk
import pickle

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Download required NLTK data
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('punkt')

# Constants
TEXT_COLUMN = 'comment_text'
TARGET_COLUMN = 'toxicity'

# Paths
TOXIC_FOLDER = r"C:\Users\vidiy\OneDrive\Desktop\project\backend\data_raw\toxic comment challenge"
UNINTENDED_FOLDER = r"C:\Users\vidiy\OneDrive\Desktop\project\backend\data_raw"
MODEL_DIR = r"C:\Users\vidiy\OneDrive\Desktop\project\backend\models"
MODEL_PATH = os.path.join(MODEL_DIR, "logistic_model.pkl")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")

# Ensure model directory exists
os.makedirs(MODEL_DIR, exist_ok=True)

# Preprocessing function    
def preprocess_text(text):
    if pd.isnull(text):
        return "missing"
    text = text.lower()
    tokens = nltk.word_tokenize(text)
    tokens = [t for t in tokens if t.isalpha()]
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(t) for t in tokens]
    return " ".join(tokens)

# Load all sheets from Excel files in a folder
def load_all_excel_sheets(folder_path):
    all_dfs = []
    excel_files = glob.glob(os.path.join(folder_path, "*.xls")) + glob.glob(os.path.join(folder_path, "*.xlsx"))
    
    if not excel_files:
        print(f"No Excel files found in {folder_path}")
        return pd.DataFrame()
    
    for file in excel_files:
        print(f"Loading Excel file: {file}")
        xls = pd.ExcelFile(file)
        for sheet_name in xls.sheet_names:
            print(f"  Reading sheet: {sheet_name}")
            df = pd.read_excel(xls, sheet_name=sheet_name)
            all_dfs.append(df)
    
    if all_dfs:
        df_combined = pd.concat(all_dfs, ignore_index=True)
        print(f"Loaded toxic dataset shape: {df_combined.shape}")
        return df_combined
    else:
        return pd.DataFrame()

# Load toxic data
print("Loading Jigsaw Toxic Comment Challenge dataset...")
df_toxic = load_all_excel_sheets(TOXIC_FOLDER)

if df_toxic.empty:
    print("Warning: No toxic comment data loaded!")
else:
    if TEXT_COLUMN in df_toxic.columns and TARGET_COLUMN in df_toxic.columns:
        print("Preprocessing toxic comment data...")
        df_toxic[TEXT_COLUMN] = df_toxic[TEXT_COLUMN].fillna("missing")
        df_toxic['processed_text'] = df_toxic[TEXT_COLUMN].apply(preprocess_text)

        print("Vectorizing text using TF-IDF...")
        vectorizer = TfidfVectorizer(max_features=10000)
        X = vectorizer.fit_transform(df_toxic['processed_text'])
        y = df_toxic[TARGET_COLUMN]

        print("Splitting data into train and test sets...")
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        print("Training Logistic Regression model...")
        clf = LogisticRegression(max_iter=200)
        clf.fit(X_train, y_train)

        print("Evaluating model...")
        y_pred = clf.predict(X_test)
        print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
        print(f"Precision: {precision_score(y_test, y_pred, zero_division=0):.4f}")
        print(f"Recall   : {recall_score(y_test, y_pred, zero_division=0):.4f}")
        print(f"F1 Score : {f1_score(y_test, y_pred, zero_division=0):.4f}")

        print("Saving model and vectorizer...")
        with open(MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
        with open(VECTORIZER_PATH, 'wb') as f:
            pickle.dump(vectorizer, f)
        print(f"Model saved to: {MODEL_PATH}")
        print(f"Vectorizer saved to: {VECTORIZER_PATH}")
    else:
        print(f"Missing required columns '{TEXT_COLUMN}' and/or '{TARGET_COLUMN}' in toxic dataset.")

# Load unintended bias data (for future use / analysis)
print("\nLoading Jigsaw Unintended Bias dataset...")
csv_files = glob.glob(os.path.join(UNINTENDED_FOLDER, "*.csv"))
df_unintended_list = []

for file in csv_files:
    print(f"  Reading: {file}")
    try:
        for chunk in pd.read_csv(file, chunksize=500000):
            df_unintended_list.append(chunk)
    except Exception as e:
        print(f"    Failed to load {file}: {e}")

if df_unintended_list:
    df_unintended = pd.concat(df_unintended_list, ignore_index=True)
    print(f"Loaded unintended bias data shape: {df_unintended.shape}")
else:
    print("No unintended bias data loaded.")
