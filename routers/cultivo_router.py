from fastapi import APIRouter
from schemas.cultivo_schemas import CultivoData
from services.cultivo_service import cultivo_prediction


router = APIRouter()

@router.post("/predict")
async def cultivo_predict(data: CultivoData):
    
    prediction = cultivo_prediction(data)

    return{"prediction": prediction}