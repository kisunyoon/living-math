#!/bin/bash
set -e
for row in '0.059 6 42' '0.059 7 42' '0.059 8 42' '0.018 7 42'; do
 ./gel $row 48000 400 keep &
done
wait
