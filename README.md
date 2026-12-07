# Lab #2: Verified coding-agent lab


![Описание картинки](./graph.svg)

## Setup
To initialize the app run these commands in `/code` directory:

```bash
# Activate the virtual env
python3 -m venv .venv
source .venv/bin/activate

# Installing deps
python -m pip install -r requirements-lock.txt
python -m pip check
```

## Run
2. To run the agent run this command in `/code` directory:

```bash
python starter/agent.py \
  --root target-service \
  --model qwen3.8:27b \
  --task "$(cat task.txt)"
```
