# Memo: Returns Risk Prediction

**To:** Ritu Deshpande, Head of D2C Operations, Kestrel Home  
**Subject:** Returns Risk Model – Results and Recommended Next Steps

## Decision

I built a machine learning model to estimate the likelihood of an order being returned before dispatch.

My recommendation is to use the model as an initial risk-ranking tool, not to automatically hold orders. The current Random Forest model is not reliable enough to make dispatch decisions on its own.

## Results

I trained and compared Logistic Regression and Random Forest using a validation set of 2,237 orders.

Random Forest achieved 87.30% accuracy, with 38.51% precision and 27.46% recall. Logistic Regression achieved lower accuracy of 72.91%, but better recall of 68.85%.

This means Random Forest misses many actual returns despite its higher accuracy. The model does not yet meet the requested 95% accuracy target.

## Financial Impact

According to the operations policy:

- Average additional cost per returned order: ₹1,150
- Cost per completed confirmation call: ₹45
- Returns prevented by the previous calling pilot: approximately 35% of returns that otherwise would have occurred on called orders.

For a called order with an estimated return probability of *p*, the illustrative expected net benefit is:

**(p × 35% × ₹1,150) − ₹45**

A call would have positive expected value when the estimated return probability is above approximately 11.18%, assuming the pilot result applies and the model probability is reliable.

However, this is a break-even calculation, not a confirmed monthly saving. The model's probability calibration and the actual effect of calls still need to be checked.

At 700 calls per month, the calling cost alone would be ₹31,500. I would not recommend calling every order.

## What I Recommend Next Week

1. Run a small confirmation-call pilot using a carefully selected group of higher-risk orders.
2. Compare return rates between called and comparable uncalled orders.
3. Track call costs, prevented returns and cancellations.
4. Avoid automatically holding orders based on model scores.
5. Give special consideration to Shield members because of their high lifetime value.
6. Review the model's recall and probability calibration before expanding its use.

## Limitations

The current Random Forest model has only 27.46% recall on the validation set. The API has been tested with a synthetic order, but it has not undergone extensive production testing.

The model should be improved and evaluated further before being used for operational decisions.

**Prepared by:** Abhishek Kumar Raj