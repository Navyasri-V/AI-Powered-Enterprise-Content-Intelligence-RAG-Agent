"""Dependency-light deterministic feature-hashing embeddings for demo hosting.

This is a lexical retrieval approximation, not a replacement for a trained
semantic embedding model. Keep dimensions and tokenization identical at index
and query time.
"""
import hashlib
import re
import numpy as np


class LightweightEmbedder:
    def __init__(self, dimension: int = 512):
        self.dimension = dimension

    def get_sentence_embedding_dimension(self):
        return self.dimension

    def encode(self, sentences, normalize_embeddings=True, show_progress_bar=False, batch_size=32):
        single = isinstance(sentences, str)
        texts = [sentences] if single else list(sentences)
        vectors = []
        for text in texts:
            vector = np.zeros(self.dimension, dtype=np.float32)
            tokens = re.findall(r"[a-z0-9]+", str(text).lower())
            for token in tokens:
                digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
                value = int.from_bytes(digest, "little")
                index = value % self.dimension
                sign = 1.0 if ((value >> 8) & 1) else -1.0
                vector[index] += sign
            if normalize_embeddings:
                norm = np.linalg.norm(vector)
                if norm:
                    vector /= norm
            vectors.append(vector)
        result = np.asarray(vectors, dtype=np.float32)
        return result[0] if single else result
