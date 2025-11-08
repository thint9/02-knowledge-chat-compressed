#!/bin/bash
# Development mode with auto-reload

echo "🚀 Starting Knowledge Chat in development mode with auto-reload..."
echo "📝 Code changes will be automatically reloaded"
echo "💡 Press Ctrl+C to stop"
echo ""

# Install watchdog if not already installed
uv pip install watchdog

# Run with auto-reload using watchdog
uv run python dev_server.py

