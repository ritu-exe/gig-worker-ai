# 🚀 Gig Worker AI Verification System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?style=flat-square&logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-Database-47A248?style=flat-square&logo=mongodb&logoColor=white)
![AI](https://img.shields.io/badge/AI-DeepFace%20%7C%20EasyOCR-FF6F00?style=flat-square)

An intelligent backend API system designed to securely verify gig workers using **Optical Character Recognition (OCR)** and **Facial Recognition**. Built for speed and accuracy, this service extracts structured data from uploaded documents and compares profile photos against live selfies to ensure authenticity.

---

## ✨ Key Features

### 📸 OCR & Document Parsing
* **Text Extraction:** Robust text extraction from images (screenshots, receipts, IDs, reports) using `EasyOCR`.
* **Structured Data:** Intelligently parses unstructured text to JSON using RegEx-based routing.
* **Fields Captured:** Earnings data, timestamps, restaurant/business names, transaction details, and user profiles.

### 🧑 Face Verification & Anti-Spoofing
* **Biometric Matching:** Compares a provided profile image with a newly uploaded selfie using `DeepFace` and `TensorFlow`.
* **Instant Decisions:** Returns an instant `✅ VERIFIED` or `❌ REJECTED` status based on confidence thresholds.

### 🗄️ Persistence & Analytics
* **Scalable Database:** Stores raw text, parsed results, and summary analytics natively in **MongoDB Atlas**.
* **Ready for Scale:** Easy to plug into a frontend dashboard for historical lookups and metric tracking.

---

## ⚙️ Technology Stack

* **Web Framework:** FastAPI
* **Database:** MongoDB (via PyMongo)
* **Computer Vision / OCR:** EasyOCR, OpenCV, Pillow, NumPy
* **Facial Recognition:** DeepFace, TensorFlow, tf-keras

---

## 📁 Project Architecture

```text
gig-worker-ai/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application & CORS config
│   ├── routes.py            # API Endpoints (/upload, /verify-user)
│   ├── database.py          # MongoDB connection handler
│   ├── models.py            # Pydantic data models
│   ├── utils.py             # Shared utility functions
│   └── services/            # Core business logic
│       ├── ai_parser.py
│       ├── analytics.py     # Summary calculations
│       ├── face.py          # DeepFace integration & logic
│       ├── ocr.py           # EasyOCR text extraction
│       └── parser.py        # Regex parsing strategies
├── uploads/                 # Temporary storage for uploaded images
├── .env                     # Environment variables
└── requirements.txt         # Python dependencies
```

---

## 🚀 Setup & Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/gig-worker-ai.git
cd gig-worker-ai
```

### 2️⃣ Create a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
*(Note: The first run may take time as DeepFace will download its pre-trained facial recognition models).*

### 4️⃣ Configure Environment Variables
Create a `.env` file in the root directory:
```env
MONGO_URI=mongodb+srv://<username>:<password>@cluster.mongodb.net/gigdb
DB_NAME=gigdb
```

### 5️⃣ Start the Development Server
```bash
uvicorn app.main:app --reload
```
The server will start at `http://127.0.0.1:8000`.

---

## 🧪 API Endpoints

Once the server is running, you can access the interactive Swagger UI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

### 1. Upload & Parse Document
**Endpoint:** `POST /upload/`  
**Description:** Uploads an image, extracts text via OCR, parses the content, and saves it to MongoDB.

* **Request Format:** `multipart/form-data`
  * `file`: Image file (JPG/PNG)
* **Success Response:**
```json
{
  "type": "earnings_report",
  "parsed_data": { ... },
  "summary": { ... }
}
```

### 2. Verify Identity
**Endpoint:** `POST /verify-user/`  
**Description:** Compares a profile image against a selfie to verify identity.

* **Request Format:** `multipart/form-data`
  * `profile_image`: Image file
  * `selfie_image`: Image file
* **Success Response:**
```json
{
  "status": "VERIFIED ✅",
  "match": true,
  "confidence": 0.85
}
```

---

## ⚠️ Important Notes
* **Initial Cold Start:** The very first time you hit the `/verify-user/` endpoint, `DeepFace` will download large weights files (approx. 500MB).
* **Storage Cleaning:** Currently, uploaded images are saved in the `uploads/` directory. For production, consider adding a cron job or modifying the code to clean these up automatically after processing or uploading them directly to an S3 bucket.

---

## 🔥 Roadmap / Future Improvements
- [ ] Build a React / Next.js Admin Dashboard.
- [ ] Migrate `uploads/` to AWS S3 / Google Cloud Storage.
- [ ] Add JWT Authentication for secure endpoint access.
- [ ] Enhance OCR matching logic using LLM-based structured extraction (e.g. OpenAI).

---

If you find this project useful, consider giving it a ⭐ on GitHub!
