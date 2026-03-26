# Lantain Skill Collection

> A collection of custom skills for Claude Code and other AI agents

This repository contains multiple skills that extend AI agent capabilities with specialized knowledge, workflows, and tools.

## Available Skills

### extract-claude-code-prompts

**Purpose**: Extract complete system prompts, tool definitions, and agent configurations from Claude Code via proxy interception.

**Features**:
- ✅ Organized by category (interactive-agent, general, etc.)
- ✅ Version-based naming (no more "System Prompt 1")
- ✅ Complete index files for easy navigation
- ✅ Statistics and version distribution
- ✅ Human-readable Markdown format

**Install**:
```bash
npx skills add ChenFengHrf/lantain-skill@extract-claude-code-prompts
```

**Documentation**: [extract-claude-code-prompts/README.md](extract-claude-code-prompts/README.md)

---

## How to Use Skills from This Repository

### Method 1: Install via Skills CLI

```bash
# Install a specific skill
npx skills add ChenFengHrf/lantain-skill@<skill-name>

# Example
npx skills add ChenFengHrf/lantain-skill@extract-claude-code-prompts
```

### Method 2: Manual Installation

```bash
# Clone the repository
git clone git@github.com:ChenFengHrf/lantain-skill.git

# Copy skill to your Claude Code skills directory
cp -r lantain-skill/<skill-name> ~/.claude/skills/
```

### Method 3: Use in Other Agents

Skills in this repository follow the standard skill format and can be used with:
- Claude Code
- Gemini CLI
- Codex
- OpenClaw
- Other compatible agents

## Skill Structure

Each skill follows the standard structure:

```
<skill-name>/
├── SKILL.md                    # Required: Main skill instructions (<200 lines)
├── README.md                   # Skill documentation
├── QUICKSTART.md              # Quick start guide (optional)
└── references/                 # Bundled resources
    ├── implementation-details.md
    ├── examples.md
    └── scripts/               # Executable scripts
```

## Contributing

To add a new skill to this collection:

1. Create a new directory with your skill name
2. Include required `SKILL.md` file (<200 lines)
3. Add `README.md` with documentation
4. Place additional resources in `references/`
5. Update this README with skill information
6. Submit a pull request

## Skill Best Practices

Skills in this repository follow these principles:

- **Progressive Disclosure**: SKILL.md < 200 lines, details in references/
- **Clear Naming**: Descriptive names that indicate purpose
- **Complete Documentation**: README + QUICKSTART + examples
- **Self-Contained**: All necessary scripts and resources included
- **Tested**: Verified to work with target agents

## Repository Structure

```
lantain-skill/
├── README.md (this file)
├── extract-claude-code-prompts/
│   ├── SKILL.md
│   ├── README.md
│   ├── QUICKSTART.md
│   └── references/
│       ├── implementation-details.md
│       ├── examples.md
│       └── scripts/
│           └── ... (6 Python scripts)
└── (future skills...)
```

## License

MIT License

## Authors

- Chen FengHrf (https://github.com/ChenFengHrf)

## Support

- **Issues**: https://github.com/ChenFengHrf/lantain-skill/issues
- **Discussions**: https://github.com/ChenFengHrf/lantain-skill/discussions

## Version History

- **v1.0.0** (2026-03-26) - Initial release with extract-claude-code-prompts skill
