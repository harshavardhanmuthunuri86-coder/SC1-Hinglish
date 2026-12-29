#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
exec .gpu/bin/vllm serve Qwen/Qwen2.5-7B-Instruct-AWQ --host 127.0.0.1 --port 8000 --dtype half --max-model-len "${CONTEXT:-1024}" --max-num-seqs 1 --enforce-eager --gpu-memory-utilization "${VRAM:-0.85}"
