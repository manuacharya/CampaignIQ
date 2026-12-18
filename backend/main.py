from fastapi import FastAPI
from fastapi import HTTPException

from backend.schemas import ChatRequest
from backend.schemas import (
    CampaignInput,
    BatchCampaignInput
)

from backend.predictor import (
    predict_conversion,
    predict_batch
)


app = FastAPI(
    title="CampaignIQ API",
    description="Marketing Intelligence and Conversion Prediction API",
    version="1.1.0"
)


@app.get("/")
def home():
    return {
        "application": "CampaignIQ",
        "version": "1.1.0",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
def predict(data: CampaignInput):
    return predict_conversion(data.model_dump())


@app.post("/predict-batch")
def batch_prediction(data: BatchCampaignInput):

    records = [
        record.model_dump()
        for record in data.records
    ]

    results = predict_batch(records)

    return {
        "count": len(results),
        "predictions": results
    }

@app.post("/chat")
def chat(data: ChatRequest):

    messages = [
        message.model_dump()
        for message in data.messages
    ]

    if messages[-1]["role"] != "user":

        raise HTTPException(
            status_code=400,
            detail="The final message must be from the user."
        )

    try:

        from ai.assistant import ask_assistant

        return ask_assistant(messages)

    except Exception as e:

        print(
            "AI Assistant Error:",
            type(e).__name__
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "AI assistant request failed. "
                "Check Gemini configuration and "
                "the backend terminal."
            )
        )

@app.get("/explain/{customer_id}")
def explain(customer_id: int):

    from backend.explainer import explain_customer

    result = explain_customer(customer_id)

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Customer ID not found"
        )

    return result