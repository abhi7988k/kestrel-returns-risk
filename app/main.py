
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Kestrel Home Returns Risk API",
    description="Predicts the likelihood of an order being returned.",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the saved model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "return_risk_model.pkl"

model = joblib.load(MODEL_PATH)

# These are the exact 24 features used during model training
FEATURE_COLUMNS = [
    "sku",
    "sales_channel",
    "payment_mode",
    "discount_pct",
    "qty",
    "order_value_inr",
    "promised_delivery_days",
    "delivery_pincode",
    "is_gift",
    "customer_prior_orders",
    "customer_prior_returns",
    "source",
    "order_hour",
    "order_day",
    "order_month",
    "order_weekday",
    "city",
    "state",
    "shield_member",
    "customer_tenure_days",
    "family",
    "list_price_inr",
    "warranty_months",
    "product_age_days"
]


@app.get("/")
def home():
    return {
        "message": "Kestrel Home Returns Risk API is running"
    }


@app.post("/predict")
def predict_return(order: dict):

    # Check that all required features are provided
    missing_features = [
        feature for feature in FEATURE_COLUMNS
        if feature not in order
    ]

    if missing_features:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Missing required features",
                "missing_features": missing_features
            }
        )

    try:
        # Prepare one order for prediction
        input_df = pd.DataFrame(
            [{feature: order[feature] for feature in FEATURE_COLUMNS}]
        )

        # Get return probability
        score = float(model.predict_proba(input_df)[0][1])

        # Assign a risk category (initial thresholds)
        if score >= 0.50:
            risk_category = "High"
        elif score >= 0.25:
            risk_category = "Medium"
        else:
            risk_category = "Low"

        # Generate understandable context notes.
        # These are rule-based indicators, not SHAP explanations.
        reasons = []

        if order["customer_prior_returns"] > 0:
            reasons.append("Customer has previous returned orders.")

        if order["payment_mode"] == "cod":
            reasons.append("Order uses Cash on Delivery.")

        if order["discount_pct"] >= 30:
            reasons.append("Order has a relatively high discount.")

        if order["promised_delivery_days"] >= 7:
            reasons.append("Promised delivery time is relatively long.")

        if str(order["delivery_pincode"]) in ["0", "0.0", "000000"]:
            reasons.append("Delivery address may not have been captured.")

        if order["is_gift"] in ["Y", "y"]:
            reasons.append("Order is marked as a gift.")

        if order["shield_member"] in ["Y", "y"]:
            reasons.append("Customer is a Kestrel Shield member; consider their lifetime value.")

        if not reasons:
            reasons.append("No specific rule-based indicators were identified.")

        return {
            "return_risk_score": round(score, 4),
            "return_risk_percentage": round(score * 100, 2),
            "risk_category": risk_category,
            "reasons": reasons,
            "note": "Risk score is a model estimate, not a guarantee of return."
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Prediction failed: {str(error)}"
        )
