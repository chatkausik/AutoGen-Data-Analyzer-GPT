# AutoGen Data Analyzer GPT

AutoGen Data Analyzer GPT is a small experimental project that uses LLMs to analyze datasets and generate insights, summaries, and simple visualizations with minimal user input.

> Note: This README is a template based on the project layout and typical AutoGen usage patterns. Adjust names, paths, and examples to match your actual code.

## Features

- Load tabular data (e.g., CSV/JSON files) for analysis.
- Use an LLM “analyst” agent (via AutoGen / OpenAI API) to:
  - Explore columns, basic statistics, and correlations.
  - Answer natural-language questions about the data.
  - Propose simple charts or transformations.
- Configurable model, temperature, and system prompts.
- Simple CLI / script entry point for running analyses.

## Project Structure

// ...update this section to match your actual tree (example below)...
```text
AutoGen Data Analyzer GPT/
├─ README.md
├─ requirements.txt
├─ .env.example
├─ data/
│  └─ sample.csv
└─ src/
   ├─ main.py
   ├─ config.py
   ├─ agents.py
   ├─ analyzers/
   │  └─ tabular_analyzer.py
   └─ utils/
      └─ io_utils.py
```

- `src/main.py` – main entry point; parses CLI args and runs the analysis workflow.
- `src/config.py` – configuration (model name, API keys, paths, default prompts).
- `src/agents.py` – LLM/AutoGen agent definitions and orchestration logic.
- `src/analyzers/` – concrete data analyzers (e.g., for tabular data).
- `src/utils/` – helper utilities (I/O, logging, formatting, etc.).
- `data/` – sample or user-provided datasets.

## Prerequisites

- Python 3.9+ (or your project’s minimum version)
- An OpenAI-compatible API key (or provider you use in code)
- `pip` or `uv`/`poetry` for dependency management

## Installation

From the project root:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

If you use Poetry or another tool, replace the above with the corresponding install command.

## Configuration

1. Copy the example environment file (if present):

   ```bash
   cp .env.example .env
   ```

2. Edit `.env` to set your API key and other settings, for example:

   ```env
   OPENAI_API_KEY=your-key-here
   MODEL_NAME=gpt-4o-mini
   ```

3. Check `src/config.py` (or equivalent) to adjust:
   - default model name
   - temperature / max tokens
   - default dataset path
   - system / user prompt templates

## Usage

Assuming the main entrypoint is `src/main.py`:

```bash
python -m src.main --data data/sample.csv --question "What are the main patterns in this dataset?"
```

Typical CLI arguments you might have (adapt as needed to your real parser):

- `--data PATH` – path to CSV/JSON file.
- `--question TEXT` – natural-language question for the LLM about the data.
- `--config PATH` – optional config file.
- `--model NAME` – override default model.

Example:

```bash
python -m src.main \
  --data data/sample.csv \
  --question "Give me a short summary of key statistics per column."
```

## How It Works (High Level)

1. **Load data**  
   The main script reads the input dataset (e.g., via `pandas` in `tabular_analyzer.py`).

2. **Prepare context**  
   The analyzer computes basic stats (head, schema, summary stats) and creates a compact textual representation.

3. **Run LLM agent**  
   An AutoGen-style agent (defined in `agents.py`) is given:
   - the prepared data context
   - the user’s question
   - system instructions (e.g., “You are a data analyst…”)

4. **Return results**  
   The agent outputs:
   - a natural-language explanation
   - optionally, code snippets (e.g., Python/pandas) or chart suggestions.

Adjust these steps to reflect the actual modules and function names in your code.

## Development

Run tests (update to match your actual setup):

```bash
pytest
```

Run linters/formatters (if configured):

```bash
ruff check .
black .
```

## Extending

- Add new analyzers in `src/analyzers/` for different data types (time series, text logs, etc.).
- Add new agents in `src/agents.py` for:
  - generating visualizations
  - writing reports
  - cleaning data

## Notes

- Keep datasets small or pre-aggregated; sending entire large tables to an LLM can be costly.
- Inspect prompts and intermediate representations if you see unexpected answers.
