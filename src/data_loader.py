import json
from typing import List, Dict
from .types import Passage

def load_hotpot_dev(path: str) -> List[Dict]:
    """
    Load HotpotQA dev set from the coursework.
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data  # The file is usually already a list of dicts

def load_wiki_corpus(path: str, max_docs: int | None = None) -> List[Passage]:
    """
    Load the Wikipedia corpus (JSONL format).
    Each line should contain: {"title": "...", "text": "..."}.
    """
    passages = []
    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if max_docs is not None and i >= max_docs:
                break
            obj = json.loads(line)
            title = obj.get("title", f"doc_{i}")
            text = obj.get("text", "")
            passages.append(Passage(doc_id=str(i), title=title, text=text))
    return passages
