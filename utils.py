import pandas as pd

def load_data_preview():
    return pd.read_csv('data/water_synthetic.csv')

def detect_anomalies(df):
    # Placeholder logic for demo
    df['LeakBurstFlag'] = df['MonthlyConsumption'] > df['MonthlyConsumption'].mean() * 1.5
    df['TheftFlag'] = df['BilledConsumption'] < df['MonthlyConsumption'] * 0.8
    df['StoppageFlag'] = df['MonthlyConsumption'] == 0
    df['MissingFlag'] = df['MonthlyConsumption'].isna()
    return df[['CustomerID','Month','LeakBurstFlag','TheftFlag','StoppageFlag','MissingFlag']]

def compute_replacement_recommendations(df):
    # Simple example: recommend replacement if meter is zero or anomalies > threshold
    df['ReplaceMeter'] = (df['MonthlyConsumption'] < 1) | (df['LeakBurstFlag'])
    return df[['CustomerID','ReplaceMeter']]