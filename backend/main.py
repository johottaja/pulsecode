import tiktoken
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from encoder import encode, to_string_form

_enc = tiktoken.get_encoding("cl100k_base")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


class EncodeRequest(BaseModel):
    html: str


@app.post("/encode")
def encode_html(body: EncodeRequest):
    pulse = encode(body.html)
    return {
        "pulse": pulse,
        "html_tokens": len(_enc.encode(body.html)),
        "pulse_tokens": len(_enc.encode(to_string_form(pulse))),
    }
