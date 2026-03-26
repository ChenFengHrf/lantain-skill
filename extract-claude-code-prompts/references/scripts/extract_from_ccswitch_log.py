#!/usr/bin/env python3
"""
从 cc-switch 日志中提取系统提示
"""
import json
import re
from pathlib import Path

log_file = Path("/Users/renfenghuang/.cc-switch/logs/cc-switch.log")
output_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/extracted_system_prompts.jsonl")

print("📖 读取 cc-switch 日志文件...")
print(f"日志文件: {log_file}")
print(f"输出文件: {output_file}")
print()

# 查找包含 "system" 字段的请求体
pattern = r'\[DEBUG\]\[cc_switch_lib::proxy::forwarder\] \[Claude\] >>> 请求体内容 \((\d+)字节\): ({.*})'

system_prompts = []
line_count = 0
matched_count = 0

with open(log_file, 'r', encoding='utf-8') as f:
    for line in f:
        line_count += 1
        if '请求体内容' in line and '"system"' in line:
            try:
                # 提取 JSON 部分
                match = re.search(pattern, line)
                if match:
                    size = int(match.group(1))
                    json_str = match.group(2)
                    data = json.loads(json_str)

                    if 'system' in data:
                        matched_count += 1
                        timestamp = line[1:20]  # 提取时间戳

                        system_prompts.append({
                            'timestamp': timestamp,
                            'size': size,
                            'model': data.get('model', 'N/A'),
                            'system': data['system']
                        })

                        if matched_count % 10 == 0:
                            print(f"  已找到 {matched_count} 个系统提示...")

            except json.JSONDecodeError:
                pass
            except Exception as e:
                print(f"  警告: 第 {line_count} 行解析错误: {e}")

print()
print(f"✅ 扫描完成！")
print(f"  总行数: {line_count:,}")
print(f"  找到系统提示: {matched_count}")
print()

# 保存到文件
with open(output_file, 'w', encoding='utf-8') as f:
    for prompt in system_prompts:
        f.write(json.dumps(prompt, ensure_ascii=False) + '\n')

print(f"💾 已保存到: {output_file}")
print()

# 显示第一个系统提示的信息
if system_prompts:
    print("="*80)
    print("📄 第一个系统提示预览:")
    print("="*80)
    first = system_prompts[0]
    print(f"时间: {first['timestamp']}")
    print(f"模型: {first['model']}")
    print(f"大小: {first['size']:,} 字节")

    system = first['system']
    if isinstance(system, str):
        print(f"系统提示类型: 字符串")
        print(f"长度: {len(system):,} 字符")
        print()
        print("前 500 字符:")
        print(system[:500])
        print("...")
    elif isinstance(system, list):
        print(f"系统提示类型: 数组")
        print(f"块数: {len(system)}")
        for i, block in enumerate(system[:3]):
            if block.get('type') == 'text':
                text = block.get('text', '')
                print(f"\n块 {i+1} (前 200 字符):")
                print(text[:200])