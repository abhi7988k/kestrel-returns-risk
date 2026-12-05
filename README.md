# Kestrel Home – Returns Risk Prediction

## About the Project

I built this project to predict which customer orders are more likely to be returned at Kestrel Home.

The idea is to help the operations team identify potentially risky orders before dispatch, so they can take appropriate action instead of waiting for a return to happen.

## What I Worked On

- Explored the order, customer and product datasets.
- Checked missing values and duplicate records.
- Cleaned and prepared the data for machine learning.
- Created new features from order dates and customer information.
- Combined customer and product details with order data.
- Trained and compared two classification models.
- Generated return-risk scores for the test orders.

## Tools and Technologies

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- Jupyter Notebook

## Models and Results

I trained two models and compared their performance.

| Model | Accuracy | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 72.91% | 68.85% | 35.67% | 0.782 |
| Random Forest | 87.30% | 27.46% | 32.06% | 0.752 |

Random Forest gave better accuracy, but Logistic Regression was better at identifying actual returned orders.

Since the dataset contains more non-returned orders than returned orders, accuracy alone does not give the complete picture.

## What I Learned from the Results

One important thing I noticed is that a model with higher accuracy does not always identify more returned orders.

For this reason, I also compared recall, F1-score and ROC-AUC instead of selecting a model based only on accuracy.

## Business Suggestions

Based on my analysis, I would suggest:

- Using risk scores to identify orders that may need additional attention.
- Trying confirmation calls for selected high-risk orders before dispatch.
- Being careful when taking action on Shield members because they are valuable long-term customers.
- Monitoring the model before using it for actual business decisions.

I would not recommend automatically holding orders based only on the current model predictions.

## Project Structure

```text
kestrel-returns-risk/
├── notebooks/
│   └── 01_data_analysis.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Open the notebook:

```bash
jupyter notebook
```

4. Open `notebooks/01_data_analysis.ipynb`.

Note: The original dataset files are not included in this repository.

## Author

Abhishek Kumar Raj