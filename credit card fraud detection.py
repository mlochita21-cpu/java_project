import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectFromModel
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.svm import SVC

# Load dataset
data = pd.read_csv('creditcard.csv')

# Scale Amount
scaler = StandardScaler()
data['Scaled_Amount'] = scaler.fit_transform(data[['Amount']])
data = data.drop(['Time', 'Amount'], axis=1)

# Features and labels
X = data.drop('Class', axis=1)
y = data['Class']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Feature selection using RandomForest
rf = RandomForestClassifier(n_estimators=10, random_state=42)
rf.fit(X_train, y_train)

selector = SelectFromModel(rf, threshold='median', prefit=True)
X_train_selected = selector.transform(X_train)
X_test_selected = selector.transform(X_test)

# Train models
lr = LogisticRegression(max_iter=500)
lr.fit(X_train_selected, y_train)
y_pred_lr = lr.predict(X_test_selected)

rf_model = RandomForestClassifier(n_estimators=50, random_state=42)
rf_model.fit(X_train_selected, y_train)
y_pred_rf = rf_model.predict(X_test_selected)

gb = GradientBoostingClassifier()
gb.fit(X_train_selected, y_train)
y_pred_gb = gb.predict(X_test_selected)

svc = SVC(kernel='rbf', random_state=42)
svc.fit(X_train_selected, y_train)
y_pred_svc = svc.predict(X_test_selected)

# Evaluation function
def evaluate_model(y_true, y_pred, model_name):
    print(f"\nModel: {model_name}")
    print(f"Accuracy: {accuracy_score(y_true, y_pred):.4f}")
    print(f"Precision: {precision_score(y_true, y_pred, zero_division=0):.4f}")
    print(f"Recall: {recall_score(y_true, y_pred):.4f}")
    print(f"F1 Score: {f1_score(y_true, y_pred):.4f}")
    print(f"ROC AUC: {roc_auc_score(y_true, y_pred):.4f}")
    print(f"Confusion Matrix:\n{confusion_matrix(y_true, y_pred)}")

# Evaluate all models
evaluate_model(y_test, y_pred_lr, "Logistic Regression")
evaluate_model(y_test, y_pred_rf, "Random Forest")
evaluate_model(y_test, y_pred_gb, "Gradient Boosting")
evaluate_model(y_test, y_pred_svc, "Support Vector Classifier")

# Compute dynamic metrics
models = ["Logistic Regression", "Random Forest", "Gradient Boosting", "SVC"]
predictions = [y_pred_lr, y_pred_rf, y_pred_gb, y_pred_svc]

accuracy = [accuracy_score(y_test, p) for p in predictions]
precision = [precision_score(y_test, p, zero_division=0) for p in predictions]
recall = [recall_score(y_test, p) for p in predictions]
f1_scores = [f1_score(y_test, p) for p in predictions]
roc_auc = [roc_auc_score(y_test, p) for p in predictions]

# Plotting function
def plot_metric(metric_name, values, color, y_min, y_max):
    plt.figure(figsize=(8, 6))
    plt.bar(models, values, color=color, edgecolor='black', linewidth=1.2)
    plt.title(f'{metric_name} Comparison', fontsize=16)
    plt.ylabel(metric_name)
    plt.ylim(y_min, y_max)
    
    for i, val in enumerate(values):
        plt.text(i, val + 0.01, f"{val:.3f}", ha='center', fontsize=10)

    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

# Plot metrics
plot_metric("Accuracy", accuracy, "#FF6F61", 0.97, 1.0)
plot_metric("Precision", precision, "#6B5B95", 0.0, 1.0)
plot_metric("Recall", recall, "#88B04B", 0.0, 1.0)
plot_metric("F1 Score", f1_scores, "#F7CAC9", 0.0, 1.0)
plot_metric("ROC AUC", roc_auc, "#92A8D1", 0.5, 1.0)
