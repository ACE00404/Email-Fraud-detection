import pandas as pd

# Load the CSV file
df = pd.read_csv('Fraud_email_.csv')
print(df['Prediction'])
print("content" in df.columns)
