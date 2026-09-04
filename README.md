# ai-code-explainer

# 

# A local AI-powered tool that explains Python code in simple, beginner-friendly language — runs entirely on your own machine using an open-weight LLM. No API costs, no internet required after setup, no usage limits.

# 

# \## How it works

# 

# This project uses a small open-weight language model (Qwen2.5-1.5B-Instruct) downloaded from Hugging Face, running locally via the `transformers` library. Paste any Python code, and the model explains what it does — great for beginners learning to code.

# 

# \## Tech Stack

# 

# \- \*\*Python\*\* — core language

# \- \*\*Hugging Face Transformers\*\* — loads and runs the LLM

# \- \*\*PyTorch\*\* — underlying computation engine

# \- \*\*Qwen2.5-1.5B-Instruct\*\* — the open-weight language model (Apache 2.0 license)

# \- \*\*Gradio\*\* — web interface (in progress)

# 

# \## Setup

# 

# 1\. Clone this repo

# 2\. Create a virtual environment: `python -m venv venv`

# 3\. Activate it: `venv\\Scripts\\activate` (Windows)

# 4\. Install dependencies: `pip install transformers torch accelerate gradio`

# 5\. Run: `python test\_model.py`

# 

# \## Status

# 

# 🚧 Work in progress — currently building out the web interface and adding more features (tone/length controls, saving outputs).

# 

# \## Why local models?

# 

# Running the model locally means zero API costs, no rate limits, full privacy (your code never leaves your machine), and it works offline once downloaded.

# 

# \## License

# 

# Model used (Qwen2.5-1.5B-Instruct) is licensed under Apache 2.0 — free for personal and commercial use.

