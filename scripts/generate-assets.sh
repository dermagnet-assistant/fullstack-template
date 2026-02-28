#!/bin/bash
# Generate project UI assets using Nano Banana Pro (Gemini 3 Pro)
# Requires GEMINI_API_KEY environment variable

set -euo pipefail

SCRIPT="/home/ubuntu/.npm-global/lib/node_modules/openclaw/skills/nano-banana-pro/scripts/generate_image.py"
OUTPUT_DIR="frontend/public/assets"
mkdir -p "$OUTPUT_DIR"

echo "🎨 Generating project assets..."

uv run "$SCRIPT" \
  --prompt "Modern IoT dashboard favicon, minimal, blue gradient, 64x64" \
  --filename "$OUTPUT_DIR/favicon.png" \
  --resolution 1K

echo "✅ Assets generated in $OUTPUT_DIR"
