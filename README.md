# Python AI Agent with Smolagents

A learning project that explores using an AI agent to process natural-language requests through a Gradio interface.

## Features

- CodeAgent configured with Qwen2.5-Coder through Hugging Face inference.
- Defines a timezone tool and a placeholder custom tool.
- Includes a separate arithmetic calculator in cal.py.

## Getting started

Install Python 3.10+ and dependencies:

```bash
python -m pip install "smolagents[gradio]" requests pytz pyyaml
```

The current main.py contains placeholder credentials and loads an external image tool that is not included in the configured agent tools. Before running, use a valid Hugging Face inference token from a private environment variable instead of the placeholders. Review the external tool before loading it, or remove the unused tool. Then start with `python main.py`.

The standalone calculator requires only Python: `python cal.py`.

## Usage

The agent is intended to accept questions through Gradio. The timezone function must be added to the agent tools before it can be called by the agent. The calculator can perform addition, subtraction, multiplication and division.

## Project status

Learning prototype; live inference needs a valid token and supported inference provider. No live inference is verified. Never commit credentials.
