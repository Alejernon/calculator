#!/bin/sh

set -eu

rm -f smokeStuff/smoke.actual.csv

docker run --rm -v "$PWD/smokeStuff:/output" calculator:ci python3 batch_runner.py /output/smoke.csv /output/smoke.actual.csv

diff --strip-trailing-cr smokeStuff/smoke.actual.csv smokeStuff/smoke.expected.csv
