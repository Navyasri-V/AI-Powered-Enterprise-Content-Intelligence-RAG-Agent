# Render Free Demo Configuration

This deployment profile is a **temporary, low-memory demo**, not the full production OpenSearch RAG stack.

- OpenSearch is disabled (`USE_OPENSEARCH=false`). The existing search client uses its in-process memory index.
- Embeddings use deterministic token feature hashing (512 dimensions), not BAAI/bge-large. This is lexical retrieval, not equivalent semantic quality.
- The cross-encoder reranker is replaced by token-overlap ranking.
- Startup does not run the full offline ingestion pipeline. Upload documents through the UI during the live session.
- Uploaded files, in-memory vectors, manifest and chat data are ephemeral and can disappear on restart, redeploy or instance sleep.
- Render Free has 512 MB RAM and may still exceed memory limits depending on PDF/OCR size and concurrent use. Test with small files first.

## Render settings

- Runtime: Docker
- Branch: main
- Root Directory: blank
- Docker Build Context Directory: `.`
- Dockerfile Path: `./Dockerfile`
- Docker Command: blank
- Pre-Deploy Command: blank
- Environment variables: `GROQ_API_KEY` (your secret), `GROQ_MODEL_NAME=llama-3.3-70b-versatile`, `EMBEDDING_DIMENSIONS=512`, `USE_OPENSEARCH=false`, `DATA_DIR=/tmp/rag-data`
- Health Check Path: blank unless an explicit health endpoint is added.

Do not add a real `.env` file or API key to GitHub.
