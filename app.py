from fastapi import FastAPI
from fastapi import UploadFile
from cnn_dep import predict


app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "CNN API Running"
    }


@app.post("/predict")
async def classify(
    file: UploadFile
):

    result = predict(
        file.file
    )

    return {

        "prediction": result

    }