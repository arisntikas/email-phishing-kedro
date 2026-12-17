# email_phishing_kedro
# Email Phishing Detection Pipeline (Kedro)

## Project Goal & Motivation
This project builds a modular, end-to-end machine learning pipeline using **Kedro** to detect phishing emails from pre-extracted numerical features (`email_phishing_data.csv`). Accurate automated detection helps protect users and organizations from credential theft and social engineering attacks while minimizing false alarms on legitimate mail.

## Exploratory Data Analysis (EDA)

The dataset contains **524,846 rows and 9 columns** (8 numerical features plus the binary `label` target), with **zero missing values**.

### Key Findings
1. **Severe Class Imbalance:** Out of 524,846 emails, **517,897 (98.68%)** are legitimate (`0`) and only **6,949 (1.32%)** are phishing (`1`) — roughly a **75:1 ratio**. Standard accuracy is therefore misleading, making precision, recall, F1, and ROC-AUC essential evaluation metrics.
   ![Class Balance](plots/01_class_balance.png)

2. **Duplicate Rows & Feature Overlap:** The dataset contains **319,794 exact duplicate rows (60.93%)** and **320,443 duplicate feature rows (61.05%)**. Because the dataset stores pre-extracted numerical counts rather than raw text, many distinct emails naturally share identical feature vectors (e.g., short legitimate emails with zero links or urgent keywords). Notably, **649 rows** share identical feature values but carry opposite labels. To preserve the real-world feature distribution, original rows are retained in the main pipeline.
   ![Feature Distributions](plots/02_feature_distributions.png)

3. **Weak Linear Correlation & Multicollinearity:** All features exhibit near-zero linear correlation with `label` (ranging from `-0.02` to `+0.02`), explaining why non-linear models like Gradient Boosting outperform linear baselines such as Logistic Regression. Meanwhile, strong multicollinearity exists between `num_words` and `num_stopwords` (`1.00`), `num_words` and `num_spelling_errors` (`0.88`), and `num_links` and `num_unique_domains` (`0.62`).
   ![Correlation Matrix](plots/03_correlation_heatmap.png)

## Modeling & Evaluation
*(To be completed by Panos — model comparison, metrics, threshold tuning, and trade-offs.)*

## How to Run the Pipeline
1. Place `email_phishing_data.csv` inside `data/01_raw/`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the full pipeline: `kedro run`
4. Visualize the pipeline: `kedro viz`
