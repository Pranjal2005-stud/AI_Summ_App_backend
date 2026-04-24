# HHT Summarizer Backend

FastAPI backend for the AI Document Summarizer feature. Uses Groq API to summarize PDF and DOCX files.

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create `.env` file**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
   Get a free key at → https://console.groq.com

3. **Run the server**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

4. **Find your IP** and share it
   ```bash
   ipconfig
   ```
   Look for `IPv4 Address` (e.g. `192.168.1.5`)

## Update Frontend

The app auto-detects the URL based on platform:
- **Android Emulator** (Android Studio) → uses `10.0.2.2:8000` automatically ✅
- **iOS Simulator** → uses `localhost:8000` automatically ✅
- **Physical device** (Expo Go) → update `summarizerApi.ts` manually:
  ```ts
  export const SUMMARIZER_BASE_URL = "http://YOUR_IP:8000";
  ```

## Test it
Visit `http://localhost:8000/docs` — you should see the Swagger UI.
