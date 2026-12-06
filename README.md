# Consumer Lending Risk Insights Through Data-Driven Analytics

## Project Overview

This project explores consumer lending data to understand which customer and loan characteristics are associated with repayment difficulties. The aim is to help a lending company identify potentially risky applications while avoiding unnecessary rejection of creditworthy customers.

The analysis uses Python, exploratory data analysis (EDA) and statistical hypothesis testing.

## Datasets

| File | Description |
| --- | --- |
| `credit_risk_applicants.csv` | 307,511 current loan applicants, with demographic, financial and credit information |
| `credit_risk_previous_loans.csv` | 1,670,214 previous loan application records |
| `credit_risk_metadata.csv` | Description of dataset variables |

`TARGET = 1` indicates recorded payment difficulties, while `TARGET = 0` indicates other cases. The term default rate is used as a shorthand for the payment-difficulty rate, not necessarily legal default.

The datasets are not included in this repository. Place the original CSV files in the `Data/` folder before running the notebook.

## Project Structure

```text
Credit_Risk_Revised_Submission/
├── Notebook/
│   └── credit_risk_eda.ipynb
├── script/
│   └── data_cleaning.py
├── Data/                       # Local datasets (not tracked)
├── Report/                     # Local reports (not tracked)
├── .gitignore
└── README.md
```

## Tools and Libraries

- Python 3 and JupyterLab
- Pandas and NumPy for data manipulation
- Matplotlib for visualization
- SciPy and Statsmodels for statistical tests

## Methodology

1. **Data understanding:** Inspect dataset dimensions, data types, missing values, duplicates and the target distribution.
2. **Data cleaning and feature engineering:** Handle invalid employment values, convert day offsets to years, create credit-to-income and annuity-to-income ratios, and group age, income and credit amounts. Retain genuine extreme values and use limited ranges for selected plots.
3. **Data integration:** Aggregate previous loan applications by customer ID before merging with the applicant dataset. Keep applicants without matched loan history.
4. **EDA:** Perform univariate, bivariate and multivariate analysis using histograms, box plots, bar charts, grouped and stacked bar charts, and scatter plots.
5. **Correlation and hypothesis testing:** Examine Pearson and Spearman correlations and test the observed relationships using statistical methods.
6. **Business recommendations:** Interpret the findings and suggest improvements to credit risk assessment.

## Key Findings

- 24,825 out of 307,511 applicants experienced payment difficulties, giving an overall rate of approximately **8.07%**.
- Among applicants with matched previous loan history, the payment-difficulty rate was **10.32%** for customers with at least one previous refusal, compared with **7.07%** for those without a recorded refusal.
- External credit scores showed the strongest individual associations with the target among the selected numerical variables, although these associations were modest.
- Annual income was highly skewed. The original mean income comparison was not statistically significant, showing why medians and outlier analysis are important.
- Education and gender showed statistical associations with payment difficulties. These findings are useful for descriptive analysis and fairness checks, not automatic rejection.

## Statistical Tests

The significance level used is 0.05.

| Test | Result |
| --- | --- |
| Independent two-sample Welch t-test (income) | p = 0.2325; fail to reject the null hypothesis |
| Chi-square test (gender) | p < 0.001; association observed |
| Chi-square test (education) | p < 0.001; association observed |
| Chi-square test (previous refusal) | p < 0.001; association observed |
| One-way ANOVA (external score across education groups) | p < 0.001; interpret cautiously due to unequal variances |
| Two-sample F-test (income variance) | Demonstration only; normality assumption violated |
| Two-proportion Z-test (previous refusal) | p < 0.001; higher rate in the previous-refusal group |
| One-proportion Z-test (illustrative 8% benchmark) | p = 0.0681; fail to reject the null hypothesis |

## Business Recommendations

- Consider external credit scores and verified repayment affordability when assessing risk.
- Review the reasons for previous loan refusals instead of automatically rejecting applicants.
- Request alternative income or credit documentation where information is incomplete.
- Conduct fairness checks and validate risk indicators on new data before setting approval thresholds or interest rates.

## How to Run

1. Clone or download this repository.
2. Create a `Data` folder in the project root and place the three original CSV files inside it.
3. Install the required libraries:

   ```bash
   pip install pandas numpy matplotlib scipy statsmodels jupyterlab
   ```

4. From the project root, launch JupyterLab:

   ```bash
   jupyter lab
   ```

5. Open `Notebook/credit_risk_eda.ipynb` and run all cells in order. The notebook imports the cleaning functions from `script/data_cleaning.py`.

   If the notebook retains its original download name, open `Notebook/credit_risk_eda_beginner.ipynb` instead.

The cleaning script can also be run separately from the project root:

```bash
python script/data_cleaning.py
```

## Limitations

This is an exploratory academic project, not a production credit scoring model. Missing data, incomplete loan histories and extreme income values can influence the results. Statistical association does not establish causation. The 8% benchmark is hypothetical because a verified industry benchmark was not supplied. ANOVA and the classical F-test also have assumption limitations.

## Deliverables

The project includes the EDA notebook and a separate data cleaning script. The detailed findings report, one-page executive summary and presentation are maintained separately for academic submission.
