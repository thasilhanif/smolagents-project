# Python AI Agent with Smolagents

A learning project that explores using an AI agent to process natural-language requests through a Gradio interface.

## Features

- CodeAgent configured with Qwen2.5-Coder through Hugging Face inference.
- Registers a timezone lookup tool; includes a placeholder custom tool as an example.
- Includes a separate arithmetic calculator in cal.py.

## Getting started

Install Python 3.10+ and dependencies:

```bash
python -m pip install "smolagents[gradio]" pytz
```

Set the private `HF_TOKEN` environment variable to a valid Hugging Face token with inference access. On macOS/Linux, use `export HF_TOKEN="your_token_here"` in your terminal; on Windows PowerShell, use `$env:HF_TOKEN = "your_token_here"`. Do not commit your token. Then run `python main.py`.

The standalone calculator requires only Python: `python cal.py`.

## Usage

The local Gradio interface accepts questions; for example, ask for the current time in Asia/Kolkata. The independent calculator performs addition, subtraction, multiplication and division. The sample prompts.yaml and placeholder custom tool are examples for future extension.

## Project status

Learning prototype; live inference needs a valid token and supported inference provider. No live inference is verified. Never commit credentials.
