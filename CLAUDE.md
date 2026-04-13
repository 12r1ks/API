# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

Uses [uv](https://docs.astral.sh/uv/) for dependency and venv management.

```bash
uv sync        # installs dependencies and creates .venv
```

The `ANTHROPIC_API_KEY` must be set — either in a `.env` file (loaded via `load_dotenv()`) or as an environment variable.

## Running

```bash
uv run main.py
```

## Project Overview

This is an early-stage Python script (`main.py`) for experimenting with the Anthropic API using the `anthropic` SDK. The current model target is `claude-sonnet-4`.
