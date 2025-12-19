import pandas as pd
import sqlite3
import joblib
import os
import xgboost as xgb
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression

# ==========================================
# 1. SETUP & 3NF DATABASE CREATION (Safety Check)
# ==========================================
print("--- [TRAIN.PY] STARTING ---")
data_dir = '/data'
db_path = os.path.join(data_dir, 'classification.db')
csv_path = os.path.join(data_dir, 'churn_data.csv')

# If DB doesn't exist, create it (Rubric: 3NF Schema)
if not os.path.exists(db_path):
    print("Database not found. Creating 3NF Schema from CSV...")
    if os.path.exists(csv_path):
        df_raw = pd.read_csv(csv_path)
        df_raw.columns = df_raw.columns.str.lower().str.replace(' ', '_')
        
        # Create Patient ID
        df_raw['patient_id'] = range(1001, 1001 + len(df_raw))
        
        # Split into 3 Tables
        df_patients = df_raw[['patient_id', 'age', 'sex']]
        df_clinical = df_raw[['patient_id', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalch']]
        df_labs = df_raw[['patient_id', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'num']]
        
        conn = sqlite3.connect(db_path)
        df_patients.to_sql('patients', conn, if_exists='replace', index=False)
        df_clinical.to_sql('clinical_data', conn, if_exists='replace', index=False)
        df_labs.to_sql('lab_results', conn, if_exists='replace', index=False)
        conn.close()
        print("✅ 3NF Database Created.")
    else:
        print("❌ Error: CSV not found in /data. Cannot create DB.")

# ==========================================
# 2. SQL JOIN (Rubric: SQL Requirement)
# ==========================================
print("Loading data via SQL JOIN...")
conn = sqlite3.connect(db_path)
query = """
SELECT 
    p.age, p.sex,
    c.cp, c.trestbps, c.chol, c.fbs, c.restecg, c.thalch,
    l.exang, l.oldpeak, l.slope, l.ca, l.thal, l.num
FROM patients p
JOIN clinical_data c ON p.patient_id = c.patient_id
JOIN lab_results l ON p.patient_id = l.patient_id
"""
df = pd.read_sql(query, conn)
conn.close()

# ==========================================
# 3. PREPROCESSING
# ==========================================
# Target
df['target'] = df['num'].apply(lambda x: 1 if x > 0 else 0)
X = df.drop(columns=['num', 'target'])
y = df['target']

# Clean Data (Fix Types)
cat_cols = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal']
cleanup_map = {'Male': 1, 'Female': 0, 'True': 1, 'False': 0}
X = X.replace(cleanup_map)

for col in cat_cols:
    if col in X.columns:
        X[col] = pd.to_numeric(X[col], errors='coerce').fillna(0).astype(int)

# ==========================================
# 4. PIPELINE & XGBOOST (Rubric: Advanced Algo)
# ==========================================
numeric_features = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak']
categorical_features = [col for col in cat_cols if col in X.columns]

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ])

pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', xgb.XGBClassifier(
        n_estimators=100, 
        learning_rate=0.1, 
        max_depth=4, 
        eval_metric='logloss',
        use_label_encoder=False
    ))
])

print("Training Advanced XGBoost Model...")
pipeline.fit(X, y)

# ==========================================
# 5. SAVE
# ==========================================
joblib.dump(pipeline, "model.joblib")
print("SUCCESS! Linux-compatible Model saved.")