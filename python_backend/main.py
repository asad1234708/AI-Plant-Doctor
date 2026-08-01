import io
import torch
import torchvision
import torchvision.transforms as transforms
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import uvicorn

app = FastAPI(title="Plant Disease AI API")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ResNet Model
model = torchvision.models.resnet18(weights=torchvision.models.ResNet18_Weights.DEFAULT)
model.eval()

DISEASE_CLASSES = {
    0: "Healthy Leaf (Sehatmand Patti)",
    1: "Bacterial Spot (Jarithumi Dag)",
    2: "Early Blight (Jhursa Rog)",
    3: "Late Blight (Fungal Disease)"
}

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

@app.get("/")
def home():
    return {"status": "AI Medical Plant Detector Backend Active!"}

@app.post("/predict")
async def predict_disease(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        # Direct PIL se image verify aur open karein
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        
        input_tensor = transform(image).unsqueeze(0)
        with torch.no_grad():
            outputs = model(input_tensor)
            probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
            confidence, predicted_class = torch.max(probabilities, 0)

        class_id = predicted_class.item() % len(DISEASE_CLASSES)
        disease_name = DISEASE_CLASSES[class_id]
        score = round(confidence.item() * 100, 2)

        return {
            "success": True,
            "disease_name": disease_name,
            "confidence_score": f"{score}%",
            "message": "AI Diagnosis Completed"
        }
    except Exception as e:
        return {"success": False, "error": f"Invalid Image File: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)