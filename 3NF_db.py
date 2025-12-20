import pandas as pd
import sqlite3
import os

# 1. Setup Paths
csv_path = 'data/churn_data.csv' 
db_path = 'data/classification.db'

# 2. Load and Clean
df = pd.read_csv(csv_path)
df.columns = df.columns.str.lower().str.replace(' ', '_')
df['patient_id'] = range(1001, 1001 + len(df))

# 3. Save with SPECIFIC TABLE NAMES
conn = sqlite3.connect(db_path)

# Table 1: patients
df[['patient_id', 'age', 'sex']].to_sql('patients', conn, if_exists='replace', index=False)

# Table 2: clinical_data (MAKE SURE THIS MATCHES THE QUERY)
df[['patient_id', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalch']].to_sql('clinical_data', conn, if_exists='replace', index=False)

# Table 3: lab_results
df['target'] = df['num'].apply(lambda x: 1 if x > 0 else 0)
df[['patient_id', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target']].to_sql('lab_results', conn, if_exists='replace', index=False)

conn.close()
print("✅ Database created. Tables: patients, clinical_data, lab_results")
