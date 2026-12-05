# Model Evaluation and Testing Evidence

## 1. Model Evaluation

I evaluated the models using a group-based train-validation split to reduce the risk of the same order appearing in both sets.

The validation set contained 2,237 orders, including 244 returned orders and 1,993 non-returned orders.

### Model Comparison

| Metric    | Logistic Regression  | Random Forest 
 
| Accuracy  |    72.91%            |   87.30% |
| Precision |    24.07%            |   38.51% |
| Recall    |    68.85%            |   27.46% |
| F1-score  |    35.67%            |   32.06% |
| ROC-AUC   |    78.17%            |   75.22% |
| PR-AUC    |    37.84%            |   29.39% |

### Random Forest Validation Results

The Random Forest model correctly classified approximately 87.30% of validation orders.

Its validation confusion matrix was:

                   | Predicted No Return | Predicted Return |
 
| Actual No Return |      1,886          |      107 |
| Actual Return    |      177            |       67 |

The overall classification error rate was approximately 12.70%.

However, the model missed 177 of the 244 actual returned orders. Its recall for returned orders was only 27.46%.

This shows that the model is better suited to initial risk ranking than automatic dispatch decisions.

## 2. API Testing

I built a prediction API using FastAPI and integrated the saved Random Forest pipeline.

I tested the `/predict` endpoint using a synthetic order record.

The API successfully returned:

- Return-risk score: 0.616
- Return-risk percentage: 61.6%
- Risk category: High
- Readable risk indicators based on order information

The API also loaded successfully and its Swagger documentation was accessible.

This was a successful functional smoke test using one synthetic record, not a large-scale API reliability test.

## 3. Known Limitations

- The validation recall is low, so many actual returns are missed.
- The validation results do not guarantee the same performance on the latest unseen orders.
- The displayed risk indicators are rule-based and are not direct explanations of the Random Forest prediction.
- The API has been tested with a synthetic example, but extensive load and edge-case testing has not been performed.
- The model should not automatically hold orders without further business validation.

## 4. Conclusion

The model training pipeline and prediction service are functioning in the tests performed.

However, the current Random Forest model has limitations in identifying actual returned orders. Further evaluation and threshold selection are needed before operational use.