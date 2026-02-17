# Insurance Premium Prediction API

## Overview

This is a **FastAPI-based machine learning application** that predicts insurance premium categories based on user demographics and health information. The API uses a trained machine learning model to classify insurance premiums into different categories (Low, Medium, High, etc.) with confidence scores.

## Features

- 🔮 **Premium Prediction**: Predicts insurance premium categories based on user input
- 📊 **Confidence Scoring**: Returns model confidence for predictions
- 📈 **Probability Distribution**: Provides probability scores for all possible premium categories
- ✅ **Data Validation**: Robust input validation using Pydantic models
- 🏥 **Health Check**: Built-in health check endpoint for monitoring
- 🚀 **Fast & Scalable**: Built with FastAPI for high performance

## Project Structure

```
mltrainproject/
├── app.py                           # Main FastAPI application
├── requirement.txt                  # Python dependencies
├── config/
│   └── city_tier.py                # City tier configuration (Tier 1 & 2 cities)
├── model/
│   ├── predict.py                  # Model loading and prediction logic
│   └── model.pkl                   # Trained ML model
├── schema/
│   ├── user_input.py               # Pydantic model for input validation
│   └── prediction_response.py       # Pydantic model for API response
└── myvenv/                          # Python virtual environment
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone/Navigate to the project directory**:
   ```bash
   cd mltrainproject
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv myvenv
   ```

3. **Activate the virtual environment**:
   - **Windows (Command Prompt)**:
     ```bash
     myvenv\Scripts\activate
     ```
   - **Windows (PowerShell)**:
     ```bash
     myvenv\Scripts\Activate.ps1
     ```
   - **macOS/Linux**:
     ```bash
     source myvenv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

## Usage

### Running the API

Start the FastAPI server using Uvicorn:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Endpoints

#### 1. **Welcome Endpoint**
```
GET /
```
Returns a welcome message.

**Response**:
```json
{
  "message": "Welcome to the Insurance Premium Prediction API"
}
```

---

#### 2. **Health Check**
```
GET /health
```
Returns the health status of the API and model information.

**Response**:
```json
{
  "status": "ok",
  "version": "1.0.0",
  "model_loaded": true
}
```

---

#### 3. **Premium Prediction**
```
POST /predict
```
Predicts the insurance premium category for a user.

**Request Body** (JSON):
```json
{
  "age": 35,
  "weight": 75,
  "height": 1.75,
  "income_lpa": 15,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

**Response**:
```json
{
  "response": {
    "predicted_class": "Medium",
    "confidence": 0.8432,
    "class_probabilities": {
      "Low": 0.05,
      "Medium": 0.85,
      "High": 0.10
    }
  }
}
```

### Input Parameters

| Parameter | Type | Range | Description |
|-----------|------|-------|-------------|
| `age` | int | 1-119 | User's age in years |
| `weight` | float | > 0 | User's weight in kg |
| `height` | float | 0-2.5 | User's height in meters |
| `income_lpa` | float | > 0 | Annual income in Lakhs Per Annum (LPA) |
| `smoker` | boolean | true/false | Whether the user smokes |
| `city` | string | - | City name (must be a valid Indian city) |
| `occupation` | string | See below | User's occupation type |

### Valid Occupation Values
- `retired`
- `freelancer`
- `student`
- `government_job`
- `business_owner`
- `unemployed`
- `private_job`

### Computed Fields (Automatic Calculation)

The API automatically computes the following fields from input data:

1. **BMI** (Body Mass Index): Calculated from weight and height
   - Formula: `BMI = weight / (height²)`

2. **Age Group**: Based on age
   - `young`: age < 25
   - `adult`: 25 ≤ age < 45
   - `middle_aged`: 45 ≤ age < 60
   - `senior`: age ≥ 60

3. **Lifestyle Risk**: Based on smoking status and BMI
   - `high`: Smoker AND BMI > 30
   - `medium`: Smoker OR BMI > 27
   - `low`: Otherwise

4. **City Tier**: Based on predefined city classifications
   - **Tier 1**: Major metropolitan cities (Mumbai, Delhi, Bangalore, etc.)
   - **Tier 2**: Other significant cities

## Dependencies

Key packages used in this project:

- **FastAPI** (0.128.0): Web framework for building APIs
- **Pydantic** (2.12.5): Data validation and settings management
- **Uvicorn** (0.40.0): ASGI web server
- **Scikit-learn** (1.6.1): Machine learning library
- **Pandas** (2.3.3): Data manipulation and analysis
- **NumPy** (2.4.1): Numerical computing

See `requirement.txt` for the complete list of dependencies.

## Model Information

- **Model Version**: 1.0.0
- **Model Type**: Classification model (predicts premium categories)
- **Input Features**:
  - BMI
  - Age Group
  - Lifestyle Risk
  - City Tier
  - Income (LPA)
  - Occupation
- **Output**: Premium category with probability distribution

## Error Handling

The API handles errors gracefully:

```json
{
  "error": "Error message describing the issue"
}
```

Common error cases:
- Invalid input data (returns 422 Unprocessable Entity)
- Invalid city name
- Invalid occupation type
- Model prediction failure (returns 500 Internal Server Error)

## Interactive API Documentation

Once the server is running, you can explore the API using:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

These interfaces allow you to:
- View all available endpoints
- Test endpoints directly
- See request/response schemas
- View detailed parameter descriptions

## Example Usage

### Using cURL

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 35,
    "weight": 75,
    "height": 1.75,
    "income_lpa": 15,
    "smoker": false,
    "city": "Mumbai",
    "occupation": "private_job"
  }'
```

### Using Python Requests

```python
import requests

url = "http://localhost:8000/predict"
payload = {
    "age": 35,
    "weight": 75,
    "height": 1.75,
    "income_lpa": 15,
    "smoker": False,
    "city": "Mumbai",
    "occupation": "private_job"
}

response = requests.post(url, json=payload)
print(response.json())
```

## Configuration

### City Tiers

**Tier 1 Cities** (Metropolitan):
- Mumbai, Delhi, Bangalore, Chennai, Kolkata, Hyderabad, Pune

**Tier 2 Cities** (Other significant cities):
- Jaipur, Chandigarh, Indore, Lucknow, Patna, and 45+ other cities

See `config/city_tier.py` for the complete list.

## Performance & Scalability

- **Request/Response Format**: JSON
- **Async Support**: FastAPI provides built-in async support
- **Validation**: Input validation at the schema level prevents invalid data from reaching the model
- **Model Loading**: Model is pre-loaded on startup for fast predictions

## Troubleshooting

### Model Not Loading
- Ensure `model/model.pkl` exists in the project directory
- Check that the virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirement.txt`

### Port Already in Use
- Change the port: `uvicorn app:app --port 8001`

### Invalid City Error
- Check city spelling and capitalization
- Cities are normalized (Title case) automatically in the validator
- Refer to `config/city_tier.py` for valid cities

## Development

### Adding New Features

To add new prediction endpoints or modify existing ones:

1. Update input schema in `schema/user_input.py`
2. Update response schema in `schema/prediction_response.py`
3. Add endpoint in `app.py`
4. Test using the interactive API documentation at `/docs`

### Testing

Run the health check endpoint to verify the API is working:

```bash
curl http://localhost:8000/health
```

## Future Enhancements

- [ ] Add authentication/authorization
- [ ] Implement request logging and monitoring
- [ ] Add database integration for storing predictions
- [ ] Support for batch predictions
- [ ] Model versioning and A/B testing
- [ ] Performance metrics and analytics

## License

This project is created for educational and commercial purposes.

## Contact & Support

For questions or support, please reach out to the development team.

---

**Last Updated**: February 2026  
**API Version**: 1.0.0
