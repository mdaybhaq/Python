# ============================================================
# CROP RECOMMENDATION SYSTEM
# CA2: SUPERVISED MACHINE LEARNING
#
# Dataset:
# https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset
#
# Features:
# N, P, K, temperature, humidity, ph, rainfall
#
# Target:
# label (crop name)
#
# Algorithms compared:
# 1. Logistic Regression
# 2. K-Nearest Neighbors (KNN)
# 3. Gaussian Naive Bayes
# 4. Random Forest
# 5. 
# Improvements included:
# - Missing-value handling inside pipelines
# - Feature selection inside cross-validation folds
# - Feature importance graph
# - Model comparison graph
# - Feature-count comparison graph
# - Model saving and reload verification
# ============================================================


# ============================================================
# 1. IMPORT LIBRARIES
# ============================================================

import os
import zipfile
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)

from sklearn.feature_selection import mutual_info_classif

from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier

from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

warnings.filterwarnings("ignore")

RANDOM_STATE = 42

# Required dataset columns
FEATURE_COLS = [
    "N",
    "P",
    "K",
    "temperature",
    "humidity",
    "ph",
    "rainfall"
]

TARGET_COL = "label"

# Directory for saved graphs, tables, and model
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("CROP RECOMMENDATION SYSTEM")
print("Supervised Machine Learning")
print("=" * 65)


# ============================================================
# 2. DATASET LOADING
# ============================================================

# The code searches for a suitable CSV or ZIP file locally.
# If it cannot find the dataset, it attempts to download it
# using KaggleHub.

def read_dataset_candidate(file_path):
    """
    Read a CSV file or a ZIP containing a CSV.
    Return the DataFrame if it contains the required columns.
    Otherwise, return None.
    """

    file_path = Path(file_path)

    try:
        if file_path.suffix.lower() == ".csv":

            candidate_df = pd.read_csv(file_path)
            source_name = str(file_path)

        elif file_path.suffix.lower() == ".zip":

            with zipfile.ZipFile(file_path, "r") as archive:

                csv_files = [
                    name for name in archive.namelist()
                    if name.lower().endswith(".csv")
                    and not name.startswith("__MACOSX/")
                ]

                if not csv_files:
                    return None

                # Prefer a CSV with "crop" in its filename.
                csv_files.sort(
                    key=lambda name: (
                        0 if "crop" in Path(name).name.lower() else 1,
                        len(name)
                    )
                )

                selected_csv = csv_files[0]

                with archive.open(selected_csv) as file:
                    candidate_df = pd.read_csv(file)

                source_name = f"{file_path} :: {selected_csv}"

        else:
            return None

        # Remove accidental whitespace in column names.
        candidate_df.columns = (
            candidate_df.columns.astype(str).str.strip()
        )

        required_columns = set(FEATURE_COLS + [TARGET_COL])

        if required_columns.issubset(set(candidate_df.columns)):
            return candidate_df, source_name

    except Exception:
        return None

    return None


def search_dataset_in_directories(search_roots):
    """
    Search through the supplied directories for a suitable
    crop recommendation CSV or ZIP file.
    """

    discovered_files = []

    for root in search_roots:

        root = Path(root)

        if not root.exists() or not root.is_dir():
            continue

        try:
            for file_path in root.rglob("*"):

                if (
                    file_path.is_file()
                    and file_path.suffix.lower() in [".csv", ".zip"]
                ):
                    discovered_files.append(file_path)

        except (PermissionError, OSError):
            continue

    # Remove repeated paths.
    discovered_files = list(set(discovered_files))

    # Prefer files whose names refer to crop recommendation.
    discovered_files.sort(
        key=lambda path: (
            0 if (
                "crop" in path.name.lower()
                and "recommend" in path.name.lower()
            ) else 1,
            len(str(path))
        )
    )

    for file_path in discovered_files:

        result = read_dataset_candidate(file_path)

        if result is not None:
            return result

    return None


# Common locations used by Jupyter, Colab, and Kaggle.
search_roots = [
    Path.cwd(),
    Path("/content"),
    Path("/kaggle/input/crop-recommendation-dataset"),
    Path("/kaggle/input")
]

dataset_result = search_dataset_in_directories(search_roots)

# If the dataset is not found locally, try KaggleHub.
if dataset_result is None:

    print("\nDataset not found locally. Trying KaggleHub...")

    try:
        import kagglehub

        dataset_path = kagglehub.dataset_download(
            "atharvaingle/crop-recommendation-dataset"
        )

        dataset_result = search_dataset_in_directories(
            [Path(dataset_path)]
        )

    except Exception as error:

        raise FileNotFoundError(
            "The crop recommendation dataset could not be found "
            "or downloaded.\n\n"
            "Download it from:\n"
            "https://www.kaggle.com/datasets/"
            "atharvaingle/crop-recommendation-dataset\n\n"
            "Then upload the CSV or ZIP file to Colab/Jupyter "
            "and run the code again.\n\n"
            "If using KaggleHub, install it with:\n"
            "pip install kagglehub"
        ) from error


if dataset_result is None:
    raise FileNotFoundError(
        "No CSV or ZIP file containing the required crop "
        "recommendation columns was found."
    )


df, dataset_source = dataset_result

print("\nDataset loaded successfully!")
print("Dataset source:", dataset_source)


# ============================================================
# 3. INITIAL DATA INSPECTION
# ============================================================

# Convert column names to clean strings.
df.columns = df.columns.astype(str).str.strip()

# Remove rows with a missing target because they cannot be used
# for supervised classification.
df = df.dropna(subset=[TARGET_COL]).copy()

# Clean target labels.
df[TARGET_COL] = df[TARGET_COL].astype(str).str.strip()

# Convert input features to numeric values.
# Any invalid numerical entries become missing values and will
# be handled later by the imputation pipeline.
for column in FEATURE_COLS:
    df[column] = pd.to_numeric(df[column], errors="coerce")


print("\n" + "=" * 65)
print("DATASET INFORMATION")
print("=" * 65)

print("\nFirst five records:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nTotal missing values:")
print(df.isnull().sum().sum())

print("\nNumber of duplicate rows:")
print(df.duplicated().sum())


# ============================================================
# 4. DATA CLEANING
# ============================================================

# Remove duplicate rows.
initial_rows = len(df)

df = df.drop_duplicates().copy()

removed_duplicates = initial_rows - len(df)

print("\nDuplicate rows removed:", removed_duplicates)
print("Dataset shape after duplicate removal:", df.shape)

# Show missing values after duplicate removal.
print("\nMissing values after duplicate removal:")
print(df.isnull().sum())


# ============================================================
# 5. CROP CLASS DISTRIBUTION
# ============================================================

print("\n" + "=" * 65)
print("CROP CLASS DISTRIBUTION")
print("=" * 65)

crop_distribution = df[TARGET_COL].value_counts().sort_index()

print(crop_distribution)

print("\nNumber of crop categories:", df[TARGET_COL].nunique())


# ============================================================
# 6. OUTLIER DETECTION USING IQR
# ============================================================

# Outliers are identified using the Interquartile Range method.
# They are reported but not automatically removed because
# unusual environmental readings may be valid observations.

print("\n" + "=" * 65)
print("OUTLIER DETECTION USING IQR")
print("=" * 65)

outlier_counts = {}

for column in FEATURE_COLS:

    valid_values = df[column].dropna()

    if len(valid_values) == 0:
        outlier_counts[column] = 0
        continue

    Q1 = valid_values.quantile(0.25)
    Q3 = valid_values.quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = (
        (valid_values < lower_bound)
        | (valid_values > upper_bound)
    )

    outlier_counts[column] = int(outliers.sum())


outlier_table = pd.DataFrame(
    {
        "Feature": list(outlier_counts.keys()),
        "Outlier Count": list(outlier_counts.values())
    }
)

print(outlier_table.to_string(index=False))

print(
    "\nNote: Outliers are reported for analysis. "
    "They are not automatically removed."
)


# ============================================================
# 7. DATASET DESCRIPTION
# ============================================================

print("\n" + "=" * 65)
print("DATASET DESCRIPTION")
print("=" * 65)

print("Dataset name: Crop Recommendation Dataset")
print("Dataset provider: Kaggle")
print("Dataset URL:")
print(
    "https://www.kaggle.com/datasets/"
    "atharvaingle/crop-recommendation-dataset"
)

print("\nNumber of records:", len(df))
print("Number of input features:", len(FEATURE_COLS))
print("Target variable:", TARGET_COL)
print("Number of crop categories:", df[TARGET_COL].nunique())

print("\nInput features:")
for feature in FEATURE_COLS:
    print("-", feature)

print("\nCrop categories:")
print(sorted(df[TARGET_COL].unique()))


# ============================================================
# 8. FEATURE CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(9, 7))

correlation_matrix = df[FEATURE_COLS].corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    square=True
)

plt.title("Correlation Heatmap of Input Features")
plt.tight_layout()

correlation_path = OUTPUT_DIR / "correlation.png"

plt.savefig(
    correlation_path,
    dpi=150,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("\nCorrelation heatmap saved to:", correlation_path)


# ============================================================
# 9. PREPARE FEATURES AND TARGET
# ============================================================

X = df[FEATURE_COLS].copy()

# Encode crop names into numerical target labels.
label_encoder = LabelEncoder()

y = label_encoder.fit_transform(df[TARGET_COL])

print("\nEncoded crop categories:")
for encoded_value, crop_name in enumerate(label_encoder.classes_):
    print(f"{encoded_value}: {crop_name}")


# ============================================================
# 10. TRAIN-TEST SPLIT
# ============================================================

# Use an 80:20 split.
# Stratification preserves the relative class distribution
# across the training and testing datasets.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=RANDOM_STATE,
    stratify=y
)

print("\n" + "=" * 65)
print("TRAIN-TEST SPLIT")
print("=" * 65)

print("Training feature shape:", X_train.shape)
print("Testing feature shape:", X_test.shape)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))


# ============================================================
# 11. FEATURE SELECTION TRANSFORMER
# ============================================================

class CombinedRankFeatureSelector(BaseEstimator, TransformerMixin):
    """
    Select features by combining:
    1. Mutual information ranking
    2. Random Forest feature-importance ranking

    The selector is fitted separately within each cross-validation
    fold. This prevents a fold's validation data from being used
    to rank features during that fold's training.
    """

    def __init__(
        self,
        k=6,
        random_state=42,
        n_estimators=100
    ):
        self.k = k
        self.random_state = random_state
        self.n_estimators = n_estimators

    def fit(self, X, y):

        X_array = np.asarray(X, dtype=float)
        y_array = np.asarray(y)

        if X_array.ndim != 2:
            raise ValueError("X must be a two-dimensional array.")

        if self.k < 1:
            raise ValueError("k must be at least 1.")

        if self.k > X_array.shape[1]:
            raise ValueError(
                "k cannot exceed the number of input features."
            )

        self.n_features_in_ = X_array.shape[1]

        # Mutual information scores.
        mi_scores = mutual_info_classif(
            X_array,
            y_array,
            random_state=self.random_state
        )

        # Random Forest feature importances.
        ranking_forest = RandomForestClassifier(
            n_estimators=self.n_estimators,
            random_state=self.random_state,
            n_jobs=-1
        )

        ranking_forest.fit(X_array, y_array)

        rf_importance = ranking_forest.feature_importances_

        # Rank both sets of scores.
        mi_ranks = pd.Series(mi_scores).rank(
            ascending=False,
            method="average"
        ).to_numpy()

        rf_ranks = pd.Series(rf_importance).rank(
            ascending=False,
            method="average"
        ).to_numpy()

        # Smaller average rank means a more important feature.
        self.average_ranks_ = (mi_ranks + rf_ranks) / 2

        # Select the requested number of features.
        self.selected_indices_ = np.argsort(
            self.average_ranks_,
            kind="stable"
        )[:self.k]

        return self

    def transform(self, X):

        X_array = np.asarray(X, dtype=float)

        if X_array.shape[1] != self.n_features_in_:
            raise ValueError(
                "The number of features does not match "
                "the number seen during fitting."
            )

        return X_array[:, self.selected_indices_]


# ============================================================
# 12. FEATURE RANKING ON THE TRAINING SET
# ============================================================

# This ranking is used to produce the final list of selected
# features. It only uses the training partition, not X_test.
#
# For cross-validation, the custom selector above performs
# feature selection separately inside every fold.

print("\n" + "=" * 65)
print("FEATURE RANKING")
print("=" * 65)

# Impute missing training features before ranking.
ranking_imputer = SimpleImputer(strategy="median")

X_train_imputed = ranking_imputer.fit_transform(X_train)

# Mutual information ranking.
mi_scores = mutual_info_classif(
    X_train_imputed,
    y_train,
    random_state=RANDOM_STATE
)

mi_series = pd.Series(
    mi_scores,
    index=FEATURE_COLS,
    name="mutual_info"
)

# Random Forest ranking.
ranking_forest = RandomForestClassifier(
    n_estimators=200,
    random_state=RANDOM_STATE,
    n_jobs=-1
)

ranking_forest.fit(X_train_imputed, y_train)

rf_importance_series = pd.Series(
    ranking_forest.feature_importances_,
    index=FEATURE_COLS,
    name="rf_importance"
)

# Rank features using both methods.
mi_ranks = mi_series.rank(
    ascending=False,
    method="average"
)

rf_ranks = rf_importance_series.rank(
    ascending=False,
    method="average"
)

feature_ranking = pd.DataFrame(
    {
        "mutual_info": mi_series,
        "rf_importance": rf_importance_series,
        "avg_rank": (mi_ranks + rf_ranks) / 2
    }
)

# In ties, prefer the feature with the higher Random Forest
# importance score, matching the combined-ranking approach.
feature_ranking = feature_ranking.sort_values(
    by=["avg_rank", "rf_importance"],
    ascending=[True, False]
)

feature_ranking.index.name = "feature"

print(
    feature_ranking.round(4).to_string()
)

# Save the feature ranking table.
feature_ranking_path = OUTPUT_DIR / "feature_ranking.csv"

feature_ranking.to_csv(feature_ranking_path)

print("\nFeature ranking table saved to:", feature_ranking_path)


# ============================================================
# 13. FEATURE IMPORTANCE GRAPH
# ============================================================

plt.figure(figsize=(9, 5))

(
    rf_importance_series
    .sort_values()
    .plot(kind="barh")
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Input Feature")
plt.tight_layout()

feature_importance_path = OUTPUT_DIR / "feature_importance.png"

plt.savefig(
    feature_importance_path,
    dpi=150,
    bbox_inches="tight"
)

plt.show()
plt.close()

print(
    "Feature importance graph saved to:",
    feature_importance_path
)


# ============================================================
# 14. SELECT THE NUMBER OF FEATURES USING CROSS-VALIDATION
# ============================================================

print("\n" + "=" * 65)
print("CROSS-VALIDATION FOR FEATURE SELECTION")
print("=" * 65)

# Use stratified five-fold cross-validation.
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=RANDOM_STATE
)

feature_count_scores = {}

# Test feature counts from 3 through 7.
for k in range(3, len(FEATURE_COLS) + 1):

    cv_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),

            (
                "feature_selector",
                CombinedRankFeatureSelector(
                    k=k,
                    random_state=RANDOM_STATE,
                    n_estimators=100
                )
            ),

            ("scaler", StandardScaler()),

            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    random_state=RANDOM_STATE,
                    n_jobs=-1
                )
            )
        ]
    )

    scores = cross_val_score(
        cv_pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring="f1_macro",
        n_jobs=1
    )

    feature_count_scores[k] = float(np.mean(scores))

    print(
        f"Top {k} features: "
        f"Macro F1 = {np.mean(scores):.4f} "
        f"+/- {np.std(scores):.4f}"
    )


# Select the smallest feature count whose score is within 0.002
# of the best cross-validation score.
best_feature_cv_score = max(feature_count_scores.values())

acceptable_feature_counts = [
    k
    for k, score in feature_count_scores.items()
    if score >= best_feature_cv_score - 0.002
]

selected_k = min(acceptable_feature_counts)

# Use the full-training-set ranking to determine the final
# feature names for the final trained model.
selected_features = feature_ranking.index[:selected_k].tolist()

print("\nBest cross-validation Macro F1:", round(best_feature_cv_score, 4))
print("Selected number of features:", selected_k)

print("\nSelected features:")
print(selected_features)


# Save feature-count comparison results.
feature_count_results_df = pd.DataFrame(
    {
        "Number of Features": list(feature_count_scores.keys()),
        "Mean Macro F1": list(feature_count_scores.values())
    }
)

feature_count_results_path = (
    OUTPUT_DIR / "feature_count_cv_results.csv"
)

feature_count_results_df.to_csv(
    feature_count_results_path,
    index=False
)


# ============================================================
# 15. FEATURE COUNT COMPARISON GRAPH
# ============================================================

plt.figure(figsize=(8, 5))

pd.Series(feature_count_scores).sort_index().plot(
    kind="bar",
    rot=0
)

plt.title("Feature Count Comparison Using 5-Fold Cross-Validation")
plt.xlabel("Number of Features")
plt.ylabel("Mean Macro F1-Score")
plt.ylim(0, 1.05)
plt.tight_layout()

feature_count_graph_path = (
    OUTPUT_DIR / "feature_count_selection.png"
)

plt.savefig(
    feature_count_graph_path,
    dpi=150,
    bbox_inches="tight"
)

plt.show()
plt.close()

print(
    "Feature count comparison graph saved to:",
    feature_count_graph_path
)


# ============================================================
# 16. DEFINE SUPERVISED LEARNING ALGORITHMS
# ============================================================

candidate_models = {

    "LogisticRegression": LogisticRegression(
        max_iter=2000,
        random_state=RANDOM_STATE
    ),

    "KNN": KNeighborsClassifier(
        n_neighbors=5
    ),

    "GaussianNB": GaussianNB(),

    "RandomForest": RandomForestClassifier(
        n_estimators=300,
        random_state=RANDOM_STATE,
        n_jobs=-1
    )
}


# ============================================================
# 17. COMPARE MODELS USING CROSS-VALIDATION
# ============================================================

print("\n" + "=" * 65)
print("SUPERVISED MODEL COMPARISON")
print("=" * 65)

cv_results = {}
cv_standard_deviations = {}

for model_name, estimator in candidate_models.items():

    # The feature selector is fitted within each fold.
    # This ensures that the validation portion of a fold does
    # not determine which features are selected for that fold.

    model_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),

            (
                "feature_selector",
                CombinedRankFeatureSelector(
                    k=selected_k,
                    random_state=RANDOM_STATE,
                    n_estimators=100
                )
            ),

            ("scaler", StandardScaler()),

            ("classifier", clone(estimator))
        ]
    )

    scores = cross_val_score(
        model_pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring="f1_macro",
        n_jobs=1
    )

    cv_results[model_name] = float(np.mean(scores))
    cv_standard_deviations[model_name] = float(np.std(scores))

    print(
        f"{model_name}: "
        f"Mean Macro F1 = {np.mean(scores):.4f} "
        f"+/- {np.std(scores):.4f}"
    )


# Create a table of model comparison results.
model_comparison_df = pd.DataFrame(
    {
        "Model": list(cv_results.keys()),
        "Mean Macro F1": list(cv_results.values()),
        "Standard Deviation": [
            cv_standard_deviations[name]
            for name in cv_results.keys()
        ]
    }
).sort_values(
    by="Mean Macro F1",
    ascending=False
)

print("\nModel comparison table:")
print(model_comparison_df.round(4).to_string(index=False))

# Save model comparison results.
model_comparison_path = OUTPUT_DIR / "model_cv_results.csv"

model_comparison_df.to_csv(
    model_comparison_path,
    index=False
)

print("\nModel comparison table saved to:", model_comparison_path)


# ============================================================
# 18. MODEL COMPARISON GRAPH
# ============================================================

plt.figure(figsize=(9, 5))

pd.Series(cv_results).sort_values().plot(kind="bar")

plt.title("Algorithm Comparison Using 5-Fold Cross-Validation")
plt.xlabel("Machine Learning Algorithm")
plt.ylabel("Mean Macro F1-Score")
plt.ylim(0, 1.05)

plt.xticks(
    rotation=20,
    ha="right"
)

plt.tight_layout()

model_comparison_graph_path = (
    OUTPUT_DIR / "model_comparison.png"
)

plt.savefig(
    model_comparison_graph_path,
    dpi=150,
    bbox_inches="tight"
)

plt.show()
plt.close()

print(
    "Model comparison graph saved to:",
    model_comparison_graph_path
)


# ============================================================
# 19. SELECT THE BEST MODEL
# ============================================================

best_model_name = max(
    cv_results,
    key=cv_results.get
)

print("\n" + "=" * 65)
print("BEST MODEL")
print("=" * 65)

print("Best model:", best_model_name)
print(
    "Cross-validation Macro F1:",
    round(cv_results[best_model_name], 4)
)

best_estimator = clone(candidate_models[best_model_name])


# ============================================================
# 20. TRAIN THE FINAL MODEL
# ============================================================

# The final model is fitted using only the selected features.
# The test dataset is not used during training or selection.

final_model = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", best_estimator)
    ]
)

final_model.fit(
    X_train[selected_features],
    y_train
)

print("\nFinal model trained successfully.")


# ============================================================
# 21. TEST SET PREDICTIONS
# ============================================================

y_pred = final_model.predict(
    X_test[selected_features]
)


# ============================================================
# 22. MODEL EVALUATION
# ============================================================

print("\n" + "=" * 65)
print("FINAL TEST SET EVALUATION")
print("=" * 65)

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

macro_f1 = f1_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

print(f"Accuracy:         {accuracy:.4f}")
print(f"Macro Precision:  {precision:.4f}")
print(f"Macro Recall:     {recall:.4f}")
print(f"Macro F1-Score:   {macro_f1:.4f}")

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        labels=np.arange(len(label_encoder.classes_)),
        target_names=label_encoder.classes_,
        digits=4,
        zero_division=0
    )
)


# ============================================================
# 23. CONFUSION MATRIX
# ============================================================

class_names = label_encoder.classes_

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=np.arange(len(class_names))
)

plt.figure(figsize=(15, 13))

sns.heatmap(
    cm,
    annot=False,
    cmap="Blues",
    xticklabels=class_names,
    yticklabels=class_names
)

plt.title("Confusion Matrix - Crop Recommendation Model")
plt.xlabel("Predicted Crop")
plt.ylabel("Actual Crop")

plt.xticks(rotation=90)
plt.yticks(rotation=0)

plt.tight_layout()

confusion_matrix_path = OUTPUT_DIR / "confusion_matrix.png"

plt.savefig(
    confusion_matrix_path,
    dpi=150,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("\nConfusion matrix saved to:", confusion_matrix_path)


# ============================================================
# 24. DISPLAY MISCLASSIFIED EXAMPLES
# ============================================================

# Display actual and predicted crop labels for incorrect
# test predictions.

misclassified_indices = np.where(y_test != y_pred)[0]

print("\n" + "=" * 65)
print("MISCLASSIFIED TEST EXAMPLES")
print("=" * 65)

if len(misclassified_indices) == 0:

    print("No misclassified examples in the test set.")

else:

    print(
        f"Number of incorrect predictions: "
        f"{len(misclassified_indices)}"
    )

    print(
        f"Number of correct predictions: "
        f"{len(y_test) - len(misclassified_indices)}"
    )

    for index in misclassified_indices[:20]:

        actual_crop = label_encoder.inverse_transform(
            [int(y_test[index])]
        )[0]

        predicted_crop = label_encoder.inverse_transform(
            [int(y_pred[index])]
        )[0]

        print(
            f"Actual: {actual_crop:15s} "
            f"| Predicted: {predicted_crop}"
        )


# ============================================================
# 25. CROP RECOMMENDATION FOR A NEW SAMPLE
# ============================================================

print("\n" + "=" * 65)
print("NEW CROP RECOMMENDATION")
print("=" * 65)

# Example soil and environmental conditions.
# Replace these values to test a different sample.

sample_data = {
    "N": 90,
    "P": 42,
    "K": 43,
    "temperature": 21,
    "humidity": 82,
    "ph": 6.5,
    "rainfall": 203
}

sample_df = pd.DataFrame([sample_data])

print("\nInput conditions:")
print(sample_df.to_string(index=False))

# Use the same selected features that were used to train
# the final model.
sample_selected = sample_df[selected_features]

# Predicted crop.
sample_prediction = final_model.predict(
    sample_selected
)

predicted_crop = label_encoder.inverse_transform(
    sample_prediction
)[0]

print("\nRecommended crop:", predicted_crop)

# Show the top three crop recommendations using predict_proba.
sample_probabilities = final_model.predict_proba(
    sample_selected
)[0]

classifier_classes = (
    final_model.named_steps["classifier"].classes_
)

top_three_indices = np.argsort(
    sample_probabilities
)[::-1][:3]

top_three_class_ids = classifier_classes[top_three_indices]

top_three_crop_names = label_encoder.inverse_transform(
    top_three_class_ids.astype(int)
)

print("\nTop three model recommendations:")

for crop_name, index in zip(
    top_three_crop_names,
    top_three_indices
):

    confidence = sample_probabilities[index] * 100

    print(f"{crop_name}: {confidence:.2f}%")


# ============================================================
# 26. SAVE THE TRAINED MODEL
# ============================================================

# Save the model, label encoder, and selected feature list.
# Keeping the feature order is important when making new
# predictions with the saved model.

model_bundle = {
    "model": final_model,
    "label_encoder": label_encoder,
    "features": selected_features,
    "all_features": FEATURE_COLS,
    "best_model_name": best_model_name,
    "random_state": RANDOM_STATE
}

model_path = OUTPUT_DIR / "crop_model.joblib"

joblib.dump(
    model_bundle,
    model_path
)

print("\n" + "=" * 65)
print("MODEL SAVED")
print("=" * 65)

print("Saved model path:", model_path)
print("Selected model:", best_model_name)
print("Features used:", selected_features)


# ============================================================
# 27. RELOAD AND VERIFY THE SAVED MODEL
# ============================================================

# Confirm that the model saved on disk produces the same
# test predictions as the model currently in memory.

loaded_bundle = joblib.load(model_path)

loaded_model = loaded_bundle["model"]
loaded_features = loaded_bundle["features"]

reloaded_predictions = loaded_model.predict(
    X_test[loaded_features]
)

predictions_match = np.array_equal(
    y_pred,
    reloaded_predictions
)

print("\n" + "=" * 65)
print("SAVED MODEL VERIFICATION")
print("=" * 65)

if predictions_match:
    print(
        "Verification successful: the reloaded model produces "
        "the same predictions as the original model."
    )
else:
    print(
        "Warning: predictions differ after reloading the model. "
        "Check the saved model and software versions."
    )

# Also check that the saved model can make a new prediction.
loaded_sample_prediction = loaded_model.predict(
    sample_df[loaded_features]
)

loaded_sample_crop = loaded_bundle[
    "label_encoder"
].inverse_transform(
    loaded_sample_prediction
)[0]

print(
    "Prediction from saved model for the sample:",
    loaded_sample_crop
)


# ============================================================
# 28. FINAL SUMMARY
# ============================================================

summary_table = pd.DataFrame(
    {
        "Metric": [
            "Best Model",
            "Selected Features",
            "Training Records",
            "Testing Records",
            "Test Accuracy",
            "Test Macro Precision",
            "Test Macro Recall",
            "Test Macro F1-Score",
            "Cross-Validation Macro F1"
        ],
        "Value": [
            best_model_name,
            ", ".join(selected_features),
            len(X_train),
            len(X_test),
            round(accuracy, 4),
            round(precision, 4),
            round(recall, 4),
            round(macro_f1, 4),
            round(cv_results[best_model_name], 4)
        ]
    }
)

print("\n" + "=" * 65)
print("FINAL PROJECT SUMMARY")
print("=" * 65)

print(summary_table.to_string(index=False))

print("\nGenerated files are located in:")
print(OUTPUT_DIR.resolve())

print("\nImportant output files:")
print("- crop_model.joblib")
print("- confusion_matrix.png")
print("- correlation.png")
print("- feature_importance.png")
print("- model_comparison.png")
print("- feature_count_selection.png")
print("- feature_ranking.csv")
print("- model_cv_results.csv")
print("- feature_count_cv_results.csv")

print("\nCrop Recommendation System completed successfully.")