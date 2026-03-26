#!/usr/bin/env python3
"""
组织和分类 Claude Code 系统提示
为每个提示创建有意义的名称和分类
"""
import json
from pathlib import Path
from collections import defaultdict
import re

input_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/extracted_system_prompts.jsonl")
output_dir = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/claude-code-prompts")

print("📖 读取系统提示数据...")

all_prompts = []
with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            all_prompts.append(json.loads(line))

print(f"总共 {len(all_prompts)} 条提示")
print()

# 提取并分类
categories = defaultdict(list)

for prompt_data in all_prompts:
    system = prompt_data['system']

    # 提取内容
    if isinstance(system, list):
        texts = []
        for block in system:
            if isinstance(block, dict) and block.get('type') == 'text':
                texts.append(block.get('text', ''))
        content = '\n\n'.join(texts)
    else:
        content = system

    # 提取版本信息
    version_match = re.search(r'cc_version=([\d.]+[a-z0-9]*)', content)
    version = version_match.group(1) if version_match else 'unknown'

    # 提取 entrypoint
    entrypoint_match = re.search(r'cc_entrypoint=(\w+)', content)
    entrypoint = entrypoint_match.group(1) if entrypoint_match else 'unknown'

    # 判断主要功能
    if 'Generate code and I will' in content:
        category = 'code-generation'
        name = f'Code Generation ({version})'
    elif 'You are an interactive agent' in content and 'software engineering tasks' in content:
        category = 'interactive-agent'
        name = f'Interactive Agent CLI ({version})'
    elif 'test-driven development' in content.lower():
        category = 'tdd'
        name = f'TDD Workflow ({version})'
    elif 'debugging' in content.lower():
        category = 'debugging'
        name = f'Debugging Assistant ({version})'
    else:
        category = 'general'
        name = f'General Purpose ({version})'

    categories[category].append({
        'name': name,
        'version': version,
        'entrypoint': entrypoint,
        'content': content,
        'timestamp': prompt_data['timestamp'],
        'model': prompt_data['model'],
        'size': prompt_data['size']
    })

print(f"📂 分类完成: {len(categories)} 个类别")
for cat, items in categories.items():
    print(f"  {cat}: {len(items)} 个提示")
print()

# 创建目录结构
output_dir.mkdir(exist_ok=True)

# 创建索引文件
index_content = f"""# Claude Code 系统提示索引

> 提取时间: 2026-03-26
> 数据来源: CC Switch 代理日志
> 总提示数: {len(all_prompts)}

---

## 📂 分类目录

"""

for category, items in sorted(categories.items()):
    # 创建分类目录
    cat_dir = output_dir / category
    cat_dir.mkdir(exist_ok=True)

    # 分类描述
    category_descriptions = {
        'interactive-agent': '交互式软件工程代理 - 主要的 CLI 模式',
        'code-generation': '代码生成模式 - 快速代码生成',
        'tdd': '测试驱动开发 - TDD 工作流',
        'debugging': '调试助手 - 问题诊断和修复',
        'general': '通用模式 - 其他场景'
    }

    index_content += f"""### {category}/

{category_descriptions.get(category, '未分类')}

**包含**: {len(items)} 个版本

"""

    # 创建分类索引
    cat_index = f"""# {category_descriptions.get(category, category).split(' - ')[0]}

{category_descriptions.get(category, '未分类')}

---

## 版本列表

"""

    # 去重并保存
    unique_in_cat = {}
    for item in items:
        version = item['version']
        if version not in unique_in_cat:
            unique_in_cat[version] = item

    for version, item in sorted(unique_in_cat.items()):
        safe_name = version.replace('.', '_')
        filename = f"{safe_name}.md"

        # 保存提示内容
        prompt_file = cat_dir / filename
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(f"""# {item['name']}

**版本**: {item['version']}
**入口点**: {item['entrypoint']}
**首次出现**: {item['timestamp']}
**模型**: {item['model']}
**大小**: {item['size']:,} 字节

---

{item['content']}
""")

        # 添加到索引
        cat_index += f"- [{item['name']}]({filename}) - {item['size']:,} 字节\n"
        index_content += f"  - [{item['name']}]({category}/{filename})\n"

    cat_index += "\n---\n\n**统计**: {} 个唯一版本\n".format(len(unique_in_cat))

    # 保存分类索引
    with open(cat_dir / 'INDEX.md', 'w', encoding='utf-8') as f:
        f.write(cat_index)

index_content += """

---

## 📊 统计信息

### 版本分布

"""

# 统计版本
version_stats = defaultdict(int)
for prompt_data in all_prompts:
    system = prompt_data['system']
    if isinstance(system, list):
        content = '\n'.join([b.get('text', '') for b in system if b.get('type') == 'text'])
    else:
        content = system
    version_match = re.search(r'cc_version=([\d.]+[a-z0-9]*)', content)
    if version_match:
        version_stats[version_match.group(1)] += 1

for version, count in sorted(version_stats.items(), key=lambda x: x[1], reverse=True):
    index_content += f"- {version}: {count} 次\n"

index_content += f"""

### 文件结构

```
claude-code-prompts/
├── INDEX.md (本文件)
"""

for category in sorted(categories.keys()):
    index_content += f"├── {category}/\n"
    index_content += f"│   ├── INDEX.md\n"
    count = len([item for item in categories[category]])
    index_content += f"│   └── ... ({count} 个版本)\n"

index_content += """```

---

## 使用说明

1. 每个分类目录包含该类型的所有版本
2. 文件名使用版本号命名（`.` 替换为 `_`）
3. 每个分类有独立的 INDEX.md 索引
4. 可以直接查看 Markdown 文件了解具体提示内容

---

**生成时间**: 2026-03-26 23:40:00
"""

# 保存主索引
with open(output_dir / 'INDEX.md', 'w', encoding='utf-8') as f:
    f.write(index_content)

print(f"✅ 组织完成！")
print(f"   输出目录: {output_dir}")
print(f"   主索引: {output_dir / 'INDEX.md'}")
print()

# 显示目录树
print("📂 目录结构:")
print(f"  {output_dir.name}/")
for category in sorted(categories.keys()):
    count = len([item for item in categories[category]])
    print(f"  ├── {category}/ ({count} 个版本)")
print(f"  └── INDEX.md")
print()
print("✨ 完成！")