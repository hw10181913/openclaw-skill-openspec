#!/usr/bin/env python3
"""
OpenSpec Integration for OpenClaw

This script provides:
1. OpenSpec documentation queries
2. Workflow guidance
3. Installation and usage help
"""

import sys
import argparse
from pathlib import Path

# OpenSpec documentation cache
DOCUMENTATION = {
    "quickstart": {
        "title": "OpenSpec Quick Start",
        "content": """
# OpenSpec Quick Start Guide

## Installation

### Requirements
- Node.js 20.19.0 or higher

### Install OpenSpec
```bash
npm install -g @fission-ai/openspec@latest
```

### Verify Installation
```bash
openspec --version
```

## Initialize in Project

```bash
cd your-project
openspec init
```

## First Feature

```bash
# In Claude Code
/opsx:new add-dark-mode

# Fast-forward to create all docs
/opsx:ff

# Apply implementation
/opsx:apply

# Archive
/opsx:archive
```

## Resources
- GitHub: https://github.com/Fission-AI/OpenSpec
- Docs: https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md
"""
    },
    
    "commands": {
        "title": "OpenSpec Slash Commands",
        "content": """
# OpenSpec Slash Commands

## Core Commands

### /opsx:new <feature>
Create a new feature proposal.
```
You: /opsx:new user-authentication
AI: Created openspec/changes/user-authentication/
     Ready to create: proposal
```

### /opsx:ff
Fast-forward - generate all planning documents.
```
You: /opsx:ff
AI: ✓ proposal.md — why we're doing this
     ✓ specs/ — requirements and scenarios
     ✓ design.md — technical approach
     ✓ tasks.md — implementation checklist
     Ready for implementation!
```

### /opsx:apply
Apply implementation.
```
You: /opsx:apply
AI: Implementing tasks...
     ✓ 1.1 Set up authentication module
     ✓ 2.1 Create login API
     All tasks complete!
```

### /opsx:archive
Archive completed change.
```
You: /opsx:archive
AI: Archived to openspec/changes/archive/2025-01-23-user-authentication/
     Specs updated. Ready for the next feature!
```

## Optional Commands

### /opsx:update
Update OpenSpec and regenerate agent instructions.

### /opsx:status
Check current OpenSpec status.

### /opsx:help
Get help with OpenSpec commands.

## Resources
- Commands Docs: https://github.com/Fission-AI/OpenSpec/blob/main/docs/commands.md
"""
    },
    
    "workflows": {
        "title": "OpenSpec Workflows",
        "content": """
# OpenSpec Workflows

## Standard Workflow

1. **Create Feature**
   ```bash
   /opsx:new <feature-name>
   ```

2. **Generate Documents**
   ```bash
   /opsx:ff
   ```

3. **Implement**
   ```bash
   /opsx:apply
   ```

4. **Archive**
   ```bash
   /opsx:archive
   ```

## Best Practices

- **Context Hygiene**: Clear context before starting
- **Model Selection**: Use Opus 4.5 or GPT 5.2
- **Iterate**: Don't over-spec, improve as needed
- **Archive**: Keep changes organized

## Workflow Diagram

```
new → proposal → ff → specs+design+tasks → apply → archive
```

## Resources
- Workflows: https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md
"""
    },
    
    "vs-spec-kit": {
        "title": "OpenSpec vs Spec-Kit Comparison",
        "content": """
# OpenSpec vs Spec-Kit

## Quick Comparison

| Feature | OpenSpec | Spec-Kit |
|---------|----------|-----------|
| **Weight** | Lightweight | Heavyweight |
| **Flexibility** | Fluid, iterative | Rigid phase gates |
| **Setup** | npm install | uv tool install |
| **Brownfield** | First-class support | Limited |
| **Languages** | Multi-language | Python-focused |
| **Speed** | Fast-forward mode | Sequential |

## When to Use OpenSpec

✅ Quick iterations
✅ Brownfield projects
✅ Simple setup
✅ Multi-language projects
✅ Fluid workflow

## When to Use Spec-Kit

✅ Python projects
✅ Heavy documentation
✅ Strict phase gates
✅ Enterprise requirements
✅ Detailed specifications

## Combined Usage

Both can be used together:
- OpenSpec for quick iterations
- Spec-Kit for detailed specs

## Resources
- OpenSpec: https://github.com/Fission-AI/OpenSpec
- Spec-Kit: https://github.com/github/spec-kit
"""
    },
    
    "installation": {
        "title": "OpenSpec Installation Guide",
        "content": """
# OpenSpec Installation

## Requirements

- Node.js 20.19.0 or higher
- npm or pnpm

## Installation Steps

### 1. Check Node.js Version
```bash
node --version
# Must be 20.19.0 or higher
```

### 2. Install OpenSpec
```bash
npm install -g @fission-ai/openspec@latest
```

### 3. Verify Installation
```bash
openspec --version
```

### 4. Initialize in Project
```bash
cd your-project
openspec init
```

## Troubleshooting

### Node.js Version Too Old
Update Node.js via nvm or direct download.

### Permission Errors
```bash
sudo npm install -g @fission-ai/openspec@latest
```

### Command Not Found
```bash
# Check npm global bin path
npm config get prefix
# Add to PATH if needed
```

## Resources
- Install Docs: https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md
- NPM Package: https://www.npmjs.com/package/@fission-ai/openspec
"""
    }
}

def query_docs(topic: str) -> str:
    """Query OpenSpec documentation"""
    topic_lower = topic.lower().replace(" ", "-")
    
    # Direct match
    if topic_lower in DOCUMENTATION:
        return format_doc(DOCUMENTATION[topic_lower])
    
    # Fuzzy match
    matches = []
    for key, doc in DOCUMENTATION.items():
        if topic_lower in key or topic_lower in doc["title"].lower():
            matches.append((key, doc["title"]))
    
    if matches:
        result = f"Found {len(matches)} matching sections:\n\n"
        for key, title in matches:
            result += f"- {title} (openspec query {key})\n"
        return result
    
    # List all topics
    all_topics = list(DOCUMENTATION.keys())
    return f"""No direct match for "{topic}".

Available topics:
{'-' * 40}
"""
    for key, doc in DOCUMENTATION.items():
        result += f"- {doc['title']}: openspec query {key}\n"

def format_doc(doc: dict) -> str:
    """Format documentation for display"""
    return f"""
{'='*60}
{doc['title']}
{'='*60}

{doc['content']}
"""

def show_docs_overview() -> str:
    """Show overview of all documentation"""
    result = """
OpenSpec Documentation Overview
================================

📚 Core Topics:

1. quickstart - Getting Started Guide
   Install, configure, and start using OpenSpec

2. commands - Slash Commands Reference
   Complete guide to /opsx:* commands

3. workflows - Workflow Patterns
   Standard and advanced workflows

4. vs-spec-kit - Comparison with Spec-Kit
   When to use OpenSpec vs Spec-Kit

5. installation - Installation Guide
   Step-by-step setup instructions

🔧 Usage Examples:

   openspec docs                    # Show this overview
   openspec query quickstart       # Get started guide
   openspec query commands         # Command reference
   openspec query workflows       # Workflow patterns
   openspec query installation    # Installation help

🤖 Claude Code Integration:

   /opsx:new <feature>            # Create new feature
   /opsx:ff                        # Fast-forward planning
   /opsx:apply                     # Apply implementation
   /opsx:archive                   # Archive change

For more information, visit: https://github.com/Fission-AI/OpenSpec
"""
    return result

def main():
    parser = argparse.ArgumentParser(
        description="OpenSpec Integration for OpenClaw",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  openspec docs                      # Show documentation overview
  openspec query quickstart        # Get quickstart guide
  openspec query commands          # Command reference
  openspec query workflows         # Workflow patterns
  openspec query vs-spec-kit      # Compare with Spec-Kit
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    docs_parser = subparsers.add_parser("docs", help="Show documentation overview")
    
    query_parser = subparsers.add_parser("query", help="Query specific documentation topic")
    query_parser.add_argument("topic", help="Topic to query")
    
    install_parser = subparsers.add_parser("install", help="Installation help")
    
    args = parser.parse_args()
    
    if args.command == "docs":
        print(show_docs_overview())
    
    elif args.command == "query":
        print(query_docs(args.topic))
    
    elif args.command == "install":
        print(format_doc(DOCUMENTATION["installation"]))
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
