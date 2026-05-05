"""
Tạo visualization của Neo4j knowledge graph
"""
from neo4j import GraphDatabase
import os
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import networkx as nx

load_dotenv()

driver = GraphDatabase.driver(
    os.environ.get('NEO4J_URI', 'bolt://localhost:7687'),
    auth=(os.environ.get('NEO4J_USER', 'neo4j'),
          os.environ.get('NEO4J_PASSWORD', 'password'))
)

# Query top entities and their relationships
with driver.session() as session:
    result = session.run("""
        MATCH (n:Entity)-[r]->(m:Entity)
        WHERE n.name IN ['OpenAI', 'Anthropic', 'Google', 'Microsoft', 'Meta Platforms']
        RETURN n.name AS source, type(r) AS relation, m.name AS target
        LIMIT 50
    """)

    edges = [(r['source'], r['target'], r['relation']) for r in result]

driver.close()

# Create network graph
G = nx.DiGraph()
for source, target, relation in edges:
    G.add_edge(source, target, label=relation)

# Draw graph
plt.figure(figsize=(16, 12))
pos = nx.spring_layout(G, k=2, iterations=50)

# Draw nodes
nx.draw_networkx_nodes(G, pos, node_color='lightblue',
                       node_size=3000, alpha=0.9)

# Draw edges
nx.draw_networkx_edges(G, pos, edge_color='gray',
                       arrows=True, arrowsize=20, alpha=0.6)

# Draw labels
nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')

plt.title('Knowledge Graph Visualization\n(Top 5 Companies and Their Relationships)',
          fontsize=16, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.savefig('knowledge_graph_visualization.png', dpi=300, bbox_inches='tight')
print("✅ Saved: knowledge_graph_visualization.png")
