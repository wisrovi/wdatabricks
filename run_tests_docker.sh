#!/bin/bash
set -e

echo "=== Running unit tests for wdatabricks inside Docker ==="

docker run --rm \
  -v "$(pwd):/app" \
  -w /app \
  python:3.11-slim \
  bash -c "pip install --no-cache-dir . pytest pydantic databricks-sql-connector loguru && PYTHONPATH=src pytest test/unit/test_forensic.py"

echo "=== Docker tests completed successfully ==="
