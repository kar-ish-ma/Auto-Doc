import os
from dotenv import load_dotenv
from agents import ReaderAgent, ClassifierAgent, SummarizerAgent, SynthesizerAgent, ValidatorAgent
from storage import Storage
from utils import load_config


load_dotenv()
cfg = load_config()

def run_pipeline(pdf_path):
    reader = ReaderAgent()
    classifier = ClassifierAgent()
    summarizer = SummarizerAgent()
    synthesizer = SynthesizerAgent()
    validator = ValidatorAgent()
    storage = Storage(cfg["storage"]["sqlite_db"])

    print("[reader] extracting text...")
    raw = reader.read_pdf(pdf_path)

    print("[classifier] splitting into chunks...")
    chunks = classifier.split_sections(raw)[:5]

    print(f"[summarizer] summarizing {len(chunks)} sections...")
    summaries = [summarizer.summarize_chunk(c) for c in chunks]

    print("[synthesizer] building final summary...")
    final = synthesizer.synthesize(summaries)

    print("[validator] checking for hallucinations...")
    v = validator.hallucination_check(final, raw)

    print("[storage] saving results...")
    pid = storage.save_paper(os.path.basename(pdf_path), raw, final, {"validation": v})

    print("\n=== FINAL SUMMARY ===\n")
    print(final)
    print("\n=== VALIDATOR REPORT ===\n")
    print(v)
    print(f"\nSaved as paper id {pid}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python main.py sample_paper.pdf")
    else:
        run_pipeline(sys.argv[1])


