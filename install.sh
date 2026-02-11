#!/bin/bash
# OpenSpec Skill Installation Script

echo "========================================"
echo "   OpenSpec Skill for OpenClaw"
echo "========================================"
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Node.js
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version 2>/dev/null)
    echo "✅ Node.js found: $NODE_VERSION"
else
    echo "❌ Node.js not found"
    echo "   Please install Node.js 20.19.0 or higher from https://nodejs.org/"
    exit 1
fi

# Check npm
if command -v npm &> /dev/null; then
    echo "✅ npm found"
else
    echo "❌ npm not found"
    exit 1
fi

echo ""
echo "📦 Installing OpenSpec..."

# Install OpenSpec globally
npm install -g @fission-ai/openspec@latest

if [ $? -eq 0 ]; then
    echo "✅ OpenSpec installed successfully"
else
    echo "❌ OpenSpec installation failed"
    exit 1
fi

echo ""
echo "📁 Creating skill directory..."

# Create skill directory
SKILL_DIR="$HOME/.openclaw/skills/openspec"
mkdir -p "$SKILL_DIR"
echo "✅ Created: $SKILL_DIR"

# Copy skill files
echo ""
echo "📄 Copying skill files..."
cp openspec.py "$SKILL_DIR/"
cp README.md "$SKILL_DIR/"

# Make executable
chmod +x "$SKILL_DIR/openspec.py"
echo "✅ Files copied and made executable"

echo ""
echo "========================================"
echo "   Installation Complete!"
echo "========================================"
echo ""
echo "🎯 Next Steps:"
echo ""
echo "1. Initialize in your project:"
echo "   cd your-project"
echo "   openspec init"
echo ""
echo "2. Use with Claude Code:"
echo "   /opsx:new <feature>"
echo "   /opsx:ff"
echo "   /opsx:apply"
echo "   /opsx:archive"
echo ""
echo "3. Query documentation:"
echo "   openspec docs"
echo "   openspec query quickstart"
echo ""
echo "========================================"
echo ""
echo "📚 Documentation: https://github.com/Fission-AI/OpenSpec"
echo "🌐 OpenClaw: https://openclaw.ai"
echo ""
