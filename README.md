# Llama 3 AI Chatbot

This project is a web-based AI chatbot powered by the Llama 3 model via Groq, featuring a sleek, modern frontend with a glassmorphism design and a robust FastAPI backend.

## Features

- **Stunning UI:** A visually impressive chat interface with a glassmorphism effect, animated backgrounds, and smooth message transitions.
- **AI-Powered Responses:** Utilizes the Llama 3 language model to provide intelligent, conversational, and context-aware responses.
- **FastAPI Backend:** A high-performance backend built with FastAPI to handle chat requests efficiently.
- **CORS Enabled:** The backend is configured with CORS middleware to allow requests from any origin, making it easy to integrate with various frontends.
- **Typing Indicator:** A visual indicator to show when the AI is preparing a response.

## Technologies Used

- **Backend:**
    - Python 3.13
    - FastAPI
    - Uvicorn
    - LangChain (for Groq integration)
    - python-dotenv

- **Frontend:**
    - HTML
    - CSS (with Google Fonts)
    - JavaScript

- **AI Model:**
    - Llama 3 (via Groq API)

## Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd firstnote1
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file:**
   Create a file named `.env` in the root directory and add your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key
   ```

## Running the Application

1. **Start the backend server:**
   ```bash
   uvicorn main:app --reload
   ```
   The backend will be running at `http://127.0.0.1:8000`.

2. **Open the frontend:**
   Open the `chatbot.html` file in your web browser.

## API Endpoints

- **`GET /`**
  - **Description:** A simple endpoint to check if the API is running.
  - **Response:** `{"message": "Chatbot API is running."}`

- **`POST /chat`**
  - **Description:** The main endpoint for sending and receiving chat messages.
  - **Request Body:**
    ```json
    {
      "message": "Your message here"
    }
    ```
  - **Response:**
    ```json
    {
      "reply": "The AI's response here"
    }
    ```