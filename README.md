# Website Summarizer Agent

[Open the live app](https://websitesummarizeragent-hdptwagkfdlyvdgxhovkrt.streamlit.app/)

A beginner-friendly website reading project based on the class notes. It combines a Streamlit interface, a PydanticAI agent using Groq, and the MCP Fetch server to read public web pages.

## What it does

- Fetches a public page through the MCP Fetch server.
- Produces a short or detailed summary.
- Answers a question using the fetched page as its source.
- Shows four prompt styles: zero-shot, one-shot, few-shot, and function-based.
- Includes a command-line version and a Streamlit interface.

## Requirements

- Python 3.11.5 or newer (Python 3.13 also works with the listed packages)
- A Groq API key
- Internet access for package installation and page fetching

## Setup on Windows

Open PowerShell in this project folder and run:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in a text editor and replace the sample value with your own Groq API key. Keep `.env` private; do not upload it or send the key in chat.

## Start the Streamlit app

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
```

A browser tab opens with the app. Enter a public `https://` URL, choose Summarize page or Ask a question, select a prompt style, then press Run.

## Run the command-line version

```powershell
.venv\Scripts\python.exe WebsiteSummery.py
```

Enter a public website URL, then type what you want the agent to do with the page.

## How the pieces connect

`app.py` collects the URL and task. `aiAgent.py` creates the Groq agent and connects it to the MCP Fetch server over standard input/output. The fetch server retrieves and converts the web page so the agent can summarize or answer from its contents. `WebsiteSummery.py` starts the same flow in the terminal.

## Prompting styles

- **Zero-shot:** gives the task without a worked example.
- **One-shot:** adds one example of the expected response format.
- **Few-shot:** adds two examples to guide the response style.
- **Function-based:** describes named sections the answer should contain.

The agent is intended for public pages. Some sites block automated requests, require a sign-in, or display content dynamically; those pages may not be readable by the fetch server.


## Publish on Streamlit Community Cloud

1. Push this project to a GitHub repository. The repository can be public; keep `.env` and `.streamlit/secrets.toml` out of Git.
2. In Streamlit Community Cloud, create an app from the repository and set `app.py` as the entrypoint.
3. In the app's Advanced settings or Settings → Secrets, add:

```toml
GROQ_API_KEY = "your Groq key"
```

Never put the real key in source files, README, or GitHub. The public app can be used by visitors, and their requests consume the app owner's Groq API quota.
