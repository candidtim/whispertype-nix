#!/bin/bash

set -e

uv run pytest
uv run ruff format --check
uv run ruff check --extend-select=I
uv run ty check
