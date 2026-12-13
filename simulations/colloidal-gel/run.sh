#!/bin/bash
set -e
mkdir -p runs
g++ -std=c++17 -Ofast -march=native gel.cpp -o gel
for row in '0.059 2.650627' '0.059 5' '0.059 8' '0.059 12' '0.018 3.827058' '0.018 8' '0.018 12' '0.059 0'; do
 ./gel $row 41 12000 100 keep &
done
wait
