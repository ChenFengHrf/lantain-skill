#!/usr/bin/env python3
"""
从 cc-switch 日志中提取工具定义
"""
import json
import re
from pathlib import Path
from collections import Counter
import hashlib

log_file = Path("/Users/renfenghuang/.cc-switch/logs/cc-switch.log")
output_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/extracted_tools.jsonl")

print("📖 读取 cc-switch 日志文件...")
print(f"日志文件: {log_file}")
print(f"输出文件: {output_file}")
print()

# 查找包含 "tools" 字段的请求体
pattern = r'\[DEBUG\]\[cc_switch_lib::proxy::forwarder\] \[Claude\] >>> 请求体内容 \((\d+)字节\): ({.*})'

tools_definitions = []
line_count = 0
matched_count = 0

with open(log_file, 'r', encoding='utf-8') as f:
    for line in f:
        line_count += 1
        if '请求体内容' in line and '"tools"' in line:
            try:
                # 提取 JSON 部分
                match = re.search(pattern, line)
                if match:
                    size = int(match.group(1))
                    json_str = match.group(2)
                    data = json.loads(json_str)

                    if 'tools' in data:
                        matched_count += 1
                        timestamp = line[1:20]  # 提取时间戳

                        tools = data['tools']

                        # 为工具列表创建 hash
                        tools_json = json.dumps(tools, sort_keys=True)
                        tools_hash = hashlib.md5(tools_json.encode()).hexdigest()

                        tools_definitions.append({
                            'timestamp': timestamp,
                            'size': size,
                            'model': data.get('model', 'N/A'),
                            'tools': tools,
                            'hash': tools_hash
                        })

                        if matched_count % 10 == 0:
                            print(f"  已找到 {matched_count} 个工具定义...")

            except json.JSONDecodeError:
                pass
            except Exception as e:
                print(f"  警告: 第 {line_count} 行解析错误: {e}")

print()
print(f"✅ 扫描完成！")
print(f"  总行数: {line_count:,}")
print(f"  找到工具定义: {matched_count}")
print()

# 去重
unique_tools = {}
for td in tools_definitions:
    h = td['hash']
    if h not in unique_tools:
        unique_tools[h] = {
            'tools': td['tools'],
            'first_seen': td['timestamp'],
            'model': td['model'],
            'count': 1
        }
    else:
        unique_tools[h]['count'] += 1

print(f"去重后唯一工具定义: {len(unique_tools)}")
print()

# 保存到文件
with open(output_file, 'w', encoding='utf-8') as f:
    for td in tools_definitions:
        f.write(json.dumps(td, ensure_ascii=False) + '\n')

print(f"💾 已保存到: {output_file}")
print()

# 分析第一个工具定义
if unique_tools:
    first_hash = list(unique_tools.keys())[0]
    first_tools = unique_tools[first_hash]

    print("="*80)
    print("🔧 第一个工具定义预览:")
    print("="*80)
    print(f"时间: {first_tools['first_seen']}")
    print(f"模型: {first_tools['model']}")
    print(f"出现次数: {first_tools['count']}")
    print(f"工具数量: {len(first_tools['tools'])}")
    print()

    # 列出所有工具名称
    print("工具列表:")
    for i, tool in enumerate(first_tools['tools'][:10], 1):
        name = tool.get('name', 'unknown')
        description = tool.get('description', '')[:100]
        print(f"  {i}. {name}")
        print(f"     {description}...")

    if len(first_tools['tools']) > 10:
        print(f"  ... 还有 {len(first_tools['tools']) - 10} 个工具")