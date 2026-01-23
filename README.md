# Audio to Minutes

## Overview
Small Streamlit app that turns a spoken meeting summary into structured meeting minutes (key points and next steps) using OpenAI:
1. Audio → text (speech-to-text)
2. Text → meeting minutes (LLM)

## How to use it
1. **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set your OpenAI API key**

   * Copy `.env.example` to `.env`
   * Replace the sample key in `.env.example` with your real OpenAI key

4. **Run the app**

   ```bash
   streamlit run app.py
   ```

5. **Use the UI**

   * Upload an audio file
   * Click **Process audio**
   * Read the generated meeting minutes

## Run with Docker

1. **Build the Docker image**

    * From the project root:
    ```bash
    docker build -t audio-to-minutes .
    ```

2. **Run the container**

    * The OpenAI API key must be provided at runtime and is not baked into the image.
    ```bash
    docker run -p 8501:8501 -e OPENAI_API_KEY=your_openai_api_key_here audio-to-minutes
    ```

    * Alternatively you can use the `.env` file:
    ```bash
    docker run -p 8501:8501 --env-file .env audio-to-minutes
    ```
