"""
Tạo visualizations cho báo cáo GraphRAG vs FlatRAG
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load benchmark results
df = pd.read_csv('../src/data/benchmark_results.csv')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# 1. Accuracy Comparison
fig, ax = plt.subplots(1, 2, figsize=(14, 6))

# Overall accuracy
methods = ['GraphRAG', 'FlatRAG']
accuracies = [df['graphrag_score'].mean(), df['flatrag_score'].mean()]
colors = ['#2ecc71', '#3498db']

ax[0].bar(methods, accuracies, color=colors, alpha=0.8, edgecolor='black')
ax[0].set_ylabel('Accuracy', fontsize=12, fontweight='bold')
ax[0].set_title('Overall Accuracy Comparison', fontsize=14, fontweight='bold')
ax[0].set_ylim(0, 1)
for i, v in enumerate(accuracies):
    ax[0].text(i, v + 0.02, f'{v:.1%}', ha='center', fontweight='bold')

# By difficulty
difficulty_data = df.groupby('level')[['graphrag_score', 'flatrag_score']].mean()
x = range(len(difficulty_data))
width = 0.35

ax[1].bar([i - width/2 for i in x], difficulty_data['graphrag_score'],
          width, label='GraphRAG', color='#2ecc71', alpha=0.8, edgecolor='black')
ax[1].bar([i + width/2 for i in x], difficulty_data['flatrag_score'],
          width, label='FlatRAG', color='#3498db', alpha=0.8, edgecolor='black')

ax[1].set_xlabel('Difficulty Level', fontsize=12, fontweight='bold')
ax[1].set_ylabel('Accuracy', fontsize=12, fontweight='bold')
ax[1].set_title('Accuracy by Difficulty Level', fontsize=14, fontweight='bold')
ax[1].set_xticks(x)
ax[1].set_xticklabels(difficulty_data.index)
ax[1].legend()
ax[1].set_ylim(0, 1)

plt.tight_layout()
plt.savefig('accuracy_comparison.png', dpi=300, bbox_inches='tight')
print("✅ Saved: accuracy_comparison.png")

# 2. Win/Loss/Tie Distribution
fig, ax = plt.subplots(figsize=(8, 6))

results = []
for _, row in df.iterrows():
    if row['graphrag_score'] > row['flatrag_score']:
        results.append('GraphRAG Win')
    elif row['flatrag_score'] > row['graphrag_score']:
        results.append('FlatRAG Win')
    else:
        results.append('Tie')

result_counts = pd.Series(results).value_counts()
colors_pie = ['#2ecc71', '#3498db', '#95a5a6']

ax.pie(result_counts.values, labels=result_counts.index, autopct='%1.1f%%',
       colors=colors_pie, startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
ax.set_title('Win/Loss/Tie Distribution (20 Questions)', fontsize=14, fontweight='bold')

plt.savefig('win_loss_distribution.png', dpi=300, bbox_inches='tight')
print("✅ Saved: win_loss_distribution.png")

# 3. Performance Metrics
fig, ax = plt.subplots(1, 2, figsize=(14, 6))

# Latency comparison
latencies = [df['graphrag_latency_s'].mean(), df['flatrag_latency_s'].mean()]
ax[0].bar(methods, latencies, color=colors, alpha=0.8, edgecolor='black')
ax[0].set_ylabel('Average Latency (seconds)', fontsize=12, fontweight='bold')
ax[0].set_title('Response Time Comparison', fontsize=14, fontweight='bold')
for i, v in enumerate(latencies):
    ax[0].text(i, v + 0.1, f'{v:.2f}s', ha='center', fontweight='bold')

# Token usage
tokens = [df['graphrag_tokens'].sum(), df['flatrag_tokens'].sum()]
ax[1].bar(methods, tokens, color=colors, alpha=0.8, edgecolor='black')
ax[1].set_ylabel('Total Tokens Used', fontsize=12, fontweight='bold')
ax[1].set_title('Token Usage Comparison', fontsize=14, fontweight='bold')
for i, v in enumerate(tokens):
    ax[1].text(i, v + 1000, f'{v:,}', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('performance_metrics.png', dpi=300, bbox_inches='tight')
print("✅ Saved: performance_metrics.png")

print("\n📊 All visualizations created successfully!")
