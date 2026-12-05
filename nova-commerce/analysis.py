#!/usr/bin/env python3
"""Nova Commerce marketing analysis from the recovered Google Sheet export.
Metrics per the project brief (Nova Commerce Marketing Doc, 2024-12-16):
CTR, conversion rate, CPC, CPA, ROAS by channel/campaign; demographics; time."""
import pandas as pd

df = pd.read_excel("data/Nova_Sheet.xlsx", sheet_name="Campaign_Data")
df = df.dropna(axis=1, how="all")
print("rows:", len(df), "cols:", list(df.columns))
print("campaigns:", df.Campaign_Name.nunique(), "| channels:", sorted(df.Marketing_Channel.dropna().unique()))
print("locations:", df.Location.nunique(), "| age groups:", sorted(df.Age_Group.dropna().unique()), "| genders:", sorted(df.Gender.dropna().unique()))
print("date range:", df.Start_Date.min(), "->", df.End_Date.max())
print("nulls:\n", df.isna().sum()[df.isna().sum() > 0])
print("anomalies: conversions>clicks:", int((df.Conversions > df.Clicks).sum()),
      "| clicks>impressions:", int((df.Clicks > df.Impressions).sum()),
      "| revenue<0:", int((df.Revenue_Generated < 0).sum()))

def metrics(g):
    imp, clk, conv = g.Impressions.sum(), g.Clicks.sum(), g.Conversions.sum()
    spend, rev = g.Total_Spend.sum(), g.Revenue_Generated.sum()
    return pd.Series({
        "records": len(g), "impressions": imp, "clicks": clk, "conversions": conv,
        "spend": spend, "revenue": rev,
        "CTR_%": 100 * clk / imp, "conv_rate_%": 100 * conv / clk,
        "CPC": spend / clk, "CPA": spend / conv, "ROAS": rev / spend,
    })

tot = metrics(df)
print("\nTOTALS:\n", tot.round(2).to_string())

ch = df.groupby("Marketing_Channel").apply(metrics, include_groups=False).sort_values("ROAS", ascending=False)
print("\nBY CHANNEL:\n", ch.round(2).to_string())

camp = df.groupby("Campaign_Name").apply(metrics, include_groups=False)
print("\nTOP CAMPAIGNS BY ROAS (records>=5):\n", camp[camp.records >= 5].sort_values("ROAS", ascending=False).head(8).round(2).to_string())
print("\nTOP CAMPAIGNS BY REVENUE:\n", camp.sort_values("revenue", ascending=False).head(8).round(2).to_string())
print("\nBOTTOM CAMPAIGNS BY ROAS (records>=5):\n", camp[camp.records >= 5].sort_values("ROAS").head(5).round(2).to_string())

for dim in ["Age_Group", "Gender", "Location"]:
    t = df.groupby(dim).apply(metrics, include_groups=False).sort_values("ROAS", ascending=False)
    print(f"\nBY {dim.upper()}:\n", t.round(2).to_string())

df["Start_Month"] = pd.to_datetime(df.Start_Date).dt.to_period("M")
tm = df.groupby("Start_Month").apply(metrics, include_groups=False)
print("\nMONTHLY (by campaign start):\n", tm.round(2).to_string())

# channel x age responsiveness (conv rate)
piv = df.groupby(["Marketing_Channel", "Age_Group"]).apply(
    lambda g: 100 * g.Conversions.sum() / g.Clicks.sum(), include_groups=False).unstack().round(1)
print("\nCONVERSION RATE % CHANNEL x AGE:\n", piv.to_string())

ch.to_csv("results/nova_by_channel.csv"); camp.to_csv("results/nova_by_campaign.csv"); tm.to_csv("results/nova_monthly.csv")
print("\nsaved results/nova_by_channel.csv results/nova_by_campaign.csv results/nova_monthly.csv")
