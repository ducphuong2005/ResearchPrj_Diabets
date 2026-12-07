import pandas as pd
import numpy as np
from sklearn.model_selection import StratifiedKFold
from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from imblearn.combine import SMOTEENN
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from .model import build_bilstm_model
import joblib
from diabetes.paths import (
    ARTIFACT_DIR, IMPUTER_KNN_PATH, IMPUTER_MEDIAN_PATH, MODEL_PATH,
    SCALER_PATH, TRAINING_CSV,
)

# ─────────────────────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────────────────────
# Clinical features where 0 is biologically impossible → treated as missing
CLINICAL_ZERO_FEATURES = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']

# Per paper: Median imputation for Glucose & BMI, KNN for all others
MEDIAN_COLS = ['Glucose', 'BMI']

# Training hyperparameters
N_FOLDS      = 10
BATCH_SIZE   = 32
EPOCHS_CV    = 100   # Max epochs per fold (EarlyStopping will kick in earlier)
EPOCHS_FINAL = 150   # Max epochs for final production model


# ─────────────────────────────────────────────────────────────
# STEP 1 – Load & Clean Data
# ─────────────────────────────────────────────────────────────
def load_and_clean_data(filepath=TRAINING_CSV):
    """
    Load CSV and convert physiologically impossible 0-values to NaN
    for the designated clinical features (per paper Section 3.1).
    """
    df = pd.read_csv(filepath)
    df[CLINICAL_ZERO_FEATURES] = df[CLINICAL_ZERO_FEATURES].replace(0, np.nan)
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    print(f"Dataset loaded: {X.shape[0]} samples, {X.shape[1]} features.")
    print(f"Class distribution → Negative: {(y==0).sum()}, Positive: {(y==1).sum()}")
    return X, y


# ─────────────────────────────────────────────────────────────
# STEP 2 – Leakage-Safe Imputation
# Per paper: Median for Glucose & BMI; KNN (k=5) for all other features.
# Imputers are ALWAYS fit only on training data, then applied to validation/test.
# ─────────────────────────────────────────────────────────────
def create_imputers():
    imputer_median = SimpleImputer(strategy='median')
    imputer_knn    = KNNImputer(n_neighbors=5)
    return imputer_median, imputer_knn


def apply_imputation(X_df, imputer_median, imputer_knn, fit=True):
    """
    Apply a two-stage imputation:
      - Stage A: Median imputation → Glucose, BMI
      - Stage B: KNN imputation   → all remaining features
    If fit=True, the imputers are fitted first (use on training set only).
    If fit=False, only transform is applied (use on validation/test set).
    """
    X = X_df.copy()
    knn_cols = [c for c in X.columns if c not in MEDIAN_COLS]

    if fit:
        imputer_median.fit(X[MEDIAN_COLS])
        imputer_knn.fit(X[knn_cols])

    X[MEDIAN_COLS] = imputer_median.transform(X[MEDIAN_COLS])
    X[knn_cols]    = imputer_knn.transform(X[knn_cols])
    return X


# ─────────────────────────────────────────────────────────────
# STEP 3 – Training Pipeline (10-Fold Stratified CV)
# ─────────────────────────────────────────────────────────────
def train_and_evaluate():
    X, y = load_and_clean_data()
    n_features = X.shape[1]  # should be 8

    skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=42)
    acc_list, prec_list, rec_list, f1_list = [], [], [], []

    print(f"\n{'='*60}")
    print(f"Starting {N_FOLDS}-Fold Stratified Cross Validation")
    print(f"{'='*60}\n")

    for fold, (train_idx, val_idx) in enumerate(skf.split(X, y)):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]

        # ── b. Leakage-Safe Imputation ──────────────────────────
        imputer_median, imputer_knn = create_imputers()
        X_train_imp = apply_imputation(X_train, imputer_median, imputer_knn, fit=True)
        X_val_imp   = apply_imputation(X_val,   imputer_median, imputer_knn, fit=False)

        # ── c. Class Balancing via SMOTEENN (training set ONLY) ──
        smoteenn = SMOTEENN(random_state=42)
        X_train_res, y_train_res = smoteenn.fit_resample(X_train_imp, y_train)

        # ── d. Feature Scaling: fit on training, transform both ──
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train_res)
        X_val_scaled   = scaler.transform(X_val_imp)

        # ── e. Reshape to 3D tensor (samples, 1, 8) ──────────────
        X_train_3d = X_train_scaled.reshape(-1, 1, n_features)
        X_val_3d   = X_val_scaled.reshape(-1,   1, n_features)

        # ── f. Build Model ────────────────────────────────────────
        model = build_bilstm_model(input_shape=(1, n_features))

        # ── g. Train with EarlyStopping ───────────────────────────
        # EarlyStopping on val_loss to prevent overfitting; restore best weights.
        early_stop = EarlyStopping(
            monitor='val_loss',
            patience=15,
            restore_best_weights=True,
            verbose=0
        )

        model.fit(
            X_train_3d, y_train_res,
            epochs=EPOCHS_CV,
            batch_size=BATCH_SIZE,
            validation_data=(X_val_3d, y_val),
            callbacks=[early_stop],
            verbose=0
        )

        # ── h. Evaluate on validation fold ───────────────────────
        y_pred_prob = model.predict(X_val_3d, verbose=0)
        y_pred = (y_pred_prob > 0.5).astype(int).flatten()

        acc  = accuracy_score(y_val,  y_pred)
        prec = precision_score(y_val, y_pred, zero_division=0)
        rec  = recall_score(y_val,   y_pred, zero_division=0)
        f1   = f1_score(y_val,       y_pred, zero_division=0)

        acc_list.append(acc)
        prec_list.append(prec)
        rec_list.append(rec)
        f1_list.append(f1)

        print(f"Fold {fold+1:>2} | Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f}")

    # ── i. Print average metrics ──────────────────────────────────
    print(f"\n{'='*60}")
    print("OVERALL CROSS-VALIDATION PERFORMANCE (mean ± std)")
    print(f"{'='*60}")
    print(f"Accuracy  : {np.mean(acc_list):.4f} ± {np.std(acc_list):.4f}")
    print(f"Precision : {np.mean(prec_list):.4f} ± {np.std(prec_list):.4f}")
    print(f"Recall    : {np.mean(rec_list):.4f} ± {np.std(rec_list):.4f}")
    print(f"F1 Score  : {np.mean(f1_list):.4f} ± {np.std(f1_list):.4f}")


# ─────────────────────────────────────────────────────────────
# STEP 4 – Finalize Production Model (M_final)
# Train on the FULL dataset using the same leakage-safe pipeline.
# ─────────────────────────────────────────────────────────────
def train_final_model():
    X, y = load_and_clean_data()
    n_features = X.shape[1]

    print(f"\n{'='*60}")
    print("Training Final Production Model (M_final) on full dataset")
    print(f"{'='*60}\n")

    # Leakage-safe pipeline on entire dataset
    imputer_median, imputer_knn = create_imputers()
    X_imp = apply_imputation(X, imputer_median, imputer_knn, fit=True)

    smoteenn = SMOTEENN(random_state=42)
    X_res, y_res = smoteenn.fit_resample(X_imp, y)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_res)
    X_3d = X_scaled.reshape(-1, 1, n_features)

    # Build and train final model
    final_model = build_bilstm_model(input_shape=(1, n_features))

    # EarlyStopping on training loss since no hold-out for final model
    early_stop = EarlyStopping(
        monitor='loss',
        patience=20,
        restore_best_weights=True,
        verbose=1
    )
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    checkpoint = ModelCheckpoint(
        MODEL_PATH,
        monitor='loss',
        save_best_only=True,
        verbose=0
    )

    final_model.fit(
        X_3d, y_res,
        epochs=EPOCHS_FINAL,
        batch_size=BATCH_SIZE,
        callbacks=[early_stop, checkpoint],
        verbose=1
    )

    # Ensure best model is saved (checkpoint may have already done this)
    final_model.save(MODEL_PATH)

    # Save preprocessing artifacts
    joblib.dump(imputer_median, IMPUTER_MEDIAN_PATH)
    joblib.dump(imputer_knn,    IMPUTER_KNN_PATH)
    joblib.dump(scaler,         SCALER_PATH)

    print(f"\nArtifacts saved: {MODEL_PATH}, {SCALER_PATH}, {IMPUTER_MEDIAN_PATH}, {IMPUTER_KNN_PATH}")


# ─────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    train_and_evaluate()
    train_final_model()
