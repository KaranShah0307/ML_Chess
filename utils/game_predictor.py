import joblib
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Load model and encoders
rf = joblib.load("models/model_rf.pkl")
le_opening = joblib.load("models/opening_encoder.pkl")
le_result = joblib.load("models/result_encoder.pkl")

def predict_result(white_rating, black_rating, opening_name):
    try:
        opening_encoded = le_opening.transform([opening_name])[0]
    except ValueError:
        print(f"[Warning] Unknown opening '{opening_name}'. Defaulting to most common opening.")
        opening_encoded = 0  # Or: le_opening.transform([le_opening.classes_[0]])[0]

    X = np.array([[white_rating, black_rating, opening_encoded]])

    # Optional: Add a shape check
    assert X.shape[1] == rf.n_features_in_, f"Expected {rf.n_features_in_} features, got {X.shape[1]}"

    rf_pred = rf.predict(X)[0]
    rf_label = le_result.inverse_transform([rf_pred])[0]

    return rf_label
