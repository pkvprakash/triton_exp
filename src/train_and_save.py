# train_and_save.py

import xgboost as xgb
import numpy as np

# 1. Define dataset parameters (150 features, 1000 samples)
N_FEATURES = 150
N_SAMPLES = 1000

# Generate dummy data
X = np.random.rand(N_SAMPLES, N_FEATURES)
# Target is a binary classification problem
y = np.random.randint(0, 2, size=N_SAMPLES)

# 2. Train the XGBoost Classifier
clf = xgb.XGBClassifier(
    n_estimators=1000,
    max_depth=9,
    use_label_encoder=False,
    eval_metric='logloss',
    tree_method='hist' # Good for CPU serving
)
clf.fit(X, y)

# 3. Save the model in the required JSON format
# Triton FIL backend typically looks for 'xgboost.json' by default
MODEL_FILENAME = "xgboost.json"
clf.save_model(MODEL_FILENAME)

print(f"XGBoost model saved successfully as {MODEL_FILENAME}. Number of features: {N_FEATURES}")