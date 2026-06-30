import time
import fitz
import google.generativeai as genai
from utils import chunk_text, load_config
from storage import Storage
import os

# ✅ configure Gemini API key directly
genai.configure(api_key="AIzaSyCxIGEhHseml0CF-kOQPQHRXlwH5V5Fzj4")

cfg = load_config()
model = genai.GenerativeModel("gemini-2.5-flash")  # or gemini-1.5-pro if you want higher quality

class ReaderAgent:
    def read_pdf(self, path):
        text = ""
        with fitz.open(path) as doc:
            for p in doc:
                text += p.get_text("text") + "\n"
        return text

class ClassifierAgent:
    def split_sections(self, text):
        if "Abstract" in text:
            parts = text.split("\n\n")
            return [p.strip() for p in parts if len(p.strip()) > 100]
        return chunk_text(text, cfg["chunk"]["chars_per_chunk"])

class SummarizerAgent:
    def __init__(self):
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def summarize_chunk(self, chunk, retries=3):
        prompt = f"Summarize this part of a research paper in 4-5 concise bullet points:\n\n{chunk}"

        for attempt in range(retries):
            try:
                print(f"[summarizer] calling Gemini (attempt {attempt+1})...")
                response = self.model.generate_content(prompt)
                return response.text.strip()

            except Exception as e:
                print(f"❌ Error: {e}")
                if attempt == retries - 1:
                    return f"[FAILED TO SUMMARIZE CHUNK]\n{str(e)}"
                time.sleep(5)

        return "[FAILED TO SUMMARIZE CHUNK]"

class SynthesizerAgent:
    def synthesize(self, summaries):
        prompt = (
            "Combine these partial summaries into a structured research summary.\n"
            "Format sections as: Title, Methodology, Key Findings, Results, Limitations, TL;DR.\n\n"
            + "\n\n".join(summaries)
        )
        response = model.generate_content(prompt)
        return response.text.strip()

class ValidatorAgent:
    def hallucination_check(self, summary_text, source_text):
        prompt = f"""
        Identify any statements in the summary that are NOT supported by the source text.
        Return a list of unsupported claims (if any) with brief reasons.

        SOURCE:
        {source_text[:6000]}

        SUMMARY:
        {summary_text}
        """
        response = model.generate_content(prompt)
        return response.text.strip()

    def latency_benchmark(self, fn, *args, **kwargs):
        t0 = time.perf_counter()
        out = fn(*args, **kwargs)
        t1 = time.perf_counter()
        return {"result": out, "latency_s": round(t1 - t0, 2)}
