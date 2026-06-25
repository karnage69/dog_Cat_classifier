#  Dog vs Cat Classifier

This project is a simple end-to-end deep learning application that classifies whether an uploaded image belongs to a dog or a cat.

I built this project to move beyond training models in notebooks and understand what happens after training — loading a saved model, creating inference pipelines, exposing APIs, containerizing with Docker, and deploying to the cloud.

The project uses a custom CNN built in PyTorch and is deployed publicly using FastAPI, Docker, and Render.
## Demo

Live API:

https://dog-cat-classifier-twpt.onrender.com/docs

---

## What this project does

* Upload an image
* Preprocess the image
* Run inference using a trained CNN model
* Return predicted class with confidence score

---

## Tech Stack

* Python
* PyTorch
* FastAPI
* Docker
* Render
* Gradio

---

## Project Structure

```text
dog_Cat_classifier/

├── app.py              # FastAPI backend
├── cnn_dep.py          # Model loading + prediction
├── cnn.pth             # Trained model weights
├── gradio_front.py     # Frontend interface
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## Model Workflow

```text
Input Image
     ↓
Preprocessing
     ↓
CNN Model
     ↓
Prediction
     ↓
Confidence Score
```

---

## Running Locally

Clone repository:

```bash
git clone <repo-link>
cd dog_Cat_classifier
```

Build Docker image:

```bash
docker build -t cnn-api .
```

Run container:

```bash
docker run -p 8000:8000 cnn-api
```

Open:

```text
http://localhost:8000/docs
```

---

## API Endpoint

### Predict Image

```http
POST /predict
```

Upload an image file and receive prediction output.

Example response:

```json
{
  "prediction": "Prediction: dog | Confidence: 98.71%"
}
```

---

## What I learned while building this

* Building CNN inference pipelines
* Difference between training and deployment
* Serving models using FastAPI
* Docker containerization
* Deploying ML applications to production
* Handling model files and API integration

---

## Future Improvements

* Improve UI
* Add support for more classes
* Add image preview
* Better monitoring and logging
* Optimize model size and response speed

---

Built as a learning project while exploring deep learning and model deployment.
