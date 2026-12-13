#!/bin/bash
set -e
# First-order sensitivity test assuming zero intercept and U proportional to cp.
./gel 0.020 3.722174 41 12000 100 keep &
./gel 0.020 3.850124 41 12000 100 keep &
./gel 0.059 2.741742 41 12000 100 keep &
wait
