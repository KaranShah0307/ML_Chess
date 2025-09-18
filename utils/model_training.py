import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.preprocessing import LabelEncoder

# ✅ Ensure models directory exists
os.makedirs("models", exist_ok=True)

# ✅ Load dataset
print("[INFO] Loading dataset...")
try:
    df = pd.read_csv("data/mini_chess_dataset.csv")
    print("[INFO] Dataset shape:", df.shape)
except FileNotFoundError:
    print("[ERROR] Dataset file not found. Make sure 'data/mini_chess_dataset.csv' exists.")
    exit()

# ✅ Minimal preprocessing
df = df[["white_rating", "black_rating", "opening_name", "winner"]].dropna()

# Convert winner to numeric labels (0 = white, 1 = black, 2 = draw)
df["winner"] = df["winner"].replace({"white": 0, "black": 1, "draw": 2})

# ✅ Label encode the opening names
le_opening = LabelEncoder()
df["opening_enc"] = le_opening.fit_transform(df["opening_name"])

# Target variable
y = df["winner"]
X = df[["white_rating", "black_rating", "opening_enc"]]

# ✅ Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("[INFO] Training samples:", len(X_train), "Testing samples:", len(X_test))

# ✅ Train Random Forest
print("[INFO] Training Random Forest model...")
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
print("[INFO] Training complete.")

# ✅ Evaluate model
y_pred = rf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"[✅] Accuracy: {acc:.4f}")

# ✅ Confusion Matrix + Classification Report
print("[CONFUSION MATRIX]")
print(confusion_matrix(y_test, y_pred))

print("\n[CLASSIFICATION REPORT]")
print(classification_report(y_test, y_pred))

# ✅ Save the model & encoder
joblib.dump(rf, "models/model_rf.pkl")
joblib.dump(le_opening, "models/opening_encoder.pkl")

print("[INFO] Model and encoders saved successfully.")
