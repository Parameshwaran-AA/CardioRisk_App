# import pandas as pd
# import sqlite3
# import os

# # 1. Setup Paths
# csv_path = 'data/churn_data.csv'  # Ensure this matches your CSV name
# db_path = 'data/classification.db'

# # 2. Load Raw Data
# print(f"Loading raw data from {csv_path}...")
# df = pd.read_csv(csv_path)

# # Clean column names (lowercase, no spaces)
# df.columns = df.columns.str.lower().str.replace(' ', '_')

# # 3. NORMALIZE TO 3NF (Split into 3 Tables)
# print("Normalizing data into 3NF Schema...")

# # Create a Primary Key (Patient ID)
# df['patient_id'] = range(1001, 1001 + len(df))

# # Table 1: PATIENTS (Demographics)
# # Columns: patient_id, age, sex
# df_patients = df[['patient_id', 'age', 'sex']].copy()

# # Table 2: CLINICAL_DATA (Doctor's measurements)
# # Columns: patient_id, cp, trestbps, chol, fbs, restecg, thalch
# df_clinical = df[['patient_id', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalch']].copy()

# # Table 3: LAB_RESULTS (Test results & Target)
# # Columns: patient_id, exang, oldpeak, slope, ca, thal, num (target)
# df_labs = df[['patient_id', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'num']].copy()

# # 4. Save to SQLite
# print(f"Saving to {db_path}...")
# conn = sqlite3.connect(db_path)

# df_patients.to_sql('patients', conn, if_exists='replace', index=False)
# df_clinical.to_sql('clinical_data', conn, if_exists='replace', index=False)
# df_labs.to_sql('lab_results', conn, if_exists='replace', index=False)

# conn.close()
# print("SUCCESS! Database contains 3 tables: 'patients', 'clinical_data', 'lab_results'.")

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