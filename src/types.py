from dataclasses import dataclass

@dataclass
class Passage:
    doc_id: str
    title: str
    text: str
