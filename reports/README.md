# GraphRAG vs FlatRAG: Benchmark Report

## Project Overview

This project implements and compares two Retrieval-Augmented Generation (RAG) approaches:
- **GraphRAG**: Knowledge graph-based retrieval using Neo4j
- **FlatRAG**: Vector-based retrieval using ChromaDB

## Dataset

- **Source**: Wikipedia articles about 25 major tech companies
- **Entities Extracted**: 5,275 entities
- **Relationships**: 11,049 triples
- **Companies**: OpenAI, Anthropic, Google, Microsoft, Meta, Apple, Amazon, etc.

## Results Summary

### Overall Performance

| Metric | GraphRAG | FlatRAG | Winner |
|--------|----------|---------|--------|
| **Accuracy** | 49.6% | 56.2% | FlatRAG |
| **Latency** | 3.63s | 1.98s | FlatRAG |
| **Tokens/Query** | 2,162 | 3,647 | GraphRAG |
| **Cost/Query** | $0.0021 | $0.0036 | GraphRAG |

### Performance by Difficulty

| Level | GraphRAG | FlatRAG |
|-------|----------|---------|
| EASY | 80.0% | 83.3% |
| MEDIUM | 41.0% | 52.0% |
| HARD | 38.0% | 43.0% |

## Key Findings

### GraphRAG Strengths
✅ **42% lower cost per query** (after setup)
✅ **Token efficient** - uses 41% fewer tokens
✅ **Good on EASY questions** - 80% accuracy
✅ **Explainable** - can trace reasoning through graph

### GraphRAG Weaknesses
❌ **Lower overall accuracy** - 49.6% vs 56.2%
❌ **Slower queries** - 83% slower than FlatRAG
❌ **Higher setup cost** - $2.50 vs $0.09
❌ **Struggles with multi-hop reasoning**

## Project Structure

```
graphrag_project_lab4/
├── src/
│   ├── entity_extraction.py      # Extract entities & triples from text
│   ├── build_graph.py             # Build Neo4j knowledge graph
│   ├── graphrag_retrieval.py     # GraphRAG query pipeline
│   ├── flat_rag.py                # FlatRAG baseline
│   └── benchmark.py               # Evaluation script
├── data/
│   ├── tech_corpus.csv            # Input dataset
│   ├── entities.csv               # Extracted entities
│   ├── triples.csv                # Extracted relationships
│   └── chroma_db/                 # Vector database
└── reports/
    ├── accuracy_comparison.png    # Accuracy charts
    ├── win_loss_distribution.png  # Win/loss pie chart
    ├── performance_metrics.png    # Latency & token usage
    ├── benchmark_comparison_table.md
    └── cost_analysis.md
```

## How to Run

### 1. Setup Environment
```bash
pip install -r requirements.txt
```

### 2. Start Neo4j
```bash
# Using Docker
docker run -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password neo4j

# Or use Neo4j Desktop
```

### 3. Extract Entities & Build Graph
```bash
cd src
python entity_extraction.py  # Extract entities & triples
python build_graph.py         # Load into Neo4j
```

### 4. Build FlatRAG Index
```bash
python flat_rag.py
```

### 5. Run Benchmark
```bash
python benchmark.py
```

## Technologies Used

- **LLM**: GPT-5.4-mini (OpenAI)
- **Embeddings**: text-embedding-3-small
- **Graph Database**: Neo4j
- **Vector Database**: ChromaDB
- **Visualization**: Matplotlib, Seaborn

## Cost Analysis

### Setup Costs
- GraphRAG: $2.59 (55 minutes)
- FlatRAG: $0.09 (5 minutes)

### Query Costs (per question)
- GraphRAG: $0.0021
- FlatRAG: $0.0036

### Break-Even Point
GraphRAG becomes more cost-effective after **1,667 questions**.

## Visualizations

See `reports/` directory for:
- Accuracy comparison charts
- Win/loss distribution
- Performance metrics (latency & tokens)
- Detailed benchmark table
- Cost analysis

## Conclusions

1. **FlatRAG wins on accuracy** (56.2% vs 49.6%)
2. **GraphRAG wins on cost** (42% cheaper per query)
3. **FlatRAG is faster** (1.98s vs 3.63s)
4. **GraphRAG needs improvement** in multi-hop reasoning

## Future Improvements

1. Enhance graph coverage with more relationships
2. Improve relevance scoring for better filtering
3. Optimize multi-hop traversal algorithms
4. Increase hybrid text chunk retrieval
5. Add community detection for better context

## Author

Lab 4 - AI in Action Phase 2
Date: May 5, 2026
