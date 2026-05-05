# Benchmark Comparison: GraphRAG vs FlatRAG

## Overall Performance Summary

| Metric | GraphRAG | FlatRAG | Difference |
|--------|----------|---------|------------|
| **Average Accuracy** | 49.6% | 56.2% | -6.6% |
| **Average Latency** | 3.63s | 1.98s | +1.65s |
| **Total Tokens** | 39,637 | 72,549 | -32,912 |
| **Wins** | 3/20 | 7/20 | - |
| **Ties** | 10/20 | 10/20 | - |

## Performance by Difficulty Level

| Level | GraphRAG Accuracy | FlatRAG Accuracy | Gap |
|-------|-------------------|------------------|-----|
| **EASY** | 80.0% | 83.3% | -3.3% |
| **MEDIUM** | 41.0% | 52.0% | -11.0% |
| **HARD** | 38.0% | 43.0% | -5.0% |

## Detailed Question-by-Question Results

| # | Level | Question | GraphRAG Score | FlatRAG Score | Winner |
|---|-------|----------|----------------|---------------|--------|
| 1 | EASY | When was OpenAI founded and who were its co-founders? | 0.40 | 1.00 | FlatRAG |
| 2 | EASY | Where is Anthropic headquartered and who are its co-founders? | 1.00 | 0.75 | GraphRAG |
| 3 | EASY | What is Google DeepMind known for and which company acquired the original DeepMind? | 0.50 | 0.83 | FlatRAG |
| 4 | EASY | What is Mistral AI and who founded it? | 0.71 | 0.71 | Tie |
| 5 | EASY | What is Perplexity AI and what is its main product? | 0.67 | 0.67 | Tie |
| 6 | MEDIUM | Which AI companies in the dataset were founded by former OpenAI employees? | 0.00 | 0.00 | Tie |
| 7 | MEDIUM | What AI research lab did Elon Musk co-found, and why did he later leave? | 0.17 | 0.50 | FlatRAG |
| 8 | MEDIUM | What is Inflection AI and what happened to the company and its founders? | 0.86 | 1.00 | Tie |
| 9 | MEDIUM | What AI companies or projects has Microsoft invested in or acquired? | 0.17 | 0.33 | FlatRAG |
| 10 | MEDIUM | What large language models has Meta AI developed and released? | 0.20 | 0.80 | FlatRAG |
| 11 | MEDIUM | Which company developed AlphaFold and what scientific problem does it solve? | 0.00 | 0.43 | FlatRAG |
| 12 | MEDIUM | What is Cohere and which major cloud or tech companies have partnered with it? | 0.50 | 0.75 | FlatRAG |
| 13 | HARD | Trace the investment connections: which Big Tech companies have invested in OpenAI or Anthropic? | 0.29 | 0.71 | FlatRAG |
| 14 | HARD | Which AI safety or research leaders left OpenAI and subsequently joined Anthropic? | 0.38 | 0.00 | GraphRAG |
| 15 | HARD | What is the corporate structure relationship between Google, Alphabet, and DeepMind? | 0.56 | 0.78 | FlatRAG |
| 16 | HARD | How have Amazon Web Services and Google Cloud each positioned themselves in the AI market? | 0.43 | 0.43 | Tie |
| 17 | HARD | How are Sam Altman, Elon Musk, and Reid Hoffman connected through the history of OpenAI? | 0.56 | 0.78 | FlatRAG |
| 18 | HARD | What AI models or products were developed by companies that were later acquired? | 0.33 | 0.44 | Tie |
| 19 | HARD | Which companies in the dataset that compete with Google in search have also developed AI? | 0.12 | 0.25 | Tie |
| 20 | HARD | Identify a 3-hop chain: a researcher who left Google to join another AI company that then partnered with a third company. | 0.10 | 0.20 | Tie |

## Key Insights

### GraphRAG Strengths
- **Token Efficiency**: Uses 45% fewer tokens than FlatRAG (39,637 vs 72,549)
- **EASY Questions**: Performs nearly as well as FlatRAG (80% vs 83%)
- **Specific Entity Queries**: Good at answering questions about specific companies when relationships are well-defined

### GraphRAG Weaknesses
- **Multi-hop Reasoning**: Struggles with complex chains (HARD questions: 38%)
- **Incomplete Coverage**: Missing some relationships in the knowledge graph
- **Noise Filtering**: Still retrieving some irrelevant relationships

### FlatRAG Strengths
- **Consistency**: More stable performance across difficulty levels
- **Speed**: 45% faster response time (1.98s vs 3.63s)
- **Text Coverage**: Better at finding information in unstructured text

### FlatRAG Weaknesses
- **Token Usage**: Requires 83% more tokens than GraphRAG
- **Structured Queries**: Less efficient for relationship-based questions

## Recommendations for Improvement

1. **Enhance Graph Coverage**: Add more entity relationships, especially for employment history and company transitions
2. **Improve Relevance Scoring**: Better filtering of noise relationships
3. **Hybrid Approach**: Increase text chunk retrieval from 3 to 5 chunks
4. **Multi-hop Optimization**: Improve BFS traversal for complex relationship chains
