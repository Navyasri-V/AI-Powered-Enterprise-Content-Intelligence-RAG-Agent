from typing import Dict, Any, List
from core.config import settings
from core.logger import setup_enterprise_logger
from services.embedding.lightweight import LightweightEmbedder

logger = setup_enterprise_logger(__name__)


class EmbeddingGenerator:
    """Generate lightweight feature-hashing vectors for the free demo tier."""
    def __init__(self, model_name: str = None, batch_size: int = None, model=None):
        self.model_name = model_name or "lightweight-feature-hashing"
        self.batch_size = batch_size or settings.EMBEDDING_BATCH_SIZE
        self.model = model or LightweightEmbedder(settings.EMBEDDING_DIMENSIONS)
        self.embedding_dimension = self.model.get_sentence_embedding_dimension()

    def process_chunks(self, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if not chunks:
            return []
        texts = [chunk.get("text", "") for chunk in chunks]
        embeddings = self.model.encode(texts, normalize_embeddings=True, batch_size=self.batch_size)
        for chunk, embedding in zip(chunks, embeddings):
            chunk["embedding"] = embedding.tolist()
        return chunks
