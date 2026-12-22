[Português](README.md)

# New defaults or old ones? Brazil's rising credit delinquency

Credit delinquency in Brazil went from 3.1% to 5.1% in two years. Part of it is
borrowers who stopped paying. Part is old debt that now stays longer on the
books, after an accounting rule changed in January 2025. This project uses
Central Bank data (14.3 million rows, January 2023 to October 2026) to split the
two and answer **where a bank should tighten credit, and which signal it should
watch**.

## Findings

- **The cause switched.** From October 2024 to October 2025, old defaults that
  stayed on the books added R$ 44 billion, and new ones R$ 26 billion. The year
  after it was the other way round: R$ 24 billion and R$ 47 billion. The second year
  holds under four different look-back windows (new defaults of R$ 47 to 59 billion).
  The first is less certain: new defaults range from zero to R$ 34 billion.
- **Farm loans to individuals got worse the most**, from 2.0% to 8.7%. They are 9% of the
  portfolio and 24% of the increase.
- **High income got worse too, and that is where the money is.** Above 20 minimum
  wages the rate tripled, from 2.0% to 6.2%, adding R$ 46 billion. Two thirds of it
  came from farm loans.
- **In credit cards the problem is stock.** Of the R$ 40 billion increase,
  R$ 24 billion is debt that takes longer to be written off.
- **The usual signal weakened.** Reviewing 10% of the performing portfolio, a list
  ranked by delinquency found 23.4% of the next 12 months' increase in 2024 and
  17.8% in 2025. A list ranked by 15 to 90 day arrears found 23.6% and 22.8%.
  Resampling states, its 2025 lead is 5.0 points (95% interval: 2.8 to 7.9).
  Picking at random would find about 10%.
- **What it is worth.** Per R$ 100 billion of performing loans, the arrears list holds
  R$ 144 million of expected loss, assuming 40% is never recovered. That is 1.4% of the
  amount reviewed, so it is a list to review, not to cut across the board.

## How it works

DuckDB reads 46 monthly files. Six checks stop the load if the data is wrong. Eleven
SQL queries, an LMDI decomposition with no residual and an alert rule tested only
on past data write [RESPOSTAS.md](RESPOSTAS.md). There are 57 tests, including
hand-written files, planted errors and queries recomputed in pandas. The October
2026 rate, 5.10%, equals the official series (SGS 21082), which comes from a
separate data collection.

```bash
pip install -r requirements.txt
python extrair/scr.py     # downloads 680 MB
python responder.py
pytest -q
```

Without downloading anything, `python responder.py --amostra` runs on the
sample in the repository, which is what CI does.

Design decisions, conclusions and interview questions are in [docs/](docs)
(in Portuguese).
