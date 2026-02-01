#!/bin/bash
# Build script for Render deployment

set -e  # Exit on error

echo "🔧 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "📥 Downloading Spacy language model..."
python -m spacy download en_core_web_sm

echo "✅ Build completed successfully!"
