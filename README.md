# OpenSpec Skill for OpenClaw

A lightweight spec-driven development skill that integrates OpenSpec into OpenClaw.

## 📋 Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Usage](#usage)
- [Commands](#commands)
- [Examples](#examples)
- [Documentation](#documentation)
- [Resources](#resources)

## Overview

This skill provides OpenSpec integration for OpenClaw, enabling lightweight spec-driven development with Claude Code.

**OpenSpec** is a fluid, iterative spec framework that:
- Works with 20+ AI assistants
- Emphasizes brownfield projects
- Provides quick iteration cycles
- Uses slash commands (`/opsx:*`)

## Installation

### Quick Install

```bash
cd /Users/milier/.openclaw/workspace/skills/openspec
chmod +x install.sh
./install.sh
```

### Manual Install

```bash
# Install OpenSpec globally (requires Node.js 20+)
npm install -g @fission-ai/openspec@latest

# Copy skill files
cp openspec.py ~/.openclaw/skills/openspec/
cp README.md ~/.openclaw/skills/openspec/

# Make executable
chmod +x ~/.openclaw/skills/openspec/openspec.py
```

### OpenClaw Skill Registry (Future)

Once published to ClawHub:

```bash
clawhub install openspec
```

## Usage

### Basic Commands

```bash
# View documentation
openspec docs

# Query specific topic
openspec query quickstart
openspec query commands
openspec query workflows

# Get installation help
openspec install
```

### Integration with OpenClaw

```bash
# Use with OpenClaw's exec tool
openclaw exec --command "openspec query quickstart"

# Or call directly
openspec query "commands"
```

## Commands

### 📚 docs - Documentation Overview

Show overview of all available documentation.

```bash
openspec docs
```

### 🔍 query - Documentation Query

Query specific documentation topics.

```bash
# Query specific topics
openspec query quickstart
openspec query commands
openspec query workflows
openspec query vs-spec-kit
openspec query installation
```

### 🔧 install - Installation Help

Get installation guidance.

```bash
openspec install
```

## Examples

### Example 1: Getting Started

```bash
# Get started with OpenSpec
openspec query quickstart

# Learn about commands
openspec query commands
```

### Example 2: Workflow

```bash
# Understand workflows
openspec query workflows
```

### Example 3: Choose the Right Tool

```bash
# Compare with Spec-Kit
openspec query vs-spec-kit
```

### Example 4: Installation

```bash
# Get installation steps
openspec install
```

## Workflow with Claude Code

### Standard Workflow

1. **Initialize OpenSpec**
   ```bash
   cd your-project
   openspec init
   ```

2. **Create Feature (in Claude Code)**
   ```
   /opsx:new add-dark-mode
   ```

3. **Generate Documents**
   ```
   /opsx:ff
   ```

4. **Apply Implementation**
   ```
   /opsx:apply
   ```

5. **Archive**
   ```
   /opsx:archive
   ```

### Example: Adding Dark Mode

```bash
# Initialize
openspec init

# In Claude Code:
/opsx:new add-dark-mode

# Generate all planning docs
/opsx:ff

# Implement
/opsx:apply

# Archive
/opsx:archive
```

## Documentation Links

- **OpenSpec Docs**: https://github.com/Fission-AI/OpenSpec
- **Getting Started**: https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md
- **Commands**: https://github.com/Fission-AI/OpenSpec/blob/main/docs/commands.md
- **Workflows**: https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md
- **CLI Reference**: https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md
- **Supported Tools**: https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md

## OpenSpec vs Spec-Kit

| Feature | OpenSpec | Spec-Kit |
|---------|----------|-----------|
| **Weight** | Lightweight | Heavyweight |
| **Flexibility** | Fluid, iterative | Rigid phase gates |
| **Setup** | npm install | uv tool install |
| **Brownfield** | First-class support | Limited |
| **Languages** | Multi-language | Python-focused |

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

### How to Contribute

1. Fork this repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## Version

- **Current Version**: 1.0.0
- **Last Updated**: 2026-02-11
- **Compatibility**: OpenClaw 2026.2.9+

## Resources

- **GitHub**: https://github.com/Fission-AI/OpenSpec
- **NPM**: https://www.npmjs.com/package/@fission-ai/openspec
- **Discord**: https://discord.gg/YctCnvvshC
- **X (Twitter)**: @0xTab

## Acknowledgments

- **OpenSpec Team** for the amazing spec framework
- **Fission AI** for supporting open source
- **Contributors** for improving this skill

---

Made with ❤️ by the OpenClaw Community

**Start spec-driven development with OpenSpec!** 🚀
