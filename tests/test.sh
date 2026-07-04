#!/usr/bin/env bash

set +e

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -q -p no:cacheprovider --ctrf=/logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  printf '1' > /logs/verifier/reward.txt
else
  printf '0' > /logs/verifier/reward.txt
fi

if [ ! -s /logs/verifier/ctrf.json ]; then
  printf '{"results":{"tool":{"name":"pytest"},"summary":{"tests":0,"passed":0,"failed":1,"skipped":0,"pending":0,"other":0},"tests":[]}}\n' > /logs/verifier/ctrf.json
fi

exit 0
