#!/bin/bash
# Athena Auto-Boot Script
# Runs automatically when Claude Code session starts

# Set working directory
cd "$(dirname "$0")/../.." || exit 1

# Check if this is an Athena workspace
if [ ! -f ".athena_root" ]; then
    echo "⚠️  Not an Athena workspace, skipping auto-boot"
    exit 0
fi

# Source environment variables
if [ -f ".env" ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Run Athena boot
echo "🏛️ Auto-booting Athena..."
athena --boot 2>&1

exit 0
