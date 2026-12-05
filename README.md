# AI-Powered Technical Compatibility Verification System

An intelligent hardware compatibility verification platform that helps users evaluate PC component configurations using a combination of rule-based validation, machine learning and AI-powered explanations.

## 🚀 Project Overview

The AI-Powered Technical Compatibility Verification System is designed to simplify hardware component selection and compatibility checking.

The system combines a deterministic compatibility engine with a machine learning prediction service and Gemini AI-powered explanations to help users understand potential compatibility issues.

## ✨ Key Features

- **Hardware Compatibility Verification:** Evaluates hardware configurations using predefined compatibility rules.
- **Machine Learning Integration:** Uses a trained Random Forest model for compatibility prediction.
- **AI-Powered Explanations:** Integrates Google Gemini to generate explanations for compatibility results.
- **Component Dataset:** Includes hardware compatibility datasets for model preparation and training.
- **Prediction API:** Provides a Python-based API for machine learning predictions.
- **Web Interface:** Built with React and TypeScript.
- **Backend Integration:** Uses Node.js and Express to connect application services.

## 🛠️ Technology Stack

### Frontend
- React
- TypeScript
- Vite
- CSS

### Backend
- Node.js
- Express.js
- TypeScript

### Machine Learning
- Python
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Random Forest

### AI Integration
- Google Gemini API

## 📁 Project Structure

```text
AI-Powered-Technical-Compatibility-Verification-System/
│
├── ml/
│   ├── compatibility_dataset.csv
│   ├── compatibility_dataset_generated.csv
│   ├── compatibility_dataset_improved.csv
│   ├── compatibility_model.joblib
│   ├── compatibility_model_improved.joblib
│   ├── pc-builder-parts.json
│   ├── predict_api.py
│   ├── prepare_dataset.py
│   └── train_model.py
│
├── src/
│   ├── components/
│   ├── data/
│   ├── server/
│   ├── services/
│   ├── App.tsx
│   ├── main.tsx
│   └── types.ts
│
├── server.ts
├── requirements.txt
├── package.json
├── package-lock.json
├── vite.config.ts
├── tsconfig.json
├── index.html
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/LuciferBot05/AI-Powered-Technical-Compatibility-Verification-System-Assembly-Engine.git
```

### 2. Navigate to the Project

```bash
cd AI-Powered-Technical-Compatibility-Verification-System-Assembly-Engine
```

### 3. Install Node.js Dependencies

```bash
npm install
```

### 4. Set Up Python Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

Configure the following variables:

```env
GEMINI_API_KEY=your_gemini_api_key
ML_API_URL=http://127.0.0.1:8000
APP_URL=your_app_url
```

Use your own API key. Never upload your actual `.env` file to GitHub.

### 6. Start the Application

Run the development server:

```bash
npm run dev
```

The Python machine learning API is configured separately. Start it using the FastAPI application entry point defined in `ml/predict_api.py`.

## 🧠 Machine Learning Workflow

The machine learning component follows a structured workflow:

1. **Dataset Preparation:** Processes hardware compatibility data.
2. **Feature Preparation:** Organizes input data for machine learning.
3. **Model Training:** Trains the Random Forest classification model.
4. **Model Storage:** Saves trained models using Joblib.
5. **Prediction:** Exposes predictions through a FastAPI service.
6. **Backend Integration:** Connects the Node.js backend with the Python prediction API.

## 🔗 System Architecture

```text
User
  |
  v
React + TypeScript Frontend
  |
  v
Node.js + Express Backend
  |
  +----------------------+
  |                      |
  v                      v
Compatibility Engine   Gemini AI
  |
  v
Python ML Prediction API
  |
  v
Random Forest Model
  |
  v
Compatibility Prediction
```

## 🔐 Security

- Store API keys in environment variables.
- Never commit `.env` files.
- Keep credentials and private configuration out of public repositories.
- Use `.env.example` to document required environment variables.

## 🔮 Future Improvements

- Expand hardware compatibility datasets.
- Improve machine learning prediction accuracy through evaluation.
- Add more hardware component categories.
- Improve prediction explainability.
- Add automated testing for backend and ML services.
- Enhance the user interface and reporting features.

## 👨‍💻 Author

**Tumesh Saini**

GitHub: [@LuciferBot05](https://github.com/LuciferBot05)

## 📄 License

Check the repository's licensing terms before reusing or distributing this project.
