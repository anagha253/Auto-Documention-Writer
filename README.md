# 🐳 Dockerized AI Documentation Agent

## 📌 Overview
This project is a **Containerized Microservice** designed to automate technical documentation. It takes raw source code as input and uses **Google's Gemini 2.0 Flash** model to generate comprehensive, professional Markdown documentation. The entire application is containerized using **Docker**, ensuring it runs consistently across different environments without dependency conflicts.

## ❓ Why This Project?
Developers often spend valuable time writing documentation instead of coding. This tool solves that problem by:
1.  **Automating the Boring Stuff:** instantly converting code into structured `README.md` files.
2.  **Eliminating "It Works on My Machine":** Using Docker to package the application ensures it runs identically on any server or laptop.
3.  **Secure & Scalable:** By using environment variables and volume mapping, it keeps API keys safe and data persistent.

## 🛠️ Technologies Used
* **Language:** Python 3.10
* **Framework:** FastAPI (High-performance web API)
* **AI Model:** Google Gemini 2.0 Flash (`google-genai` SDK)
* **Containerization:** Docker & Docker Compose
* **Data Validation:** Pydantic
* **Server:** Uvicorn

## ⚙️ How It Works

### 1. The Container Setup (`Dockerfile` & `docker-compose.yml`)
The project runs inside a lightweight Linux container.
* **Volume Mapping:** The local directory is mapped to `/app` inside the container. This allows the AI to "read" your local files (like `project.py`) and "write" the documentation back to your hard drive.
* **Environment Injection:** The `.env` file containing your API key is securely injected into the container at runtime.

### 2. The API Endpoint (`main.py`)
The core logic resides in the `/create-docs` endpoint:
1.  **Input:** Accepts a JSON payload with the target filename.
2.  **File Reading:** It physically opens the specified file from the volume.
3.  **AI Processing:** It sends the code to Gemini 2.0 with a specific system instruction ("You are a Technical Documentation writer...").
4.  **Output:** It saves the generated response as a new `.md` file in your directory.

## 📥 Installation Instructions

### Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
* A Google Cloud [Gemini API Key](https://aistudio.google.com/).

### Step 1: Clone & Setup
1.  Download the project files to a local directory.
2.  Create a `.env` file in the root folder:
    ```ini
    LLM_API_KEY=your_actual_api_key_here
    ```

### Step 2: Build & Run
Open your terminal in the project folder and run:
```bash
docker-compose up --build