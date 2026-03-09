from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pipelines.churn_intelligence_pipeline import ChurnIntelligencePipeline

app = FastAPI(title="Customer Churn Intelligence API")
pipeline = ChurnIntelligencePipeline()

class ChurnRiskRequest(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float

class ChurnRiskResponse(BaseModel):
    churn_probability: float
    explanation: str
    retention_strategy: str

@app.post("/predict", response_model=ChurnRiskResponse)
def predict_churn(request: ChurnRiskRequest):
    try:
        input_data = request.dict()
        result = pipeline.run(input_data)
        return ChurnRiskResponse(
            churn_probability=result["churn_probability"],
            explanation=result["explanation"],
            retention_strategy=result["retention_strategy"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
