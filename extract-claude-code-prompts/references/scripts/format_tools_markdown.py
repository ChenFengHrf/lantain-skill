#!/usr/bin/env python3
"""
格式化工具定义为 Markdown 文档
"""
import json
from pathlib import Path
from collections import Counter

input_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/extracted_tools.jsonl")
output_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/CLAUDE_CODE_TOOLS.md")

print("📖 读取工具定义...")

all_tools = []
with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            all_tools.append(json.loads(line))

print(f"总共提取: {len(all_tools)} 条工具定义")
print()

# 提取唯一的工具集
unique_toolsets = {}
for td in all_tools:
    h = td['hash']
    if h not in unique_toolsets:
        unique_toolsets[h] = {
            'tools': td['tools'],
            'first_seen': td['timestamp'],
            'model': td['model'],
            'count': 1
        }
    else:
        unique_toolsets[h]['count'] += 1

print(f"唯一工具集: {len(unique_toolsets)}")
print()

# 按出现次数排序
sorted_toolsets = sorted(
    unique_toolsets.values(),
    key=lambda x: x['count'],
    reverse=True
)

print("📝 创建 Markdown 文档...")

# 生成 Markdown 文档
md_content = f"""# Claude Code 工具定义完整提取

> 本文档从 cc-switch 代理日志中提取并整理
> 总请求数: {len(all_tools)}
> 唯一工具集: {len(unique_toolsets)}

---

## 目录

"""

# 添加目录
for i, ts in enumerate(sorted_toolsets, 1):
    preview = len(ts['tools'])
    md_content += f"{i}. [工具集 {i}](#工具集-{i}) ({preview} 个工具, 出现 {ts['count']} 次)\n"

md_content += "\n---\n\n"

# 添加每个工具集
for i, ts in enumerate(sorted_toolsets, 1):
    md_content += f"""## 工具集 {i}

**首次出现**: {ts['first_seen']}
**模型**: {ts['model']}
**出现次数**: {ts['count']}
**工具数量**: {len(ts['tools'])}

---

"""

    # 列出所有工具
    for j, tool in enumerate(ts['tools'], 1):
        name = tool.get('name', 'unknown')
        description = tool.get('description', '')

        md_content += f"### {j}. {name}\n\n"
        md_content += f"**描述:**\n\n{description}\n\n"

        # 添加参数schema
        if 'input_schema' in tool:
            schema = tool['input_schema']
            md_content += "**参数 Schema:**\n\n"
            md_content += "```json\n"
            md_content += json.dumps(schema, indent=2, ensure_ascii=False)
            md_content += "\n```\n\n"

        md_content += "---\n\n"

# 写入文件
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"✅ Markdown 文档已创建: {output_file}")
print(f"   文件大小: {output_file.stat().st_size / 1024 / 1024:.2f} MB")
print()

# 显示统计信息
print("="*80)
print("📊 工具统计:")
print("="*80)

# 统计所有工具名称
all_tool_names = []
for ts in sorted_toolsets:
    for tool in ts['tools']:
        all_tool_names.append(tool.get('name', 'unknown'))

tool_counts = Counter(all_tool_names)
print(f"\n最常见的工具 (前 10):")
for name, count in tool_counts.most_common(10):
    print(f"  {name}: {count} 次")

print()
print("="*80)
print("✨ 完成！")
print("="*80)