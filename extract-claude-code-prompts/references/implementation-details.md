# Implementation Details

## Prerequisites

### Option 1: Using CC Switch (Recommended)

CC Switch is a Tauri-based proxy application that routes Claude Code API requests through multiple providers.

**Installation**:
- Download from: https://github.com/farion1231/cc-switch
- Install via Homebrew: `brew install --cask cc-switch`

**Configuration**:
- Default log location: `~/.cc-switch/logs/cc-switch.log`
- Default proxy port: `15721`
- Logs all requests at DEBUG level

### Option 2: Custom Proxy

You can use any HTTP proxy that logs request bodies. Requirements:
- Must intercept POST requests to `/v1/messages`
- Must log complete JSON request body
- Must preserve `system` and `tools` fields

## Log Format

CC Switch logs in this format:

```
[2026-03-26][23:12:17][DEBUG][cc_switch_lib::proxy::forwarder]
[Claude] >>> 请求体内容 (183423字节):
{"system": [...], "tools": [...], ...}
```

## Extraction Algorithm

### Step 1: Parse Log Lines

```python
import json
import re

log_file = Path("~/.cc-switch/logs/cc-switch.log")
pattern = r'\[DEBUG\].*请求体内容 \((\d+)字节\): ({.*})'

with open(log_file, 'r') as f:
    for line in f:
        if '请求体内容' in line and '"system"' in line:
            match = re.search(pattern, line)
            if match:
                size = int(match.group(1))
                json_str = match.group(2)
                data = json.loads(json_str)
                # Extract data...
```

### Step 2: Extract System Prompts

System prompts can be in two formats:

**String format**:
```json
{
  "system": "You are Claude Code..."
}
```

**Array format**:
```json
{
  "system": [
    {"type": "text", "text": "x-anthropic-billing-header: ..."},
    {"type": "text", "text": "You are Claude Code..."},
    {"type": "text", "text": "# System ..."}
  ]
}
```

Extraction code:
```python
system = data.get('system', [])
if isinstance(system, str):
    content = system
elif isinstance(system, list):
    texts = []
    for block in system:
        if block.get('type') == 'text':
            texts.append(block.get('text', ''))
    content = '\n\n'.join(texts)
```

### Step 3: Extract Tool Definitions

```python
if 'tools' in data:
    tools = data['tools']  # Array of tool objects
    for tool in tools:
        name = tool.get('name')
        description = tool.get('description')
        schema = tool.get('input_schema')
```

### Step 4: Deduplication

Use hash-based deduplication to find unique prompts:

```python
import hashlib

content_hash = hashlib.md5(content.encode()).hexdigest()
if content_hash not in unique_prompts:
    unique_prompts[content_hash] = {
        'content': content,
        'count': 1,
        'first_seen': timestamp
    }
else:
    unique_prompts[content_hash]['count'] += 1
```

## Common Issues

### Issue 1: No Log File Found

**Cause**: CC Switch not running or logging disabled

**Solution**:
1. Start CC Switch application
2. Check CC Switch settings → Enable logging
3. Make at least one request to trigger log creation

### Issue 2: Empty Extraction Results

**Cause**: Log file doesn't contain API requests

**Solution**:
1. Verify Claude Code is using the proxy:
   ```bash
   echo $ANTHROPIC_BASE_URL
   # Should point to http://127.0.0.1:15721
   ```
2. Send a test message in Claude Code
3. Check log file size increases

### Issue 3: Incomplete Prompts

**Cause**: Log rotation or truncation

**Solution**:
1. Check log file size: `ls -lh ~/.cc-switch/logs/cc-switch.log`
2. If very large (>100MB), CC Switch may rotate logs
3. Extract from older logs if needed

### Issue 4: JSON Parsing Errors

**Cause**: Malformed JSON in logs

**Solution**:
1. The extraction script includes error handling
2. Check error messages for specific line numbers
3. Manually inspect problematic lines in log file

## Customization

### Custom Log Location

```python
log_file = Path("/custom/path/to/proxy.log")
```

### Custom Output Directory

```python
output_file = Path("/custom/output/prompts.jsonl")
```

### Different Output Formats

The extraction scripts output JSONL by default. You can convert to:

**JSON Array**:
```python
import json
with open('output.jsonl', 'r') as f:
    data = [json.loads(line) for line in f]
with open('output.json', 'w') as f:
    json.dump(data, f, indent=2)
```

**YAML**:
```python
import yaml
with open('output.jsonl', 'r') as f:
    data = [json.loads(line) for line in f]
with open('output.yaml', 'w') as f:
    yaml.dump(data, f)
```

## Performance

### Expected Sizes

- Log file: 50-100 MB (after ~400 requests)
- Extraction time: 30-60 seconds
- Output files: 7-8 MB (JSONL), 6-7 MB (Markdown)

### Memory Usage

The extraction scripts are memory-efficient:
- Stream-based log reading
- Line-by-line processing
- No full file loading into memory

### Optimization Tips

1. **Extract incrementally**: Run extraction periodically to avoid large log files
2. **Archive old logs**: Move processed logs to archive directory
3. **Parallel processing**: For very large logs, split into chunks and process in parallel