from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output,model,Model_Version
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse
# import the ml model

app = FastAPI()

# pydantic model to validate incoming data
@app.get('/')
def read_root():
    return {"message": "Welcome to the Insurance Premium Prediction API"}
#machine readable
@app.get('/health')
def health_check():
    return {"status": "ok",
            "version": Model_Version,
            "model_loaded": model is not None
            }
@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input ={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    
    try:
        
        prediction = predict_output(user_input)
    
        return JSONResponse(status_code=200, content={'response': prediction})

    except Exception as e:
    
        return JSONResponse(status_code=500, content={'error': str(e)}) 