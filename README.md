# Market Basket Analysis

A Python project to perform Market Basket Analysis using Apriori and FP Growth algorithms.

## Features
- Synthetic data generation with injectable patterns.
- Implementation of Apriori and FP Growth algorithms using `mlxtend`.
- Comparison of execution time.
- Extraction of association rules (Lift, Confidence, Support).

## Setup

1. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   ```
2. **Activate Virtual Environment**:
   - Windows: `.\venv\Scripts\Activate.ps1`
   - Linux/Mac: `source venv/bin/activate`
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main script:
```bash
python main.py
```

This will:
1. Generate `data/transactions.csv` (if missing).
2. Run the analysis.
3. Save rules to `data/rules.csv`.

## Structure
- `data/`: Data files and generator.
- `src/`: Analysis logic.
- `main.py`: Entry point.
