#!/usr/bin/env python3
"""Customer churn analysis on the IBM Telco Customer Churn public dataset
(7,043 customers; source: github.com/IBM/telco-customer-churn-on-icp4d,
also Kaggle blastchar/telco-customer-churn). Descriptive drivers + logistic
regression benchmark."""
import pandas as pd
import numpy as np

df = pd.read_csv("data/telco_churn.csv")
print("rows:", len(df), "cols:", len(df.columns))
df["TotalCharges"] = pd.to_numeric(df.TotalCharges, errors="coerce")
print("TotalCharges blanks coerced to NaN:", int(df.TotalCharges.isna().sum()), "(all tenure=0:",
      bool((df.loc[df.TotalCharges.isna(), "tenure"] == 0).all()), ")")
df = df.dropna(subset=["TotalCharges"]).copy()
df["Churned"] = (df.Churn == "Yes").astype(int)
print(f"analysis rows: {len(df)}  churn rate: {100*df.Churned.mean():.2f}%  churned: {df.Churned.sum()}")

def rate(col):
    t = df.groupby(col).Churned.agg(["size", "mean"])
    t["churn_%"] = (100 * t["mean"]).round(1)
    return t.sort_values("churn_%", ascending=False)

for col in ["Contract", "InternetService", "PaymentMethod", "SeniorCitizen", "Partner",
            "Dependents", "PaperlessBilling", "gender", "OnlineSecurity", "TechSupport",
            "OnlineBackup", "DeviceProtection", "StreamingTV", "StreamingMovies", "PhoneService", "MultipleLines"]:
    print(f"\n{col}:\n", rate(col).to_string())

df["TenureBand"] = pd.cut(df.tenure, [-1, 6, 12, 24, 48, 100], labels=["0-6m", "7-12m", "13-24m", "25-48m", "49m+"])
print("\nTenureBand:\n", rate("TenureBand").to_string())

df["ChargeBand"] = pd.qcut(df.MonthlyCharges, 4, labels=["Q1 low", "Q2", "Q3", "Q4 high"])
print("\nMonthlyCharges quartile:\n", rate("ChargeBand").to_string())

svc = ["PhoneService", "MultipleLines", "OnlineSecurity", "OnlineBackup", "DeviceProtection",
       "TechSupport", "StreamingTV", "StreamingMovies"]
df["ServiceCount"] = sum((df[c] == "Yes").astype(int) for c in svc)
print("\nServiceCount:\n", rate("ServiceCount").to_string())

rev = df.groupby("Churned").MonthlyCharges.sum()
print(f"\nMonthly revenue: retained {rev[0]:,.0f} | churned {rev[1]:,.0f} ({100*rev[1]/rev.sum():.1f}% of monthly revenue lost)")

# Logistic regression benchmark
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score, accuracy_score, classification_report

X = df.drop(columns=["customerID", "Churn", "Churned", "TenureBand", "ChargeBand", "ServiceCount"])
y = df.Churned
cat = X.select_dtypes(include="object").columns.tolist()
num = [c for c in X.columns if c not in cat]
pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat)], remainder="passthrough")
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
model = Pipeline([("pre", pre), ("lr", LogisticRegression(max_iter=1000, C=1.0))]).fit(Xtr, ytr)
pred, prob = model.predict(Xte), model.predict_proba(Xte)[:, 1]
print(f"\nLogistic regression: AUC {roc_auc_score(yte, prob):.3f}  accuracy {accuracy_score(yte, pred):.3f}")
print(classification_report(yte, pred, target_names=["retained", "churned"]))
names = model.named_steps["pre"].get_feature_names_out()
coefs = pd.Series(model.named_steps["lr"].coef_[0], index=names).sort_values(key=abs, ascending=False)
print("Top drivers (log-odds):\n", coefs.head(12).round(2).to_string())

rate("Contract").to_csv("results/churn_by_contract.csv")
rate("TenureBand").to_csv("results/churn_by_tenure.csv")
rate("InternetService").to_csv("results/churn_by_internet.csv")
coefs.to_csv("results/churn_model_coefficients.csv")
print("\nsaved result CSVs")
