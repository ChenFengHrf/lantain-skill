---
name: extract-claude-code-prompts
description: Extract complete system prompts, tool definitions, and agent configurations from Claude Code via proxy interception. Creates organized, categorized Markdown documentation with index files.
---

# Extract Claude Code Prompts

Extract complete Claude Code prompt system via proxy log analysis. Organizes prompts into meaningful categories with version-based naming.

## When to Use

- User wants to understand Claude Code's internal prompts
- Need to document or analyze Claude Code behavior
- Learning how Claude Code works internally
- Comparing different Claude Code versions

## Requirements

**Must have**:
- CC Switch application running (or similar proxy with logging)
- Proxy log file at `~/.cc-switch/logs/cc-switch.log`
- Python 3.x installed

## Quick Start

### Step 1: Verify Proxy Running

```bash
ps aux | grep cc-switch
lsof -i :15721  # CC Switch default port
```

### Step 2: Run Extraction

```bash
cd /path/to/claude-code-proxy/front
python3 extract_from_ccswitch_log.py
python3 extract_tools.py
python3 organize_prompts.py  # New: organize into categories
```

### Step 3: View Organized Results

Generated structure:
```
claude-code-prompts/
├── INDEX.md                    # Main index
├── interactive-agent/          # CLI mode prompts
│   ├── INDEX.md
│   └── 2_1_84_f51.md          # Version-based naming
├── general/                    # Other modes
│   ├── INDEX.md
│   └── 2_1_81_100.md
└── tools/                      # Tool definitions
    └── CLAUDE_CODE_TOOLS.md
```

## Output Categories

**interactive-agent/** - Primary CLI mode
- Software engineering tasks
- Tool orchestration
- Code editing and debugging

**general/** - Specialized modes
- Code generation
- TDD workflows
- Debugging assistance

**tools/** - Tool definitions
- Complete parameter schemas
- Usage examples
- Agent permissions

## How It Works

1. **Proxy Interception**: CC Switch logs all API requests
2. **Log Parsing**: Extract JSON from log lines
3. **Categorization**: Classify prompts by functionality
4. **Organization**: Create categorized directory structure
5. **Indexing**: Generate navigable index files

## File Naming Convention

- **Categories**: Lowercase with hyphens (interactive-agent)
- **Versions**: Underscores replace dots (2_1_84_f51.md)
- **Indexes**: INDEX.md in each directory

## Output Contents

**Each prompt file includes**:
- Version number
- Entrypoint type
- Timestamp
- Model information
- Complete prompt content

**Index files provide**:
- Category descriptions
- Version listings
- Usage statistics
- File structure overview

## Advanced Usage

See `references/implementation-details.md` for:
- Custom categorization rules
- Adding new categories
- Modifying naming conventions
- Troubleshooting guide

## Notes

- Data is real (from actual API requests)
- No forgery - authentic Claude Code prompts
- Complete coverage (all versions)
- Organized for easy navigation