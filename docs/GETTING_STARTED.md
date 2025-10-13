# Getting Started with SwarmAI Ecosystem

## Quick Start (5 Minutes)

### 1. Setup
```bash
cd swarm-ai-ecosystem
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure
```bash
cp .env.template .env
# Edit .env and set LUMEN_CONSENT=true
```

### 3. Test
```bash
python -m core.swarm_director --consent --mode dryrun
```

### 4. Run Examples
```bash
python examples/quickstart/hello_swarm.py
python projects/safety_security/guardianless_guardian/main.py --consent
```

## Next Steps

1. ✅ Explore projects in `projects/`
2. ✅ Train models with `training/scripts/`
3. ✅ Start API with `python api/main.py`
4. ✅ Read full docs in `docs/`
