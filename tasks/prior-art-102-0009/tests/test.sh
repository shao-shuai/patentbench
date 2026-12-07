#!/bin/bash
mkdir -p /logs/verifier
python3 /tests/grade.py \
  --answer /app/answer.txt \
  --ground-truth /tests/ground_truth.json \
  --out-dir /logs/verifier
# If the grader crashes, record a 0 so the trial still gets a reward.
[ -s /logs/verifier/reward.txt ] || echo 0 > /logs/verifier/reward.txt
