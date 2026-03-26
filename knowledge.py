from pathlib import Path
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
kb_path = os.path.join(BASE_DIR, "data", "kb")

kb_docs = []
for file in kb_path.glob("*.md"):
    content = file.read_text()
    kb_docs.append({"title": file.name, "content": content})