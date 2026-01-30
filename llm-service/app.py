from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

# -------------------------
# Model loading (on startup)
# -------------------------
MODEL_NAME = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
model.eval()  # inference mode

# Force CPU (explicit, safe for servers)
device = torch.device("cpu")
model.to(device)

# -------------------------
# FastAPI app
# -------------------------
app = FastAPI(title="Local Minutes Generator")

# -------------------------
# Request / Response schema
# -------------------------
class TextRequest(BaseModel):
    text: str


class TextResponse(BaseModel):
    output: str


# -------------------------
# Generation logic
# -------------------------
def generate_minutes(transcript: str) -> str:
    prompt = f"""
You are an assistant that writes professional meeting minutes.

From the following transcript, generate clear and concise meeting minutes
using exactly this format:

- KEY POINTS
  - ...
  - ...

- NEXT STEPS
  - ...

Transcript:
{transcript}
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=1024,
    ).to(device)

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=256,
            temperature=0.3,
            do_sample=False,
        )

    return tokenizer.decode(output_ids[0], skip_special_tokens=True)


# -------------------------
# API endpoint
# -------------------------
@app.post("/generate", response_model=TextResponse)
def generate(request: TextRequest):
    result = generate_minutes(request.text)
    return TextResponse(output=result)
