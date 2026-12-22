# ML Dataset Analyzer Agent

An AI agent that checks whether a dataset is ready for machine learning. Send it CSV or JSON data and it reports missing values, duplicates, outliers and imbalance in sensitive columns, with a score from 0 to 100 and suggested fixes.

Built with Python, Pandas, the OpenAI API (GPT-4o tool calling) and the A2A (Agent2Agent) protocol.

## How it works

1. The A2A server receives a message containing a dataset.
2. GPT-4o calls the `analyze_dataset` tool.
3. Pandas computes the checks and the score.
4. The agent returns a written answer based on the result.

If the OpenAI call fails, a basic fallback analysis runs locally. It only covers `income` and `gender` fields in JSON input.

## Scoring

The score starts at 100. A dataset scoring 70 or more is marked ML-safe.

| Check | Condition | Penalty |
|---|---|---|
| Missing values | above 10% | -30 |
| Missing values | above 5%, up to 10% | -15 |
| Outliers (1.5 x IQR) | average above 10% across numeric columns | -25 |
| Imbalance | most common value over 3x the least common | -20 |
| Duplicate rows | above 5% | -15 |

The imbalance check looks at columns whose names contain `gender`, `sex`, `race` or `age`.

## Example

Input:

```csv
age,income,gender
22,25000,male
25,,male
31,42000,male
28,39000,male
28,39000,male
45,,female
```

Output of the analysis tool:

```json
{
  "is_ml_safe": false,
  "safety_score": 10.0,
  "summary": {
    "rows": 6,
    "cols": 3,
    "missing_pct": 11.1,
    "duplicates": 1,
    "memory_mb": 0.0
  },
  "issues": [
    "Missing data: 11.1%",
    "Outliers: ['age', 'income']",
    "Bias: ['gender: 5.0x imbalance']"
  ],
  "recommendations": [
    "✅ Impute or drop missing values",
    "✅ Clip/winsorize outliers",
    "✅ Balance sensitive attributes"
  ],
  "status": "success"
}
```

## Run it

Requires Python 3.10 or later and an OpenAI API key.

```bash
git clone https://github.com/grgansh/data-analyzer.git
cd data-analyzer
pip install -e .
```

Create a `.env` file:

```
OPENAI_API_KEY=your-key
```

Start the server:

```bash
python -m src --host localhost --port 5000
```

## Limitations

- CSV input is limited to the first 5,000 rows.
- Outliers are checked in the first 5 numeric columns only.
- The imbalance check on a numeric column such as `age` compares individual values, not age groups.
