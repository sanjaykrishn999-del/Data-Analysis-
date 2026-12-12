# Telco Customer Churn - Machine Learning Evaluation

## Evaluation Method

- 80% training / 20% test split
- Random state: 42
- Stratified target split
- Customer ID excluded
- Churn target excluded from features
- No model fitting was performed before the train/test split

## Model Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7970 | 0.6477 | 0.5160 | 0.5744 | 0.8423 |
| Decision Tree | 0.7282 | 0.4886 | 0.5160 | 0.5020 | 0.6602 |
| Random Forest | 0.7658 | 0.5509 | 0.6364 | 0.5906 | 0.8215 |

## Confusion Matrices

### Logistic Regression

- True negatives: 930
- False positives: 105
- False negatives: 181
- True positives: 193

### Decision Tree

- True negatives: 833
- False positives: 202
- False negatives: 181
- True positives: 193

### Random Forest

- True negatives: 841
- False positives: 194
- False negatives: 136
- True positives: 238

## Interpretation

- The model with the highest test ROC-AUC is **Logistic Regression**.
- ROC-AUC compares ranking ability across churn probabilities.
- Recall measures whether actual churners are identified.
- Precision measures whether predicted churners actually churn.
- These are held-out test metrics, not a guarantee of future performance.
- Logistic coefficients indicate direction and relative association for encoded features.
- Random Forest importance indicates model-based feature contribution, not causation.
