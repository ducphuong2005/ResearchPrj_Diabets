from pathlib import Path

import pandas as pd
import numpy as np

from diabetes.paths import DATA_DIR


def generate_synthetic_diabetes_data(n_samples=1234, output_path=DATA_DIR / "synthetic" / "diabetes.csv"):
    np.random.seed(42)
    
    data = {
        'Pregnancies': np.random.randint(0, 15, n_samples),
        'Glucose': np.random.normal(120, 30, n_samples),
        'BloodPressure': np.random.normal(70, 20, n_samples),
        'SkinThickness': np.random.normal(20, 15, n_samples),
        'Insulin': np.random.normal(80, 115, n_samples),
        'BMI': np.random.normal(32, 7, n_samples),
        'DiabetesPedigreeFunction': np.random.normal(0.47, 0.33, n_samples),
        'Age': np.random.randint(21, 80, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Introduce some zeros to simulate missing clinical features (as stated in the paper)
    for col in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']:
        mask = np.random.choice([True, False], size=n_samples, p=[0.1, 0.9])
        df.loc[mask, col] = 0
        
    # Generate Outcome based on some logic to make it somewhat learnable
    logits = (
        0.02 * df['Glucose'] +
        0.05 * df['BMI'] +
        0.03 * df['Age'] +
        0.5 * df['DiabetesPedigreeFunction'] -
        6.0
    )
    probs = 1 / (1 + np.exp(-logits))
    df['Outcome'] = np.random.binomial(1, probs)
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Generated {n_samples} samples in {output_path}")

if __name__ == '__main__':
    generate_synthetic_diabetes_data()
