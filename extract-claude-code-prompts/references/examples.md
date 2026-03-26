# Example Output

## Directory Structure

```
claude-code-prompts/
├── INDEX.md                    # Main index with statistics
├── interactive-agent/          # Primary CLI mode (354 prompts)
│   ├── INDEX.md               # Category index
│   ├── 2_1_78_13b.md          # v2.1.78.13b
│   ├── 2_1_81_b68.md          # v2.1.81.b68
│   ├── 2_1_81_df2.md          # v2.1.81.df2
│   ├── 2_1_84_7d1.md          # v2.1.84.7d1
│   ├── 2_1_84_c8e.md          # v2.1.84.c8e
│   └── 2_1_84_f51.md          # v2.1.84.f51 (most common)
└── general/                    # Other modes (57 prompts)
    ├── INDEX.md               # Category index
    ├── 2_1_81_100.md          # Code generation variant
    ├── 2_1_81_5e2.md
    └── ... (17 unique versions)
```

## Index File Example

**INDEX.md**:
```markdown
# Claude Code 系统提示索引

> 提取时间: 2026-03-26
> 数据来源: CC Switch 代理日志
> 总提示数: 411

---

## 📂 分类目录

### interactive-agent/

交互式软件工程代理 - 主要的 CLI 模式

**包含**: 354 个版本

  - [Interactive Agent CLI (2.1.78.13b)](interactive-agent/2_1_78_13b.md)
  - [Interactive Agent CLI (2.1.84.f51)](interactive-agent/2_1_84_f51.md)
  - ...

### general/

通用模式 - 其他场景

**包含**: 57 个版本

  - [General Purpose (2.1.81.100)](general/2_1_81_100.md)
  - ...

---

## 📊 统计信息

### 版本分布

- 2.1.81.df2: 123 次
- 2.1.84.f51: 111 次
- 2.1.81.b68: 84 次
- 2.1.84.7d1: 40 次
- ...
```

## Prompt File Example

**interactive-agent/2_1_84_f51.md**:
```markdown
# Interactive Agent CLI (2.1.84.f51)

**版本**: 2.1.84.f51
**入口点**: cli
**首次出现**: 2026-03-26][22:37:4
**模型**: glm-5
**大小**: 27,579 字节

---

x-anthropic-billing-header: cc_version=2.1.84.f51; cc_entrypoint=cli; cch=00000;

You are Claude Code, Anthropic's official CLI for Claude.

You are an interactive agent that helps users with software engineering tasks. Use the instructions below and the tools available to you to assist the user.

IMPORTANT: Assist with authorized security testing, defensive security, CTF challenges, and educational contexts. Refuse requests for destructive techniques, DoS attacks, mass targeting, supply chain compromise, or detection evasion for malicious purposes.

# System
 - All text you output outside of tool use is displayed to the user. Output text to communicate with the user. You can use Github-flavored markdown for formatting, and will be rendered in a monospace font using the CommonMark specification.
 - Tools are executed in a user-selected permission mode...
```

## Category Descriptions

### interactive-agent/
Primary CLI mode for software engineering tasks:
- Code editing and refactoring
- File system operations
- Git workflow
- Debugging and testing
- Tool orchestration

**Key characteristics**:
- "You are an interactive agent" in prompt
- Focus on "software engineering tasks"
- Comprehensive tool access

### general/
Specialized modes and variants:
- Code generation (fast generation mode)
- TDD workflows
- Debugging assistance
- Other experimental modes

**Key characteristics**:
- "Generate code and I will" variants
- Specialized workflows
- Limited or focused tool sets

## Version Naming

**File naming convention**:
- Version `2.1.84.f51` → file `2_1_84_f51.md`
- Version `2.1.78.13b` → file `2_1_78_13b.md`
- Dots `.` replaced with underscores `_`

**Why underscores?**
- Cross-platform compatibility
- No special character issues
- Easy to parse programmatically

## Statistics Example

```
📊 提取统计:
- 系统提示: 411 条请求
- 唯一版本: 22 个
- 分类数: 2 个
- 数据来源: CC Switch 代理日志

版本分布 (Top 5):
  2.1.81.df2: 123 次 (30%)
  2.1.84.f51: 111 次 (27%)
  2.1.81.b68: 84 次 (20%)
  2.1.84.7d1: 40 次 (10%)
  2.1.81.608: 27 次 (7%)
```

## What's Included

### Each Prompt File Contains:
1. **Metadata header** - Version, entrypoint, timestamp, model
2. **Complete prompt text** - Full system prompt
3. **All sections** - System, Doing tasks, Tools, etc.
4. **Version-specific details** - Any unique features

### Index Files Provide:
1. **Navigation** - Easy browsing of all prompts
2. **Statistics** - Usage frequency, version distribution
3. **Descriptions** - What each category means
4. **File structure** - Overview of organization