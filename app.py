import asyncio
import os
from urllib.parse import urlparse

import streamlit as st

st.set_page_config(page_title="Website Summarizer Agent", page_icon="🌐", layout="centered")

# Streamlit Community Cloud secrets and local .env both use these names.
try:
    for key_name in ("GROQ_API_KEY",):
        value = st.secrets.get(key_name)
        if value:
            os.environ.setdefault(key_name, str(value))
except Exception:
    pass

from aiAgent import run_website_task

st.title("Website Summarizer Agent")
st.write("Fetch a public web page, summarize it, or ask a question about its content.")
st.caption("Powered by PydanticAI, Groq, and the MCP Fetch server.")

url = st.text_input("Website URL", placeholder="https://example.com/article")
task_type = st.radio("Choose a task", ["Summarize page", "Ask a question"], horizontal=True)

prompt_style = st.selectbox(
    "Prompting style",
    ["Zero-shot", "One-shot", "Few-shot", "Function-based"],
    help="Choose a prompt format to see how examples and structured instructions guide an answer.",
)

question = ""
if task_type == "Ask a question":
    question = st.text_area("Question about this page", placeholder="What are the main recommendations?")

length = st.selectbox("Summary length", ["Short", "Detailed"], index=0) if task_type == "Summarize page" else None


def valid_public_url(value: str) -> bool:
    parsed = urlparse(value.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def build_task() -> str:
    if task_type == "Summarize page":
        base = (
            "Summarize the page. Start with its main idea, then list the key points, "
            "and finish with a one-sentence takeaway. Keep the summary "
            + ("brief." if length == "Short" else "detailed but easy to read.")
        )
    else:
        base = f"Answer this question using only the page: {question.strip()}"

    if prompt_style == "One-shot":
        return base + " Example format: Main idea: ... | Key points: ... | Takeaway: ..."
    if prompt_style == "Few-shot":
        return base + (
            " Use this style: Example 1: a short news article -> 3 concise bullets. "
            "Example 2: a long guide -> grouped headings with practical steps. "
            "Match the format to the page."
        )
    if prompt_style == "Function-based":
        return base + (
            " Structure the response with these sections: Main idea, Key details, "
            "Evidence from the page, and Takeaway. For a question, use Answer and "
            "Supporting details instead."
        )
    return base


if st.button("Run", type="primary", use_container_width=True):
    if not url.strip():
        st.warning("Enter a website URL first.")
    elif not valid_public_url(url):
        st.warning("Enter a full URL that starts with http:// or https://.")
    elif task_type == "Ask a question" and not question.strip():
        st.warning("Enter a question about the page.")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY is missing. Add it to your local .env file or app secrets.")
    else:
        try:
            with st.spinner("Fetching the page and preparing your answer..."):
                answer = asyncio.run(run_website_task(url.strip(), build_task()))
            st.subheader("Result")
            st.markdown(answer)
            st.caption(f"Source: {url.strip()}")
        except Exception as exc:
            st.error("The page could not be processed. Check the URL, API key, and installed packages, then try again.")
            with st.expander("Technical details"):
                st.code(str(exc))
