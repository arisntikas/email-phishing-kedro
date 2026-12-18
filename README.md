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
We used Logistic Regression and Gradient Boosting to classify the emails as either phishing or legitimate.
We started with Logistic Regression because we were dealing with a binary classification problem. We also wanted to try Gradient Boosting to see if it could pick up patterns that Logistic Regression might miss.
The dataset was split into 70% training and 30% testing, using a random state of 42. We also used stratification to keep the proportion of phishing emails the same in both sets.

### Model Comparison
The first problem we noticed was the accuracy. Since most emails in the dataset were legitimate, a model could get 98.68% accuracy without detecting a single phishing email. This made accuracy a bit misleading, so we looked more closely at precision, recall and F1 score.

These were the results using the default classification threshold:

| Metric | Logistic Regression | Gradient Boosting |
|---|---:|---:|
| Accuracy | 98.7% | 98.7% |
| Precision | 1.000 | 0.798 |
| Recall | 0.000 | 0.038 |
| F1 Score | 0.001 | 0.072 |
| ROC-AUC | 0.704 | 0.821 |
| Average Precision | 0.034 | 0.158 |

The results weren't particularly good for either model.
Logistic Regression only caught 1 of the 2,085 phishing emails in the test set, while Gradient Boosting caught 79.
What was interesting was that Logistic Regression had a precision of 1.000. At first this looks like a perfect result, but it only predicted one email as phishing. It got that one right and missed the other 2,084.
Gradient Boosting was slightly better at finding phishing emails, but it was still missing most of them.

### Adjusting the Classification Threshold
We then tried changing the classification threshold because the default value of 0.50 wasn't detecting enough phishing emails. We used a separate validation set created from the training data and tested seven different thresholds between 0.01 and 0.70 for both models. Logistic Regression didn't handle the lower thresholds very well. Going from 0.02 to 0.01 detected another 984 phishing emails, but also gave us 65,481 more false positives. So basically 67 false alarms for every extra phishing email found.
Gradient Boosting gave us better results. The highest validation F1 score was 0.189 at a threshold of 0.10, so we tested that on the test set.

| Metric | Threshold 0.50 | Threshold 0.10 |
|---|---:|---:|
| Phishing emails detected | 79 | 324 |
| Phishing emails missed | 2,006 | 1,761 |
| False positives | 20 | 639 |
| Precision | 0.798 | 0.336 |
| Recall | 0.038 | 0.155 |
| F1 Score | 0.072 | 0.213 |

With the lower threshold, Gradient Boosting detected 324 phishing emails instead of 79, which is a decent improvement, but the number of false positives also went from 20 to 639. Even though we were catching more phishing emails, we were also incorrectly flagging a lot more legitimate ones.

### Final Model Selection
In the end, we went with Gradient Boosting using a threshold of 0.10, since this gave us the best F1 score on the validation set. It was better at detecting phishing emails than the default threshold, but the results still weren't good enough for something that would automatically block emails.
Out of 963 emails flagged as phishing, 639 were actually legitimate. On top of that, the model still missed 1,761 phishing emails.
We think it would make more sense to use this model to flag emails for manual review rather than automatically blocking them.
There's definitely room for improvement, especially if we could include more information about the emails themselves, such as their content and sender details.

## Kedro Pipeline
We split the project into three pipelines covering data processing, model training and evaluation, with eight nodes in total. We also wanted to make sure the project would work outside our original setup, so we created a fresh virtual environment and installed everything from the requirements file.
We then ran the full pipeline again to check that everything worked properly. It ran without any issues and gave us the same results as our modelling notebook.
![Kedro Pipeline](plots/04_kedro_pipeline.png)

## How to Run the Pipeline
1. Place `email_phishing_data.csv` inside `data/01_raw/`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the full pipeline: `kedro run`
4. Visualize the pipeline: `kedro viz`
