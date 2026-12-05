# Kestrel Home – Returns Risk Submission




## 1. What did you build, and what business outcome does it move?

I built a machine learning pipeline to predict the likelihood of an order being returned before dispatch.

I used Random Forest for the final predictions and created a FastAPI service with a simple web dashboard where an employee can enter order details and receive a return-risk score with readable risk indicators.

The business objective is to help Kestrel identify potentially risky orders and consider targeted confirmation calls before dispatch.

The average additional cost of a return is ₹1,150. A completed confirmation call costs ₹45. The previous calling pilot prevented approximately 35% of returns that otherwise would have happened on called orders.

## 2. What score do you expect predictions.csv to get on the hidden outcomes, on which metric, and why that metric?

My estimated reference performance is a PR-AUC of approximately 0.294, based on the Random Forest validation results.

I selected PR-AUC as the main reference metric because the dataset is imbalanced: only 11.36% of training orders were returned. PR-AUC gives more useful information about performance on the returned-order class than accuracy alone.

The validation ROC-AUC was 0.752, and accuracy was 87.30%. These are validation results, not guaranteed hidden-test results.

I cannot know the actual hidden score before evaluation.

## 3. How do you know it works?

I used a group-based train-validation split with 2,237 validation orders.

The Random Forest validation results were:

- Accuracy: 87.30%
- Precision: 38.51%
- Recall: 27.46%
- F1-score: 32.06%
- ROC-AUC: 75.22%
- PR-AUC: 29.39%

The overall classification error rate was 12.70%.

The model missed 177 of the 244 actual returned orders. This is its main weakness.

I also tested the FastAPI prediction endpoint with a synthetic order. It returned a 61.6% estimated return risk, a High Risk category and rule-based risk indicators.

The frontend successfully communicated with the API and displayed the result.

This is functional testing, not extensive production or load testing.

## 4. Did you change, narrow, or push back on the client's ask?

Yes.

The original request was for at least 95% accuracy and automatic dispatch holds.

My Random Forest model achieved 87.30% accuracy and only 27.46% recall. I therefore do not recommend automatic order holds based on the current model.

I recommend using the scores for initial risk ranking and testing targeted confirmation calls instead.

This also avoids treating valuable Shield customers as ordinary high-risk orders without considering their lifetime value.

## 5. What is wrong with what you are handing us?

- Random Forest recall is low, so many actual returns are missed.
- The model's probability calibration has not been verified.
- The API has only been tested with a synthetic example.
- The displayed risk indicators are rule-based and are not direct explanations of the Random Forest model.
- Input validation and production-level error handling are limited.
- Delivery pincode is currently treated as a numeric feature, although it is better handled as a categorical value.
- The current validation split does not establish performance on a future time-based holdout.

## 6. What did you deliberately leave out, and why?

I did not implement automatic dispatch holds because the current model is not reliable enough for that decision.

I also left out more complex model experimentation and paid AI services to keep the solution simple and runnable without paid API keys.

I focused on a working prediction pipeline, a basic API and a frontend rather than building a larger application.

## 7. Anything you built or found that nobody asked for?

I added a simple dashboard with API connection status, risk indicators, a progress bar and a reset option.

I also included a business calculation to estimate when a confirmation call could become economically worthwhile.


## 8. What did you use AI for?

I used ChatGPT as a coding and learning assistant during the project.

It helped me understand preprocessing, feature engineering, model evaluation, FastAPI integration, frontend development and debugging.

I reviewed and ran the code during development. I did not use a paid model API inside the application.

No paid API calls were used by the prediction service.

I discarded approaches that would have added unnecessary complexity or required paid services.

**Screen recording:** [https://drive.google.com/file/d/1K7d4-gvw310F0Xta5M9LKKjc_o4JtSby/view?usp=drive_link]

## 9. Public Google Drive Link

[https://drive.google.com/drive/folders/1XCGePxF1k20Sog3P_g13esimtO--ri77?usp=drive_link]

## 10. Someone picks this up on Monday and you are unreachable. The three things they need to know.

1. Start the backend using `python -m uvicorn app.main:app --reload`.
2. Open the frontend using VS Code Live Server while the backend is running.
3. Treat the model output as a risk estimate only. Do not automatically hold orders based on the current model.

## 11. Honest hours spent

[18 hours]

## 12. GitHub Repository Link

https://github.com/abhi7988k/kestrel-returns-risk

## 13. What does one prediction cost, and what would a month cost at Kestrel's volume (about 700 orders a month)?

The application uses a locally loaded Scikit-learn model and does not make paid API calls.

- Direct paid API cost per prediction: ₹0
- Direct paid API cost for 700 predictions: ₹0 × 700 = ₹0 per month.

This excludes electricity, hardware, hosting and maintenance costs, which have not been measured.

The application has been tested locally and is not yet deployed on production infrastructure.

## Data Handling Note

The operations policy prohibits publishing customer and operational data to public repositories.

The requested predictions file contains order IDs and risk scores, which may constitute operational data. I have kept this restriction in mind and have not treated the assignment's public-repository request as permission to disclose restricted information.

The predictions file should be shared through an approved submission channel or published only if authorized under the applicable data-handling policy.