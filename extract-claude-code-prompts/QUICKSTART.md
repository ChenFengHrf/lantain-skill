# 快速开始指南

## 1️⃣ 提取提示（3 个命令）

```bash
cd /path/to/claude-code-proxy/front

# 步骤 1: 提取系统提示
python3 extract_from_ccswitch_log.py

# 步骤 2: 提取工具定义
python3 extract_tools.py

# 步骤 3: 组织成分类结构 ⭐ NEW
python3 organize_prompts.py
```

## 2️⃣ 查看结果

**主索引** (从这里开始):
```bash
cat claude-code-prompts/INDEX.md
```

**最常用的版本**:
```bash
cat claude-code-prompts/interactive-agent/2_1_84_f51.md
```

**工具定义**:
```bash
cat CLAUDE_CODE_TOOLS.md
```

## 3️⃣ 目录结构

```
claude-code-prompts/
├── INDEX.md                    # 📍 主索引（统计+导航）
│
├── interactive-agent/          # 💻 CLI 模式（354 个提示）
│   ├── INDEX.md               # 分类索引
│   ├── 2_1_78_13b.md          # v2.1.78.13b
│   ├── 2_1_81_df2.md          # v2.1.81.df2 (最常见，30%)
│   ├── 2_1_84_f51.md          # v2.1.84.f51 (27%)
│   └── ...
│
└── general/                    # 🎯 特殊模式（57 个提示）
    ├── INDEX.md               # 分类索引
    ├── 2_1_81_100.md          # 代码生成模式
    └── ...
```

## 4️⃣ 文件命名规则

| 版本号 | 文件名 | 说明 |
|--------|--------|------|
| 2.1.84.f51 | `2_1_84_f51.md` | 点号改为下划线 |
| 2.1.78.13b | `2_1_78_13b.md` | 保留完整版本标识 |

## 5️⃣ 每个文件包含什么

**头部信息**:
```markdown
# Interactive Agent CLI (2.1.84.f51)

**版本**: 2.1.84.f51
**入口点**: cli
**首次出现**: 2026-03-26 22:37:4
**模型**: glm-5
**大小**: 27,579 字节
```

**完整内容**:
- ✅ 完整的系统提示文本
- ✅ 所有章节（System, Doing tasks, Tools 等）
- ✅ 版本特有的细节
- ✅ 行为规范、安全策略、工具使用指南

## 6️⃣ 分类说明

### interactive-agent/
**主要 CLI 模式** - 软件工程任务
- 代码编辑和重构
- 调试和测试
- Git 工作流
- 工具编排

**识别特征**:
```
"You are an interactive agent" +
"software engineering tasks"
```

### general/
**特殊模式** - 其他场景
- 代码生成
- TDD 工作流
- 调试助手
- 实验性功能

**识别特征**:
```
"Generate code and I will" 或其他特殊目的
```

## 7️⃣ 统计信息

在 `INDEX.md` 中可以看到：

```
📊 版本分布:
- 2.1.81.df2: 123 次 (30%)
- 2.1.84.f51: 111 次 (27%)
- 2.1.81.b68: 84 次 (20%)
```

## 8️⃣ 快速查找

**找最新版本**:
```bash
ls -lt claude-code-prompts/interactive-agent/
```

**找特定版本**:
```bash
# 查找 2.1.84.f51
cat claude-code-prompts/interactive-agent/2_1_84_f51.md
```

**搜索内容**:
```bash
# 搜索包含 "TDD" 的提示
grep -r "TDD" claude-code-prompts/
```

## 9️⃣ 与旧版本对比

| 特性 | 旧版本 | 新版本 ✨ |
|------|--------|-----------|
| 命名 | "系统提示 1" | "Interactive Agent CLI (2.1.84.f51)" |
| 组织 | 扁平列表 | 分类目录 |
| 导航 | 单个大文件 | 每个分类有索引 |
| 统计 | 基础 | 版本分布 + 使用频率 |
| 可用性 | 难找特定版本 | 按分类轻松导航 |

## 🔟 完整工作流示例

```bash
# 1. 确认代理在运行
ps aux | grep cc-switch

# 2. 提取数据
cd /Users/renfenghuang/IdeaProjects/claude-code-proxy/front
python3 extract_from_ccswitch_log.py
python3 extract_tools.py
python3 organize_prompts.py

# 3. 查看主索引
cat claude-code-prompts/INDEX.md

# 4. 浏览分类
ls -la claude-code-prompts/interactive-agent/
cat claude-code-prompts/interactive-agent/INDEX.md

# 5. 查看最常用版本
cat claude-code-prompts/interactive-agent/2_1_84_f51.md | less

# 6. 搜索特定内容
grep -r "memory system" claude-code-prompts/
```

---

**💡 提示**: 从 `claude-code-prompts/INDEX.md` 开始，它包含完整的统计和导航信息！