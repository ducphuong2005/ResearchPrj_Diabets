from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
from tensorflow.keras.models import load_model
from .rules import generate_recommendations
from diabetes.paths import IMPUTER_KNN_PATH, IMPUTER_MEDIAN_PATH, MODEL_PATH, SCALER_PATH

app = Flask(__name__)
CORS(app)

# Clinical features where 0 means missing value (same logic as train.py)
CLINICAL_ZERO_FEATURES = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
MEDIAN_COLS            = ['Glucose', 'BMI']

def check_artifacts():
    return all(p.is_file() for p in [MODEL_PATH, SCALER_PATH, IMPUTER_MEDIAN_PATH, IMPUTER_KNN_PATH])

if check_artifacts():
    model = load_model(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    imputer_median = joblib.load(IMPUTER_MEDIAN_PATH)
    imputer_knn = joblib.load(IMPUTER_KNN_PATH)
    print("All models and preprocessing objects loaded successfully.")
else:
    print("Warning: Artifacts not found. Please run python -m diabetes.ml.train first.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not check_artifacts():
        return jsonify({'error': 'System is not initialized. Models are missing.'}), 500
        
    try:
        data = request.json
        # Extract features in exact order
        feature_names = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
        
        # Build raw dataframe
        raw_values = {f: [float(data.get(f, 0))] for f in feature_names}
        df = pd.DataFrame(raw_values)
        
        # 1. Preprocess: 0 -> NaN for clinical features (mirrors train.py)
        df[CLINICAL_ZERO_FEATURES] = df[CLINICAL_ZERO_FEATURES].replace(0, np.nan)
        
        # 2. Imputation (transform only — imputers were fit during training)
        knn_cols = [c for c in feature_names if c not in MEDIAN_COLS]
        df[MEDIAN_COLS] = imputer_median.transform(df[MEDIAN_COLS])
        df[knn_cols]    = imputer_knn.transform(df[knn_cols])
        
        # 3. Scaling
        scaled_input = scaler.transform(df)
        
        # 4. Reshape
        reshaped_input = scaled_input.reshape(1, 1, 8)
        
        # 5. Predict
        prob = float(model.predict(reshaped_input, verbose=0)[0][0])
        c_pred = 1 if prob > 0.5 else 0
        
        # 6. Generate Recommendations
        original_features = {f: float(data.get(f, 0)) for f in feature_names}
        recs = generate_recommendations(original_features, c_pred, prob)
        
        return jsonify({
            'prediction': c_pred,
            'probability': prob,
            'recommendations': recs
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
