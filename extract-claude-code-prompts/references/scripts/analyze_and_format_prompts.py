#!/usr/bin/env python3
"""
分析并整理从 cc-switch 提取的系统提示
创建人类可读的 Markdown 文档
"""
import json
from pathlib import Path
from collections import Counter
import hashlib

input_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/extracted_system_prompts.jsonl")
output_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/CLAUDE_CODE_PROMPTS.md")

print("📖 读取提取的系统提示...")

all_prompts = []
with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            all_prompts.append(json.loads(line))

print(f"总共提取: {len(all_prompts)} 条系统提示")
print()

# 提取并去重系统提示
print("🔍 分析系统提示内容...")

unique_systems = {}
system_types = Counter()

for prompt in all_prompts:
    system = prompt['system']

    # 计算 hash 用于去重
    if isinstance(system, str):
        content_hash = hashlib.md5(system.encode()).hexdigest()
        content = system
        system_types['string'] += 1
    elif isinstance(system, list):
        # 提取所有文本块的内容
        texts = []
        for block in system:
            if isinstance(block, dict) and block.get('type') == 'text':
                texts.append(block.get('text', ''))

        content = '\n\n'.join(texts)
        content_hash = hashlib.md5(content.encode()).hexdigest()
        system_types['list'] += 1
    else:
        continue

    if content_hash not in unique_systems:
        unique_systems[content_hash] = {
            'content': content,
            'first_seen': prompt['timestamp'],
            'model': prompt['model'],
            'count': 1
        }
    else:
        unique_systems[content_hash]['count'] += 1

print(f"系统提示类型分布: {dict(system_types)}")
print(f"去重后唯一系统提示: {len(unique_systems)}")
print()

# 按出现次数排序
sorted_systems = sorted(
    unique_systems.values(),
    key=lambda x: x['count'],
    reverse=True
)

print("📝 创建 Markdown 文档...")

# 生成 Markdown 文档
md_content = f"""# Claude Code 系统提示完整提取

> 本文档从 cc-switch 代理日志中提取并整理
> 总请求数: {len(all_prompts)}
> 唯一系统提示: {len(unique_systems)}

---

## 目录

"""

# 添加目录
for i, sys in enumerate(sorted_systems, 1):
    preview = sys['content'][:100].replace('\n', ' ')
    md_content += f"{i}. [系统提示 {i}](#系统提示-{i}) (出现 {sys['count']} 次)\n"

md_content += "\n---\n\n"

# 添加每个系统提示
for i, sys in enumerate(sorted_systems, 1):
    md_content += f"""## 系统提示 {i}

**首次出现**: {sys['first_seen']}
**模型**: {sys['model']}
**出现次数**: {sys['count']}
**字符数**: {len(sys['content']):,}

---

{sys['content']}

---

"""

# 写入文件
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"✅ Markdown 文档已创建: {output_file}")
print(f"   文件大小: {output_file.stat().st_size / 1024 / 1024:.2f} MB")
print()

# 显示统计信息
print("="*80)
print("📊 统计信息:")
print("="*80)
print(f"最常出现的系统提示 (前 5):")
for i, sys in enumerate(sorted_systems[:5], 1):
    preview = sys['content'][:150].replace('\n', ' ')
    print(f"\n{i}. 出现 {sys['count']} 次")
    print(f"   预览: {preview}...")

print()
print("="*80)
print("✨ 完成！")
print("="*80)