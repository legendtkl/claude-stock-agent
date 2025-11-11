#!/bin/bash

# Claude Stock Agent Installation Script
# This script installs the US Stock Analysis subagent for Claude Code

set -e

echo "🚀 Installing Claude Stock Agent..."
echo ""

# Check if Claude Code agents directory exists
CLAUDE_AGENTS_DIR="$HOME/.claude/agents"

if [ ! -d "$CLAUDE_AGENTS_DIR" ]; then
    echo "📁 Creating Claude Code agents directory..."
    mkdir -p "$CLAUDE_AGENTS_DIR"
fi

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Copy the Python analyzer script
echo "📦 Installing stock_analyzer.py..."
cp "$SCRIPT_DIR/stock_analyzer.py" "$CLAUDE_AGENTS_DIR/stock_analyzer.py"
chmod +x "$CLAUDE_AGENTS_DIR/stock_analyzer.py"

# Copy the agent definition
echo "📝 Installing agent definition..."
cp "$SCRIPT_DIR/us-stock-realtime.md" "$CLAUDE_AGENTS_DIR/us-stock-realtime.md"

# Install Python dependencies using uv
echo ""
echo "📚 Installing Python dependencies..."
if command -v uv &> /dev/null; then
    echo "   Using uv package manager..."
    uv pip install yfinance pandas numpy --quiet
    echo "   ✅ Dependencies installed successfully"
else
    echo "   ⚠️  Warning: 'uv' command not found"
    echo "   Please install uv first: https://github.com/astral-sh/uv"
    echo ""
    echo "   Or install dependencies manually with:"
    echo "   pip install yfinance pandas numpy"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "📍 Files installed to:"
echo "   - $CLAUDE_AGENTS_DIR/stock_analyzer.py"
echo "   - $CLAUDE_AGENTS_DIR/us-stock-realtime.md"
echo ""
echo "🎯 Usage in Claude Code:"
echo "   Just ask Claude about stock analysis, e.g.:"
echo "   - 'Analyze AAPL stock'"
echo "   - 'Compare NVDA with its competitors'"
echo "   - 'What's the current price of TSLA?'"
echo ""
echo "📊 The agent will automatically:"
echo "   1. Fetch real-time market data"
echo "   2. Calculate technical indicators"
echo "   3. Analyze fundamentals"
echo "   4. Compare with peer stocks"
echo "   5. Generate comprehensive markdown reports"
echo ""
echo "Happy investing! 📈"
