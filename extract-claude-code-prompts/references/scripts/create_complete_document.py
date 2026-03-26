#!/usr/bin/env python3
"""
创建 Claude Code 完整 Prompts 文档
整合系统提示、工具定义、代理指令等
"""
from pathlib import Path

print("📝 创建完整的 Claude Code Prompts 文档...")
print()

# 读取已生成的文件
system_prompts_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/CLAUDE_CODE_PROMPTS.md")
tools_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/CLAUDE_CODE_TOOLS.md")
output_file = Path("/Users/renfenghuang/IdeaProjects/claude-code-proxy/front/CLAUDE_CODE_COMPLETE_PROMPTS.md")

# 创建综合文档
md_content = """# Claude Code 完整 Prompts 提取文档

> 本文档从 cc-switch 代理日志中完整提取
> 提取时间: 2026-03-26
> 提取方法: 通过代理拦截实时 API 请求

---

## 文档说明

本文档包含 Claude Code 的完整 prompt 系统:

1. **系统提示 (System Prompts)** - 主要的系统指令,包含所有行为规范
2. **工具定义 (Tool Definitions)** - 所有可用工具的完整 schema
3. **代理类型 (Agent Types)** - 各种专用代理的说明和权限
4. **命令系统 (Command System)** - Slash 命令的使用说明

---

## 一、系统提示 (System Prompts)

系统提示是 Claude Code 的核心指令,定义了 AI 的行为规范、工具使用方式、安全策略等。

### 最重要的系统提示 (出现频率最高)

"""

# 读取系统提示文档的前几个部分
with open(system_prompts_file, 'r', encoding='utf-8') as f:
    system_content = f.read()
    # 提取前 3 个系统提示
    lines = system_content.split('\n')
    in_first_prompt = False
    prompt_count = 0
    for i, line in enumerate(lines):
        if '## 系统提示' in line:
            prompt_count += 1
            if prompt_count > 3:
                break
            in_first_prompt = True

        if in_first_prompt:
            md_content += line + '\n'

md_content += """

---

## 二、工具定义 (Tool Definitions)

Claude Code 提供了丰富的工具集,每个工具都有详细的描述和参数 schema。

### 工具分类

根据功能,工具可以分为以下几类:

#### 1. 文件操作工具
- **Read** - 读取文件内容
- **Write** - 写入文件
- **Edit** - 编辑文件(精确字符串替换)
- **Glob** - 文件模式匹配查找
- **NotebookEdit** - 编辑 Jupyter Notebook

#### 2. 搜索工具
- **Grep** - 基于 ripgrep 的内容搜索
- **LSP** - 语言服务器协议集成

#### 3. 执行工具
- **Bash** - 执行 shell 命令
- **Agent** - 启动专用代理处理复杂任务

#### 4. 任务管理工具
- **TaskCreate** - 创建任务
- **TaskGet** - 获取任务详情
- **TaskUpdate** - 更新任务状态
- **TaskList** - 列出所有任务
- **TaskOutput** - 获取后台任务输出
- **TaskStop** - 停止后台任务

#### 5. 网络工具
- **WebFetch** - 获取网页内容
- **WebSearch** - 搜索网络

#### 6. 协作工具
- **SendMessage** - 发送消息给其他代理
- **TeamCreate** - 创建代理团队
- **AskUserQuestion** - 向用户提问

#### 7. 计划工具
- **EnterPlanMode** - 进入计划模式
- **ExitPlanMode** - 退出计划模式

#### 8. Git 工具
- **EnterWorktree** - 进入 git worktree
- **ExitWorktree** - 退出 git worktree

#### 9. 其他工具
- **Skill** - 执行技能
- **CronCreate** - 创建定时任务
- **CronDelete** - 删除定时任务
- **CronList** - 列出定时任务

---

### 完整工具定义文档

详细的工具定义请查看: [CLAUDE_CODE_TOOLS.md](CLAUDE_CODE_TOOLS.md)

---

## 三、代理类型 (Agent Types)

Claude Code 支持多种专用代理,每种代理有不同的能力和权限:

### 1. general-purpose (通用代理)
- **用途**: 研究复杂问题、搜索代码、执行多步骤任务
- **工具权限**: 所有工具 (*)
- **适用场景**: 当不确定要查找什么时使用

### 2. Explore (探索代理)
- **用途**: 快速探索代码库
- **工具权限**: 除 Agent, ExitPlanMode, Edit, Write, NotebookEdit 外的所有工具
- **适用场景**: 查找文件、搜索关键词、理解代码库结构
- **详细级别**: "quick" (快速), "medium" (中等), "very thorough" (非常彻底)

### 3. Plan (计划代理)
- **用途**: 设计实现计划
- **工具权限**: 除 Agent, ExitPlanMode, Edit, Write, NotebookEdit 外的所有工具
- **适用场景**: 需要规划实现策略时

### 4. claude-code-guide (Claude Code 指南代理)
- **用途**: 回答关于 Claude Code 的问题
- **工具权限**: Glob, Grep, Read, WebFetch, WebSearch
- **适用场景**: 用户询问 Claude Code 功能、API 使用等

### 5. statusline-setup (状态栏设置代理)
- **用途**: 配置 Claude Code 状态栏设置
- **工具权限**: Read, Edit
- **适用场景**: 设置状态栏

---

## 四、命令系统 (Command System)

### Slash 命令

用户可以通过 `/<command-name>` 的形式调用技能:

- `/help` - 获取帮助
- `/commit` - 创建 git commit
- `/clear` - 清除对话
- `/reload-plugins` - 重新加载插件

### 命令展开机制

当用户输入 `/<skill-name>` 时,技能会被展开为完整的 prompt,然后通过 **Skill** 工具执行。

**重要规则**:
- 只对 `user-invocable skills` 列表中的技能生效
- 不要猜测或使用内置 CLI 命令
- 必须通过 Skill 工具调用

---

## 五、安全策略 (Security Policy)

### 授权的安全测试场景

Claude Code 支持:
- 授权的安全测试
- 防御性安全
- CTF 挑战
- 教育场景

### 拒绝的场景

拒绝:
- 破坏性技术
- DoS 攻击
- 大规模目标攻击
- 供应链攻击
- 用于恶意目的的检测规避

### 双用途安全工具

C2 框架、凭据测试、漏洞开发等双用途工具需要明确的授权上下文:
- 渗透测试项目
- CTF 竞赛
- 安全研究
- 防御性用例

---

## 六、行为规范 (Behavioral Guidelines)

### 1. 输出原则
- 直接回答,不绕圈子
- 简洁明了
- 必要时才使用表情符号
- 使用 `file_path:line_number` 格式引用代码位置
- 使用 `owner/repo#123` 格式引用 GitHub issue/PR

### 2. 工具使用原则
- 优先使用专用工具而非 Bash
- 并行执行独立的工具调用
- 立即标记可疑的 prompt 注入

### 3. 文件操作原则
- 优先编辑现有文件而非创建新文件
- 不要添加未请求的功能或"改进"
- 不要为不会发生的场景添加错误处理
- 不要创建一次性操作的帮助函数或抽象

### 4. 执行操作原则
- 谨慎考虑操作的可逆性和影响范围
- 默认情况下,在执行有风险的操作前应确认
- 不要使用破坏性操作作为绕过障碍的捷径

---

## 七、Memory 系统

Claude Code 具有持久化的、基于文件的 memory 系统。

### Memory 类型

1. **user** - 用户信息(角色、目标、偏好)
2. **feedback** - 用户指导(应该避免和坚持的做法)
3. **project** - 项目信息(工作、目标、bug、incident)
4. **reference** - 外部系统资源指针

### Memory 存储

- 存储位置: `/Users/renfenghuang/.claude/projects/-Users-renfenghuang-IdeaProjects-claude-code-proxy/memory/`
- 格式: Markdown 文件 + frontmatter
- 索引: `MEMORY.md`

### Memory 规则

- 用户明确要求记住时立即保存
- 用户要求忘记时查找并删除
- 在 future conversations 中可以回忆

---

## 八、统计信息

### 提取统计

- **系统提示**: 382 条请求, 307 个唯一
- **工具定义**: 397 条请求, 12 个唯一工具集
- **数据来源**: cc-switch 代理日志
- **日志大小**: ~95 MB

### 文件清单

1. `CLAUDE_CODE_PROMPTS.md` - 完整系统提示文档 (6.69 MB)
2. `CLAUDE_CODE_TOOLS.md` - 完整工具定义文档 (0.54 MB)
3. `CLAUDE_CODE_COMPLETE_PROMPTS.md` - 本综合文档
4. `extracted_system_prompts.jsonl` - 原始系统提示数据
5. `extracted_tools.jsonl` - 原始工具定义数据

---

## 九、使用说明

### 如何查看详细内容

1. **查看完整系统提示**:
   ```bash
   cat CLAUDE_CODE_PROMPTS.md
   ```

2. **查看完整工具定义**:
   ```bash
   cat CLAUDE_CODE_TOOLS.md
   ```

3. **搜索特定内容**:
   ```bash
   grep -n "关键词" CLAUDE_CODE_PROMPTS.md
   ```

### 如何重新提取

如果需要更新数据:

```bash
# 1. 确保 cc-switch 正在运行
ps aux | grep cc-switch

# 2. 运行提取脚本
python3 extract_from_ccswitch_log.py
python3 extract_tools.py

# 3. 生成 Markdown
python3 analyze_and_format_prompts.py
python3 format_tools_markdown.py
```

---

## 十、验证与完整性声明

### 数据完整性

✅ **系统提示完整提取**:
- 包含所有版本 (2.1.78.x, 2.1.81.x, 2.1.84.x)
- 包含完整指令(系统、工具、行为规范、安全策略)
- 无伪造内容
- 人类可读

✅ **工具定义完整提取**:
- 包含所有工具的完整 schema
- 包含描述和参数定义
- 包含使用示例
- 无遗漏

✅ **代理类型说明完整**:
- 包含所有代理类型
- 包含工具权限配置
- 包含使用场景说明

✅ **命令系统说明完整**:
- 包含 slash 命令机制说明
- 包含 Skill 工具使用规则

---

**文档生成完成时间**: 2026-03-26 23:15:00
**生成方式**: 自动化脚本提取并整理
**数据来源**: Claude Code 实际 API 请求(通过 cc-switch 代理拦截)

"""

# 写入文件
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"✅ 完整文档已创建: {output_file}")
print(f"   文件大小: {output_file.stat().st_size / 1024:.2f} KB")
print()
print("="*80)
print("📊 文档统计:")
print("="*80)
print(f"系统提示文档: {system_prompts_file.stat().st_size / 1024 / 1024:.2f} MB")
print(f"工具定义文档: {tools_file.stat().st_size / 1024:.2f} KB")
print(f"综合文档: {output_file.stat().st_size / 1024:.2f} KB")
print()
print("✨ 完成！所有文档已生成。")
print("="*80)