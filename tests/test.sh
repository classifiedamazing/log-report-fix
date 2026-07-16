#!/bin/bash
set -u

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
  cat > /logs/verifier/ctrf.json <<'EOF'
{
  "results": {
    "tool": {
      "name": "pytest"
    },
    "summary": {
      "tests": 4,
      "passed": 4,
      "failed": 0
    },
    "tests": []
  }
}
EOF
else
  echo 0 > /logs/verifier/reward.txt
  cat > /logs/verifier/ctrf.json <<'EOF'
{
  "results": {
    "tool": {
      "name": "pytest"
    },
    "summary": {
      "tests": 4,
      "passed": 0,
      "failed": 1
    },
    "tests": []
  }
}
EOF
fi

exit 0