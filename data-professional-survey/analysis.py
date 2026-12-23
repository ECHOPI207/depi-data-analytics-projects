#!/usr/bin/env python3
"""Data Professional Survey analysis (public dataset, 630 respondents,
collected by Alex The Analyst via LinkedIn/Twitter, 2022; raw file from
github.com/AlexTheAnalyst/Power-BI). Cleaning mirrors standard practice:
consolidate free-text roles/languages/countries, salary bands -> midpoints.
"""
import pandas as pd
import numpy as np

df = pd.read_excel("data/survey_raw.xlsx", sheet_name="Data Professional Survey")
print("rows:", len(df))
df.columns = [c.strip() for c in df.columns]
ren = {}
for c in df.columns:
    if c.startswith("Q6"):
        ren[c] = "Happy_" + c.split("(")[-1].rstrip(")").replace("/", "_").replace(" ", "_")
    elif c.startswith("Q"):
        ren[c] = c.split(" - ")[0]
df = df.rename(columns=ren)
print("columns:", [c for c in df.columns if c.startswith("Q")])

def clean_role(x):
    x = str(x)
    for k in ["Data Analyst", "Data Scientist", "Data Engineer", "Data Architect",
              "Database Developer", "Student/Looking/None"]:
        if k.lower() in x.lower():
            return k
    return "Other"

# Q5 is a radio list with a free-text "Other:..." escape. Substring matching cannot
# be used on it: "r" is inside "Other", so every single free-text answer was counted
# as R, and "JavaScript" contains both "Java" and "r". The answer is normalised and
# matched exactly instead.
LANGUAGES = {"python": "Python", "r": "R", "sql": "SQL", "javascript": "JavaScript",
             "java": "Java", "c/c++": "C/C++", "c": "C/C++", "c++": "C/C++"}


def clean_lang(x):
    """Map one Q5 answer to a language, or to Other.

    The "Other:" prefix is stripped and what follows is matched exactly, so a
    free-text answer only counts as a language when that is all it says. Several
    of the answers left in Other do mention SQL in a sentence ("Excel/SQL",
    "mostly work in SQL and its variants?"), so the SQL count is a floor rather
    than a point estimate; they are left in Other rather than read for intent.
    """
    text = str(x).strip()
    if text.lower().startswith("other:"):
        text = text.split(":", 1)[1].strip()
    return LANGUAGES.get(text.lower().strip().rstrip("."), "Other")

def clean_country(x):
    x = str(x)
    for k in ["United States", "India", "United Kingdom", "Canada"]:
        if k.lower() in x.lower():
            return k
    return "Other"

SAL = {"0-40k": 20, "41k-65k": 53, "66k-85k": 75.5, "86k-105k": 95.5,
       "106k-125k": 115.5, "125k-150k": 137.5, "150k-225k": 187.5, "225k+": 262.5}

df["Role"] = df["Q1"].apply(clean_role)
df["Language"] = df["Q5"].apply(clean_lang)
df["CountryC"] = df["Q11"].apply(clean_country)  # Q11 = country of residence
df["SalaryK"] = df["Q3"].astype(str).str.strip().map(SAL)
print("salary unmapped:", df.SalaryK.isna().sum(), "| bands:", df.Q3.value_counts().to_dict())

print("\nrespondents:", len(df), "| avg age:", round(df.Q10.mean(), 2), "| median age:", df.Q10.median())
print("gender:", df.Q9.value_counts(dropna=False).to_dict())
print("career switchers:", df.Q2.value_counts(dropna=False).to_dict())

role = df.groupby("Role").agg(n=("Role", "size"), avg_salary_k=("SalaryK", "mean"),
                              median_salary_k=("SalaryK", "median")).sort_values("avg_salary_k", ascending=False)
print("\nBY ROLE:\n", role.round(1).to_string())

ctry = df.groupby("CountryC").agg(n=("CountryC", "size"), avg_salary_k=("SalaryK", "mean")).sort_values("n", ascending=False)
print("\nBY COUNTRY:\n", ctry.round(1).to_string())

lang = df.Language.value_counts()
print("\nFAVORITE LANGUAGE:\n", lang.to_string())
print("\nLANGUAGE BY ROLE (% within role):")
print((pd.crosstab(df.Role, df.Language, normalize="index") * 100).round(1).to_string())

diff = df.Q7.value_counts(normalize=True).mul(100).round(1)
print("\nDIFFICULTY BREAKING INTO DATA (%):\n", diff.to_string())

hap_cols = [c for c in df.columns if c.startswith("Happy_")]
hap = df[hap_cols].mean().sort_values(ascending=False)
print("\nHAPPINESS (0-10 means):")
for c, v in hap.items():
    print(f"  {c}: {v:.2f}  (n={df[c].notna().sum()})")

edu = df.groupby("Q12").agg(n=("Q12", "size"), avg_salary_k=("SalaryK", "mean")).sort_values("avg_salary_k", ascending=False)  # Q12 = education
print("\nBY EDUCATION:\n", edu.round(1).to_string())

gen = df.groupby("Q9").agg(n=("Q9", "size"), avg_salary_k=("SalaryK", "mean"), median_salary_k=("SalaryK", "median"))
print("\nBY GENDER:\n", gen.round(1).to_string())

imp = df.Q8.value_counts(normalize=True).mul(100).round(1)
print("\nMOST IMPORTANT IN A JOB (%):\n", imp.to_string())

df["Industry"] = df.Q4.apply(lambda x: "Other" if str(x).startswith("Other") else str(x).strip())
ind = df.groupby("Industry").agg(n=("Industry", "size"), avg_salary_k=("SalaryK", "mean")).sort_values("n", ascending=False)
print("\nBY INDUSTRY:\n", ind.round(1).to_string())

role.to_csv("results/survey_by_role.csv"); ctry.to_csv("results/survey_by_country.csv")
lang.to_csv("results/survey_language.csv"); diff.to_csv("results/survey_difficulty.csv")
hap.to_csv("results/survey_happiness.csv"); edu.to_csv("results/survey_by_education.csv")
print("\nsaved result CSVs")
