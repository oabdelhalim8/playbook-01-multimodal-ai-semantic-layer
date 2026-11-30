# Multimodal AI Semantic Layer — Engineering Portfolio

## 1. Technical Architecture

- **Data ingestion:** Processed and integrated three data modalities: medical images, clinical notes and vital-sign time series.
- **Data validation:** Enforced common record contracts to improve data consistency and reliability.
- **Semantic integration:** Linked multimodal records through encounter identifiers and unified database manifests.
- **API serving:** Exposed fused events, supporting evidence, lineage and human feedback through RESTful endpoints.
- **Human-in-the-loop:** Tested reviewer interfaces and structured feedback collection.

## 2. Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and application development |
| DuckDB | Analytical storage and multimodal integration |
| FastAPI | RESTful API development |
| Uvicorn | Application serving |
| PyTorch | CPU-based model inference |
| Sentence Transformers | Semantic embedding generation |
| Hugging Face | Pretrained model integration |
| Git and GitHub | Version control and contribution tracking |
| GitHub Codespaces | Cloud development environment |

## 3. Implementation Results

- Executed the multimodal ingestion pipeline and deployed the semantic API within GitHub Codespaces.
- Verified health monitoring, encounter retrieval, evidence fusion and reviewer functionality.
- Successfully submitted structured human corrections through both the web interface and REST API.
- Managed experimental implementations through Git branching, commits and remote synchronization.

## 4. Experiments and Technical Contributions

| Contribution | Implementation and verified result |
|---|---|
| Timestamp validation | Identified a contract enforcement gap and implemented explicit datetime validation; verified rejection of invalid records and acceptance of valid records. |
| Quality-based filtering | Introduced an image quality threshold; changing the threshold from 0.96 to 0.90 restored image evidence and increased aggregate confidence from 56.75% to 66.33%. |
| Semantic retrieval | Implemented standalone 384-dimensional text embeddings using all-MiniLM-L6-v2 and cosine similarity ranking over clinical notes. |
| Weighted confidence fusion | Implemented normalized modality weighting, changing aggregate confidence from 66.33% to 71.40%. |
| Feedback loop investigation | Verified correction persistence directly in DuckDB and identified gaps in prediction integration and auditability. |

## 5. Key Findings and Architectural Limitations

- Python type annotations alone do not guarantee runtime data validation.
- Evidence filtering and diagnosis selection operate independently, allowing excluded image labels to influence the proposed diagnosis.
- Confidence scores are derived from predefined weights rather than calibrated predictive probabilities.
- Human corrections persist in the database but are not incorporated into subsequent prediction outputs.
- The original diagnosis is stored as a generic placeholder, limiting feedback auditability.
- Semantic retrieval was demonstrated independently of the diagnostic API.
- Diagnostic accuracy improvements and automatic retraining have not been established.

## 6. Reproducing the Embedding Experiment

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r experiments/requirements-embeddings.txt
python experiments/semantic_retrieval.py
```

## 7. Contribution History

| Commit | Contribution |
|---|---|
| `9d2efb4` | Explicit timestamp validation |
| `407135d` | Image evidence quality filtering |
| `90f7291` | Embedding-based semantic retrieval |
| `cb983ae` | Normalized weighted confidence fusion |

## Attribution

This project extends the original Granite Lite companion implementation from *Data Engineering for Multimodal AI*, Chapter 1.

The original architecture and implementation remain attributed to the respective authors under the MIT license. This portfolio documents additional implementation work, experimental modifications, technical investigations and verified results.

The application is an engineering prototype, not a clinically validated diagnostic system.