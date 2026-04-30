from fastapi import FastAPI
import pickle

app = FastAPI()

#root endpoint:
@app.get("/")
def root():
    return {"message": "Bienvenidos al Mushroom Prediction API!!"}

# entrada de prediccion:
@app.get("/predict")
def predict(odor = 'f',
            gillsize = 'b',
            stalksurfacebelowring = 's',
            stalksurfaceabovering = 's'):

    #valor de entrada:
    mushroom = [odor, gillsize, stalksurfacebelowring, stalksurfaceabovering]

    #carga el modelo:
    with open("models/mushroom_pipe.pkl", "rb") as f:
        model = pickle.load(f)

    #prediccion:
    prediction = model.predict([mushroom])[0]

    def from_input_to_prediction(pred):
        if pred == 'e':
            return "This mushroom is edible"
        else:
            return "This mushroom is poisonous"

    final_pred = from_input_to_prediction(prediction)

    return {"prediction": final_pred}
