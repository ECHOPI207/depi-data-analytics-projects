#!/usr/bin/env python3
"""Generate the full varied chart set for the four case studies."""
import json
from chartlib import *

# ================= CHURN =================
donut("churn_donut", "Overall churn", "IBM Telco Customer Churn · 7,032 customers analysed",
      ["Retained", "Churned"], [5163, 1869], center="26.6%\nchurn",
      footnote="Churned customers hold 30.5% of monthly revenue (see revenue chart).")
bars("churn_contract", "Churn by contract type", "The strongest single retention lever in the data",
     ["Month-to-month (n=3,875)", "One year (n=1,472)", "Two year (n=1,685)"], [42.7, 11.3, 2.8],
     footnote="Each commitment step roughly quarters churn. Month-to-month customers are 89% of all churners.")
line("churn_tenure_curve", "Churn risk decays with tenure", "Share of customers who left, by months with the company",
     ["0–6m", "7–12m", "13–24m", "25–48m", "49m+"], {"Churn rate (%)": [53.3, 35.9, 28.7, 20.4, 9.5]},
     ylabel="Churn rate (%)", footnote="Risk decays monotonically — onboarding quality in months 0–6 is a retention variable.")
hist("churn_tenure_hist", "Customer base by tenure", "How many customers sit in each tenure band (7,032 analysed)",
     ["0–6m", "7–12m", "13–24m", "25–48m", "37–48m", "49–60m", "61–72m"], [1360, 698, 1047, 876, 748, 820, 1483],
     xlabel="Tenure (months)", footnote="The largest, riskiest cohort is the newest: 1,360 customers in their first six months.")
bars("churn_payment", "Churn by payment method", "Manual payment is a churn marker",
     ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"], [45.3, 19.2, 16.7, 15.3],
     footnote="Electronic-check payers leave at 3× the rate of automatic card payers.")
bars("churn_internet", "Churn by internet service", "Premium fiber without premium support is the risk combination",
     ["Fiber optic", "DSL", "No internet service"], [41.9, 19.0, 7.4],
     footnote="Fiber customers churn at 41.9% — price without protection. See the services chart.")
grouped("churn_services_paired", "Support services halve churn", "Churn rate with vs without each service",
        ["Online\nsecurity", "Tech\nsupport", "Online\nbackup", "Device\nprotection"],
        {"Without service": [41.8, 41.6, 39.9, 39.1], "With service": [14.6, 15.2, 21.6, 22.5]},
        footnote="Every protective service shows the same pattern. Streaming add-ons do not (engagement without dependence).")
bars("churn_servicecount", "Churn by number of subscribed services", "Bundling protects — up to a point",
     ["0 services", "3 services", "2 services", "4 services", "5 services", "6 services", "1 service", "7 services", "8 services"],
     [43.8, 36.5, 32.9, 31.4, 25.6, 22.6, 21.2, 12.4, 5.3],
     footnote="8-service customers churn at 5.3%. The 1-service dip is the no-internet group (7.4% churn).")
bars("churn_charges", "Churn by monthly-charge quartile", "Q1 = lowest bills · price without protection churns",
     ["Q3", "Q4 (highest)", "Q2", "Q1 (lowest)"], [37.5, 32.9, 24.6, 11.3],
     footnote="The top quartile eases because it holds many bundled, protected customers.")
grouped("churn_demographics", "Household stability protects", "Paired segment churn rates",
        ["Senior\ncitizen", "Partner", "Dependents", "Paperless\nbilling"],
        {"Risk profile": [41.7, 33.0, 31.3, 33.6], "Protected profile": [23.7, 19.7, 15.5, 16.4]},
        footnote="Risk profile = senior / no partner / no dependents / paperless. Gender is a null (27.0% vs 26.2%).")
donut("churn_revenue", "Monthly revenue at risk", "Sum of monthly charges by outcome",
      ["Retained", "Churned"], [316530, 139131], center="30.5%\nat risk",
      footnote="Churned customers are worth more per head ($74.4/mo) than retained ones ($61.3/mo).")
_r = json.load(open("/home/hatch/workspace/depi-review/churn/roc.json"))
roc("churn_roc", "Model discrimination (ROC curve)", "Logistic regression · held-out 25% (n=1,758)", _r["fpr"], _r["tpr"], _r["auc"],
    footnote="AUC 0.841: the model ranks a random churner above a random retained customer 84% of the time.")
diverging("churn_coefs", "What drives the model", "Logistic-regression log-odds coefficients (top drivers)",
          ["Month-to-month contract", "Fiber optic internet", "StreamingTV subscribed", "No online security", "DSL internet", "Two-year contract"],
          [0.69, 0.63, 0.27, 0.25, -0.49, -0.71],
          footnote="The model independently rediscovers the descriptive ranking: contract first, fiber second.")
grouped("churn_metrics", "Model quality by class", "Held-out test set · default 0.5 threshold",
        ["Retained", "Churned"], {"Precision": [85, 65], "Recall": [89, 58], "F1": [87, 61]},
        footnote="At this threshold the model catches 58% of churners; 65% of flagged customers truly churn.")

# ================= HR =================
donut("hr_leavers_donut", "Leavers by department", "237 leavers of 1,470 employees (16.12%)",
      ["Sales", "Technology", "Human Resources"], [92, 133, 12], center="237\nleavers",
      footnote="Technology contributes most leavers by volume; Sales has the highest rate (20.6%).")
bars("hr_department", "Attrition by department", "Sales loses one in five employees (report 05)",
     ["Sales (n=446)", "Human Resources (n=63)", "Technology (n=961)"], [20.6, 19.0, 13.8],
     footnote="HR's rate rests on only 63 employees — treat as indicative.")
grouped("hr_overtime_dept", "Overtime load does not explain the department gap", "Overtime share vs attrition rate, by department (reports 20, 05)",
        ["Sales", "Technology", "Human Resources"],
        {"Working overtime (%)": [28.7, 28.2, 27.0], "Attrition (%)": [20.6, 13.8, 19.0]},
        footnote="Load is uniform (27–29%) while attrition differs by 6.8 points — Sales needs a department-level diagnosis.")
line("hr_promo_curve", "Attrition by years since promotion", "Risk peaks at the decision point, then decays (report 11)",
     ["0y", "1y", "2y", "3y", "4y"], {"Attrition (%)": [37.9, 24.6, 10.0, 12.0, 7.5]},
     ylabel="Attrition (%)", footnote="37.9% leave in the promotion-decision year. Transparent criteria and timelines target exactly this window.")
line("hr_manager_curve", "Attrition by years with current manager", "The first year with a new manager is decisive (report 12)",
     ["0y", "1y", "2y", "3y", "4y"], {"Attrition (%)": [27.3, 17.5, 13.1, 8.6, 3.9]},
     ylabel="Attrition (%)", footnote="27.3% → 3.9% over four years: structured first-year support (30/60/90-day check-ins) is the intervention.")
bars("hr_travel", "Attrition by business-travel frequency", "A clean dose-response (report 04)",
     ["Frequent traveller", "Some travel", "No travel"], [24.9, 15.0, 8.0],
     footnote="Each step of travel load adds roughly 8 points of attrition risk.")
bars("hr_stock", "Attrition by stock-option level", "Any participation beats none (report 09)",
     ["Level 0 (none)", "Level 3", "Level 1", "Level 2"], [24.4, 17.6, 9.4, 7.6],
     footnote="Level 0 → 1 coincides with a step-change (24.4% → 9.4%). Level 3 is a small group — do not over-read.")
bars("hr_salary_edu", "Mean salary by education", "USD · education pays in steps (report 22)",
     ["Doctorate", "Masters", "Bachelors", "High school", "No formal qualifications"], [154.3, 117.6, 115.4, 105.2, 95.0],
     unit="k", footnote="The doctorate premium is large; the broad workforce sits between $95k and $118k.")
bars("hr_salary_dept", "Median salary by department", "USD · Sales pays most yet loses most (report 06)",
     ["Sales", "Human Resources", "Technology"], [88.0, 70.4, 64.9], unit="k",
     footnote="Pay level alone is not retaining Sales staff — the case against across-the-board raises as the primary lever.")
bars("hr_roles_salary", "Highest-paid job roles (mean salary)", "USD thousands (report 07)",
     ["HR Manager", "Analytics Manager", "Manager", "HR Business Partner", "Engineering Manager", "ML Engineer", "Senior Software Eng.", "Sales Executive"],
     [449.3, 346.5, 317.5, 314.0, 286.3, 130.2, 126.2, 117.2], unit="k",
     footnote="Pay concentrates in management; attrition risk sits in the broad base below.")
grouped("hr_state_gender", "Attrition by state and gender", "Small differences — context, not levers (reports 02, 01)",
        ["California", "Illinois", "New York"], {"State attrition (%)": [17.5, 14.8, 13.8]},
        footnote="Gender: Male 17.5% · Female 15.4% · Non-Binary 15.3%. All dwarfed by overtime (30.5% vs 10.4%).")
bars("hr_overtime_main", "The overtime effect", "Attrition with vs without overtime (report 19) · ×2.9 risk",
     ["Working overtime", "Not working overtime"], [30.5, 10.4],
     footnote="A 20.1-point gap — the largest single effect in the project. Overtime pay premium is only ≈2.5% ($114,953 vs $112,168).")

# ================= NOVA =================
funnel("nova_funnel", "Campaign funnel", "Nova Commerce · 2,000 campaign records",
       ["Impressions", "Clicks", "Conversions"], [145.3, 73.0, 36.7],
       ["", "CTR 50.2%", "Conversion 50.3%"],
       footnote="Programme-dataset rates — use for relative comparisons between segments, not market benchmarks.")
grouped("nova_channel_dual", "Channel economics: return vs acquisition cost", "ROAS (left decision) and CPA (right decision) by channel",
        ["Email", "Influencer", "Paid Ads", "Social Media"], {"ROAS": [2.62, 2.61, 2.61, 2.56]},
        unit="", footnote="ROAS clusters tightly (2.56–2.62). CPA separates them: Paid Ads 0.38 (cheapest) vs Email 0.45.")
bars("nova_cpa", "Cost per conversion by channel", "Paid Ads buys conversions cheapest",
     ["Email", "Influencer Marketing", "Paid Ads"], [0.45, 0.40, 0.38], unit="",
     footnote="Email's higher CPA is offset by higher revenue per conversion (ROAS 2.62) — a quality, not efficiency, strength.")
scatter("nova_campaign_scatter", "Campaigns: efficiency vs scale", "Bubble size = spend · top-right is the ideal corner",
        [2.52, 2.53, 2.70, 2.58, 2.71, 2.57], [5.90, 5.90, 7.10, 6.92, 6.11, 6.53],
        ["Bundle Bonanza", "Cust. Appreciation", "Exclusive Access", "Fresh Finds", "Shop Smart", "Trending Now"],
        sizes=[233.8, 232.7, 263.4, 268.5, 226.0, 254.0], xlabel="ROAS (revenue ÷ spend)", ylabel="Revenue (millions)",
        footnote="Shop Smart: best efficiency. Exclusive Access: best scale at near-best efficiency. Bottom-left pair: rework or retire.")
line("nova_monthly_line", "Monthly ROAS is stable — no seasonality to chase", "By campaign start month · shaded band = full range 2.45–2.71",
     ["Oct 22", "Nov", "Dec", "Jan 23", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
     {"ROAS": [2.45, 2.57, 2.58, 2.57, 2.71, 2.69, 2.53, 2.53, 2.65, 2.70, 2.52]},
     ylabel="ROAS", band=(2.45, 2.71), fmt="{:.2f}",
     footnote="Variation is noise-level. Budget timing should follow campaign readiness, not the calendar.")
dual("nova_age_dual", "Age segments: conversion vs acquisition cost", "Bars = conversion rate · line = CPA (lower is cheaper)",
     ["18–24", "25–34", "35–44", "45–54", "55+"], [51.0, 50.3, 51.3, 50.6, 48.1], [0.38, 0.41, 0.37, 0.39, 0.48],
     "Conversion rate (%)", "CPA", footnote="35–44 is the sweet spot (51.3%, CPA 0.37). 55+ costs 30% more per conversion.")
heatmap("nova_heatmap", "Conversion rate by channel × age (%)", "The Email × 55+ cell (41.8%) is the clear outlier",
        ["Email", "Influencer", "Paid Ads", "Social Media"], ["18–24", "25–34", "35–44", "45–54", "55+"],
        [[52.4, 47.0, 51.7, 49.0, 41.8], [52.3, 50.8, 51.3, 50.2, 50.2], [53.1, 48.8, 54.3, 50.3, 48.3], [47.2, 54.9, 47.7, 53.0, 51.6]],
        footnote="Cut or rebuild Email to 55+. Paid Ads × 35–44 (54.3%) is the strongest cell.")
bars("nova_location", "ROAS by location", "Deva returns best; Mediaș converts worst (47.8%)",
     ["Deva", "Pitești", "Brăila", "Alba Iulia", "Mediaș"], [2.67, 2.62, 2.60, 2.57, 2.55], unit="",
     footnote="Modest spread — tilt marginal spend to Deva/Brăila and diagnose Mediaș creative fit.")
grouped("nova_gender", "Gender: a small, non-actionable gap", "Conversion rate and ROAS by gender",
        ["Female", "Male"], {"Conversion (%)": [51.6, 49.1], "ROAS ×20 (scaled)": [52.4, 51.6]},
        footnote="CPA identical (0.40). Gender is not a targeting lever in this data.")
bars("nova_spendrev", "Spend vs revenue by campaign", "Revenue (millions) against spend (millions)",
     ["Exclusive Access", "Fresh Finds", "Trending Now", "Shop Smart", "Bundle Bonanza", "Cust. Appreciation"],
     [7.10, 6.92, 6.53, 6.11, 5.90, 5.90], unit="M",
     footnote="Spend per campaign: Exclusive 2.63M · Fresh 2.69M · Trending 2.54M · Shop Smart 2.26M · Bundle 2.34M · Appreciation 2.33M.")

# ================= SURVEY =================
donut("survey_roles_donut", "Respondents by role", "630 data professionals · analyst-heavy community sample",
      ["Data Analyst", "Student/Looking", "Other", "Data Engineer", "Data Scientist", "Database Dev.", "Data Architect"],
      [383, 90, 83, 38, 28, 5, 3], center="630",
      footnote="Averages describe this analyst-heavy population; small roles (Architect n=3) are indicative only.")
bars("survey_salary_role", "Average salary by role", "USD thousands · salary-band midpoints",
     ["Data Scientist (n=28)", "Data Engineer (n=38)", "Data Architect (n=3*)", "Other (n=83)", "Data Analyst (n=383)", "Database Developer (n=5*)", "Student/Looking (n=90)"],
     [91.1, 66.1, 63.7, 59.8, 55.5, 33.2, 26.6], unit="k",
     footnote="The scientist premium over analysts is ≈ $36k. *Small-n roles indicative only.")
bars("survey_country", "Average salary by country", "USD thousands · geography prices the same skills differently",
     ["United States (n=261)", "Canada (n=32)", "United Kingdom (n=40)", "Other (n=224)", "India (n=73)"],
     [79.1, 67.8, 46.4, 32.0, 29.9], unit="k",
     footnote="US average is 2.6× India's — price expectations by market, not global headlines.")
bars("survey_education", "Average salary by education", "USD thousands · the Masters step is the well-populated jump",
     ["PhD (n=5*)", "Masters (n=192)", "Bachelors (n=329)", "High School (n=36)", "Associates (n=16)"],
     [132.2, 61.2, 49.6, 47.7, 43.0], unit="k", footnote="*PhD cell (n=5) indicative. Masters–Bachelors gap: +$11.6k.")
bars("survey_industry", "Average salary by industry", "USD thousands · industries with n ≥ 20",
     ["Healthcare (n=84)", "Finance (n=97)", "Education (n=38)", "Other (n=205)", "Tech (n=150)", "Telecommunication (n=22)"],
     [64.2, 57.7, 55.0, 53.9, 48.3, 40.3], unit="k",
     footnote="Data pay follows the employing sector's margins — healthcare and finance out-pay tech here.")
donut("survey_language_donut", "Favourite programming language", "Python is the field's default",
      ["Python", "R", "C/C++", "Java"], [421, 201, 7, 1], center="66.8%\nPython",
      footnote="Everything else combined is 8 of 630 respondents.")
stacked100("survey_lang_role", "Language preference by role", "Share within each role (%)",
           ["Data\nScientist", "Data\nEngineer", "Data\nAnalyst", "Student/\nLooking", "Other"],
           {"Python": [78.6, 76.3, 66.8, 63.3, 61.4], "R": [21.4, 23.7, 31.9, 36.7, 34.9], "Other": [0, 0, 1.3, 0, 3.6]},
           footnote="Python leads everywhere; R concentrates in analyst and statistics-leaning work.")
bars("survey_happiness", "Happiness at work (0–10)", "Mean score per dimension · people like the work, not the pay",
     ["Coworkers", "Work/life balance", "Learning new things", "Management", "Upward mobility", "Salary"],
     [5.86, 5.74, 5.61, 5.33, 4.76, 4.27], unit="",
     footnote="Salary (4.27) and upward mobility (4.76) are the deficits — matching the job-change reasons below.")
bars("survey_move", "Top reason to change jobs", "Share naming each factor first",
     ["Better salary", "Remote work", "Good work/life balance", "Good culture", "Other"], [47.1, 20.2, 18.6, 8.6, 5.5],
     footnote="The ranking mirrors the happiness deficits: pay first, flexibility second.")
donut("survey_difficulty_donut", "Difficulty breaking into data", "Perceived entry difficulty · 630 respondents",
      ["Neither easy nor difficult", "Difficult", "Easy", "Very difficult", "Very easy"], [269, 156, 134, 44, 27],
      center="25.6%\nfound it\neasy", footnote="31.8% found entry difficult or very difficult — contested, but permeable (see switchers).")
hist("survey_salary_hist", "Salary-band distribution", "Respondents per salary band · 43.7% sit in the lowest band",
     ["0–40k", "41–65k", "66–85k", "86–105k", "106–125k", "125–150k", "150–225k", "225k+"],
     [275, 149, 93, 52, 29, 17, 13, 2], xlabel="Current yearly salary (USD band)",
     footnote="The low-band mass anchors most averages — medians matter more than means here.")
hist("survey_age_hist", "Age distribution of respondents", "Mean age 29.87 · median 28",
     ["15–19", "20–24", "25–29", "30–34", "35–39", "40–44", "45–49", "50–59"], [4, 125, 237, 140, 63, 39, 9, 11],
     xlabel="Age (years)", footnote="A young sample: 58% are under 30 — satisfaction and pay patterns skew early-career.")
donut("survey_switch_donut", "Career switchers into data", "Q2: Did you switch careers into Data?",
      ["Switched into data", "Started in data"], [372, 258], center="59.0%\nswitchers",
      footnote="The field absorbs switchers at scale — typically at analyst-level entry pay.")
print("ALL CHARTS DONE")
