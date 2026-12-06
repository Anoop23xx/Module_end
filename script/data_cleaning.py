"""Data cleaning for the consumer lending EDA.

Run from the project directory, or import prepare_data in Jupyter.
Raw CSV files are never modified.
"""
from pathlib import Path
import pandas as pd


def load_data():
   applicants = pd.read_csv( "../Data/credit_risk_applicants.csv")
    previous = pd.read_csv("../Data/credit_risk_previous_loans.csv",
        usecols=["SK_ID_CURR", "SK_ID_PREV", "NAME_CONTRACT_STATUS",
                 "AMT_CREDIT", "DAYS_DECISION"])
    metadata = pd.read_csv("../Data/credit_risk_metadata.csv",
                           encoding="latin1")
    return applicants, previous, metadata




def clean_applicants(applicants):
    """Keep all applicant rows; convert unusable values to missing."""
    d = applicants.copy()
    d["AGE_YEARS"] = -d["DAYS_BIRTH"].where(d["DAYS_BIRTH"] < 0) / 365.25

    # 365243 is a special employment code, not a duration.
    d["EMPLOYMENT_SENTINEL"] = d["DAYS_EMPLOYED"] == 365243
    valid_days = d["DAYS_EMPLOYED"].where(d["DAYS_EMPLOYED"] <= 0)
    d["EMPLOYMENT_YEARS"] = -valid_days / 365.25

    # Avoid division by zero or negative income.
    income = d["AMT_INCOME_TOTAL"].where(d["AMT_INCOME_TOTAL"] > 0)
    d["CREDIT_INCOME_RATIO"] = d["AMT_CREDIT"] / income
    d["ANNUITY_INCOME_RATIO"] = d["AMT_ANNUITY"] / income

    # qcut: approximately equal numbers of customers in each group.
    d["INCOME_GROUP"] = pd.qcut(income, 5, duplicates="drop")
    d["CREDIT_GROUP"] = pd.qcut(d["AMT_CREDIT"], 5, duplicates="drop")
    # cut: fixed age boundaries.
    d["AGE_GROUP"] = pd.cut(d["AGE_YEARS"], [0, 25, 35, 45, 55, 65, 100])
    return d


def summarize_previous(previous):
    """One historical summary per current applicant ID."""
    p = previous.copy()
    p["REFUSED"] = (p["NAME_CONTRACT_STATUS"] == "Refused").astype(int)
    p["APPROVED"] = (p["NAME_CONTRACT_STATUS"] == "Approved").astype(int)

    history = p.groupby("SK_ID_CURR").agg(
        PREV_COUNT=("SK_ID_PREV", "size"),
        REFUSALS=("REFUSED", "sum"),
        APPROVALS=("APPROVED", "sum"),
        PREV_MEAN_CREDIT=("AMT_CREDIT", "mean"),
        LAST_DECISION=("DAYS_DECISION", "max")
    )
    history["REFUSAL_RATE"] = history["REFUSALS"] / history["PREV_COUNT"]
    return history.reset_index()


def prepare_data(applicants, previous):
    """Validate keys, clean the data and join customer-level history."""
    assert applicants["SK_ID_CURR"].is_unique, "Duplicate applicant IDs"
    assert previous["SK_ID_PREV"].is_unique, "Duplicate previous application IDs"
    assert applicants["SK_ID_CURR"].notna().all()
    assert previous["SK_ID_CURR"].notna().all()
    assert applicants["TARGET"].isin([0, 1]).all()

    d = clean_applicants(applicants)
    history = summarize_previous(previous)
    d = d.merge(history, on="SK_ID_CURR", how="left", validate="one_to_one")

    # A missing history is different from a known history with zero refusals.
    d["HAS_REFUSAL"] = (d["REFUSALS"] > 0).where(d["PREV_COUNT"].notna())
    assert len(d) == len(applicants)
    assert d["SK_ID_CURR"].is_unique
    assert d["TARGET"].sum() == applicants["TARGET"].sum()
    return d


if __name__ == "__main__":
    a, p, metadata = load_data()
    d = prepare_data(a, p)
    print("Applicants:", len(d))
    print("Employment sentinel:", d["EMPLOYMENT_SENTINEL"].sum())
    print("No matched loan history:", d["PREV_COUNT"].isna().sum())
    print("Payment difficulty rate:", round(d["TARGET"].mean() * 100, 2), "%")
