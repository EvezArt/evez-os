# EVEZ INCARNATION v1
A bounded, dependency-free experimental core for representational collision forensics.
Run `python reactor.py --seed 42 --n 8000`; test with `python -m unittest -v`.
Four representations are compared on independently sampled training and test sets. Majority-vote lookup is trained only on training data. The empirical ceiling is descriptive, not a population guarantee. Sum solves XOR without preserving every input distinction; this is task-specific representational repair, not universal intelligence.
SQLite records unique results with deterministic SHA-256 identifiers and UTC timestamps. No network access, credentials, purchases, or autonomous external actions. 
## Integration plan
Use a separately authenticated service adapter for each provider. Keep secrets outside version control; require scoped credentials, cost caps and explicit approvals for public posting and irreversible actions. Provider bridges, avatar streaming and GPU acceleration are not implemented by this core.
