import pickle
import pandas as pd

from schema import user_input
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)
#ML Flow
Model_Version = "1.0.0"

#GEt class labels from model (important for matching probabilities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])
    # predict the class
    predicted_class = model.predict(df)[0]
    # get probabilities for all classes
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)
    #create mapping; {class_name: probability}
    class_prob_mapping = dict(zip(class_labels, probabilities))
    
    return {
        'predicted_class': predicted_class,
        'confidence': round(confidence,4),
        'class_probabilities': class_prob_mapping
    }