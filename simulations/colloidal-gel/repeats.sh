#!/bin/bash
set -e
for seed in 43 44; do
 ./gel 0.059 7 $seed 48000 400 keep &
done
wait
