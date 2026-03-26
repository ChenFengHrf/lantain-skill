# Extract Claude Code Prompts - Skill Package

This skill extracts the complete Claude Code prompt system via proxy log analysis, organized into meaningful categories with navigable index files.

## ✨ New Features

### 📂 Organized Structure
- **Categorized prompts** - Not just numbered lists
- **Version-based naming** - `2_1_84_f51.md` instead of "System Prompt 1"
- **Index files** - Easy navigation in each directory
- **Statistics** - Version distribution and usage frequency

### 🏷️ Meaningful Names
Instead of "系统提示 1", prompts are now named:
- **Interactive Agent CLI (2.1.84.f51)** - Primary CLI mode
- **Code Generation (2.1.81.100)** - Fast generation mode
- **TDD Workflow (2.1.82.x)** - Test-driven development

### 📊 Built-in Statistics
- Version distribution charts
- Category breakdowns
- File size statistics
- Usage frequency analysis

## Installation

This skill is installed at: `~/.claude/skills/extract-claude-code-prompts/`

## Usage

**Quick extraction**:
```bash
cd /path/to/claude-code-proxy/front
python3 extract_from_ccswitch_log.py
python3 extract_tools.py
python3 organize_prompts.py  # NEW: Organize into categories
```

**Result**:
```
claude-code-prompts/
├── INDEX.md                    # Start here
├── interactive-agent/
│   ├── INDEX.md
│   └── 2_1_84_f51.md          # Most common version
└── general/
    ├── INDEX.md
    └── 2_1_81_100.md
```

## Package Structure

```
extract-claude-code-prompts/
├── SKILL.md (67 lines) - Main instructions
└── references/
    ├── implementation-details.md - Technical guide
    ├── examples.md - Output examples & structure
    └── scripts/
        ├── extract_from_ccswitch_log.py
        ├── extract_tools.py
        ├── organize_prompts.py          # NEW: Organization script
        ├── analyze_and_format_prompts.py
        ├── format_tools_markdown.py
        └── create_complete_document.py
```

## Categories

### interactive-agent/
**Primary CLI mode** - Most common (354 prompts)
- Software engineering tasks
- Code editing and refactoring
- Tool orchestration
- Debugging assistance

**Key indicator**: "You are an interactive agent" + "software engineering tasks"

### general/
**Specialized modes** - Variants (57 prompts)
- Code generation
- TDD workflows
- Debugging assistants
- Experimental features

**Key indicator**: "Generate code and I will" or other special purposes

## What It Extracts

1. **System Prompts** - Organized by category and version
2. **Tool Definitions** - Complete schemas with parameters
3. **Agent Configurations** - Specialized agent types
4. **Version Information** - Track changes across releases

## Output Files

### Main Files
- `claude-code-prompts/INDEX.md` - Master index with statistics
- `claude-code-prompts/*/INDEX.md` - Category indexes
- `CLAUDE_CODE_TOOLS.md` - Tool definitions (~550 KB)

### Raw Data
- `extracted_system_prompts.jsonl` - Raw system prompts (9.5 MB)
- `extracted_tools.jsonl` - Raw tool definitions (29 MB)

## Version Coverage

Extracted versions (22 unique):
- v2.1.78.x (1 version)
- v2.1.81.x (13 versions)
- v2.1.84.x (5 versions)

Most common versions:
1. **2.1.81.df2** - 123 occurrences (30%)
2. **2.1.84.f51** - 111 occurrences (27%)
3. **2.1.81.b68** - 84 occurrences (20%)

## Requirements

- CC Switch application (or similar proxy)
- Python 3.x
- Access to proxy log file at `~/.cc-switch/logs/cc-switch.log`

## Improvements Over Previous Version

| Feature | Old | New |
|---------|-----|-----|
| Naming | "系统提示 1" | "Interactive Agent CLI (2.1.84.f51)" |
| Organization | Flat list | Categorized directories |
| Navigation | Single file | Index files per category |
| Statistics | Basic | Version distribution + frequency |
| Usability | Hard to find specific version | Easy navigation by category |

## Version

Created: 2026-03-26
Last Updated: 2026-03-26 23:45
Based on: Claude Code v2.1.78-2.1.84

## Credits

Extraction method: Proxy log analysis via CC Switch
Data source: Real API requests (411 prompts, 22 unique versions)
Organization: Categorized by functionality with version-based naming