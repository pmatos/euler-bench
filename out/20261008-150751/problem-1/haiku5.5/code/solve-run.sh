#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -O2 -o euler1 euler1.c
./euler1
