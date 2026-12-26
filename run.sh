#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
for f in verify algebra direct controls;do python3 -B "$f.py";done
