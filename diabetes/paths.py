from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
TRAINING_CSV = DATA_DIR / "processed" / "diabetes.csv"
ARTIFACT_DIR = PROJECT_ROOT / "artifacts"
MODEL_PATH = ARTIFACT_DIR / "model.keras"
SCALER_PATH = ARTIFACT_DIR / "scaler.pkl"
IMPUTER_MEDIAN_PATH = ARTIFACT_DIR / "imputer_median.pkl"
IMPUTER_KNN_PATH = ARTIFACT_DIR / "imputer_knn.pkl"
