from typing import Dict, Any, List
import re


class CrossEncoderReranker:
    """Small lexical reranker for low-memory demo deployments."""
    def __init__(self, model_name: str = None):
        self.model_name = "lightweight-token-overlap"

    def rerank(self, query: str, retrieved_chunks: List[Dict[str, Any]], top_k: int = None) -> List[Dict[str, Any]]:
        top_k = top_k or 5
        query_terms = set(re.findall(r"[a-z0-9]+", query.lower()))
        if not retrieved_chunks:
            return []
        for chunk in retrieved_chunks:
            terms = set(re.findall(r"[a-z0-9]+", chunk.get("text", "").lower()))
            chunk["reranker_score"] = len(query_terms & terms) / max(len(query_terms), 1)
        return sorted(retrieved_chunks, key=lambda item: item["reranker_score"], reverse=True)[:top_k]
