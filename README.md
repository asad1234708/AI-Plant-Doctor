#  AI Plant Doctor & Disease Detector

A full-stack Computer Vision web application designed to detect plant leaf diseases in real-time. Built with a **Flutter Web** frontend and powered by a **PyTorch ResNet-18** deep learning model served through a high-performance **FastAPI** backend.

---

## Key Features

- **Real-Time Image Classification:** Upload plant leaf images and get instant predictions.
- **Deep Learning Model:** Fine-tuned ResNet-18 architecture built with PyTorch.
- **High-Performance REST API:** Developed with FastAPI handling multipart data requests with CORS support.
- **Responsive Web UI:** Interactive client application built with Flutter Web (Dart).

---

## Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Flutter Web, Dart |
| **Backend** | FastAPI, Python, Uvicorn |
| **Machine Learning** | PyTorch, torchvision, PIL |
| **Version Control** | Git, GitHub |

---

##  Getting Started

### Prerequisites

- [Flutter SDK](https://docs.flutter.dev/get-started/install)
- [Python 3.8+](https://www.python.org/downloads/)

### 1. Backend Setup (FastAPI)

```bash
# Clone the repository
git clone [https://github.com/asad1234708/AI-Plant-Doctor.git](https://github.com/asad1234708/AI-Plant-Doctor.git)
cd AI-Plant-Doctor/backend

# Install dependencies
pip install -r requirements.txt

# Run FastAPI server
uvicorn main:app --reload

# Navigate to frontend folder
cd ../frontend

# Get Flutter packages
flutter pub get

# Run Flutter app in browser
flutter run -d chrome
