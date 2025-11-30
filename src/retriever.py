from typing import List, Tuple
from rank_bm25 import BM25Okapi
from .types import Passage

class BM25Retriever:
    def __init__(self, passages: List[Passage]):
        self.passages = passages
        tokenized_corpus = [p.text.split() for p in passages]
        self.bm25 = BM25Okapi(tokenized_corpus)

    def retrieve(self, query: str, top_k: int = 10) -> Tuple[List[Passage], List[float]]:
        """
        Retrieve top_k passages using BM25.
        Returns passages + their BM25 scores.
        """
        tokenized_query = query.split()
        scores = self.bm25.get_scores(tokenized_query)

        # Get indices of top_k scores
        top_idxs = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]

        return [self.passages[i] for i in top_idxs], [scores[i] for i in top_idxs]
