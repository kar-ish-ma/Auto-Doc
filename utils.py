import yaml

def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def chunk_text(text, n=3000):
    return [text[i:i+n] for i in range(0, len(text), n)]
