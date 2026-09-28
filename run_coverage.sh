#!/bin/bash
set -e

echo "=== Running coverage analysis for wdatabricks ==="
PYTHONPATH=src pytest --cov=wdatabricks --cov-report=term-missing test/unit/test_forensic.py
