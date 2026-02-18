
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
from .model_loader import model_loader
import uvicorn

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Bug Report Classifier API", version="1.0")

class BugReport(BaseModel):
    title: str
    description: str

@app.on_event("startup")
async def startup_event():
    logger.info("Starting up and loading models...")
    # Trigger model loading
    _ = model_loader

@app.get("/")
def read_root():
    return {"message": "Bug Report Classifier API is running."}

@app.post("/predict")
def predict_bug(report: BugReport):
    try:
        logger.info(f"Received prediction request: {report.title}")
        result = model_loader.predict(report.title, report.description)
        logger.info(f"Prediction result: {result}")
        return result
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
