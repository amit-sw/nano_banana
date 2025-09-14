# Nano Banana Image Generator (Streamlit)

A minimal Streamlit app that accepts a text prompt and generates images using a Nano Banana HTTP API.

## Quickstart

1) Create and activate a virtual environment

```
python3 -m venv .venv
source .venv/bin/activate
```

2) Install dependencies

```
pip install -r requirements.txt
```

3) Configure secrets (recommended)

Create `.streamlit/secrets.toml` in the project root:

```
[nano_banana]
url = "https://your-nano-banana.example.com"
api_key = "your-api-key"
```

Alternatively, set env vars `NANO_BANANA_URL` and `NANO_BANANA_API_KEY`.

4) Run the app

```
streamlit run app.py
```

Open the displayed local URL, enter a prompt, and click Generate. Download buttons are provided for PNGs.

## API contract

- Request: `POST {BASE_URL}/v1/images:generate`
- JSON body: `{ "prompt": "...", "size": "1024x1024", "n": 1 }`
- Response: `{ "images": [{ "b64_json": "<base64-png>" }, ...] }`

If your service uses different field names or routes, adjust the handler in `app.py` function `_nano_banana_generate_images`.
