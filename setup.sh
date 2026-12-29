#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
nvidia-smi
df -h .
if ! command -v uv >/dev/null; then
  python3 -m venv .bootstrap
  .bootstrap/bin/python -m pip install uv
  export PATH="$PWD/.bootstrap/bin:$PATH"
fi
if [ ! -x .gpu/bin/python ]; then
  uv venv .gpu --python 3.12 --seed --managed-python
fi
uv pip install --python .gpu/bin/python vllm --torch-backend=auto
.gpu/bin/python -c 'import torch,vllm; print("vLLM",vllm.__version__,"torch",torch.__version__,"CUDA",torch.version.cuda);print(torch.cuda.get_device_name(0));print(torch.ones(1,device="cuda"))'
uv pip freeze --python .gpu/bin/python > gpu-versions.txt
