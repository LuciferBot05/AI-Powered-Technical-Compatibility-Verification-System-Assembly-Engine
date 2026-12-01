import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = Path(__file__).parent

# Load improved dataset
df = pd.read_csv(
    BASE_DIR / "compatibility_dataset_improved.csv"
)

# Input features
categorical_features = [
    "cpu_socket",
    "mb_socket",
    "ram_type",
    "mb_ram_type"
]

numeric_features = [
    "chipset_match",
    "power_deficit",
    "gpu_fits",
    "form_factor_fits"
]

features = categorical_features + numeric_features

X = df[features]
y = df["label"]

print("Dataset shape:", df.shape)
print("\nClass distribution:")
print(y.value_counts())

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Encode categorical features
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        ("numeric", "passthrough", numeric_features)
    ]
)

# Random Forest model
model = Pipeline([
    ("preprocessor", preprocessor),
    (
        "classifier",
        RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        )
    )
])

# Train
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("-------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save separately; don't overwrite the existing API model
model_path = BASE_DIR / "compatibility_model_improved.joblib"

joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Location:", model_path)
