import json, os, subprocess, sys
import pytest


SHIPPED_RULES = os.path.join(os.path.dirname(__file__), '../../../hooks/rules.toml')

@pytest.fixture
def env(tmp_path):
    "Process environment with private state and config directories"
    return {**os.environ, 'XDG_STATE_HOME': str(tmp_path/'state'), 'XDG_CONFIG_HOME': str(tmp_path/'config'), 'AYVBRG_DEDUPE_SECONDS': '0'}


@pytest.fixture
def shipped(env, tmp_path):
    "Install the shipped hooks/rules.toml as the user rules file"
    (tmp_path/'config/agents').mkdir(parents=True, exist_ok=True)
    (tmp_path/'config/agents/rules.toml').write_text(open(SHIPPED_RULES).read())
    return env


@pytest.fixture
def hook(env):
    "Run `ayvbrg-hook EVENT --harness H` on a payload; returns (exit code, parsed stdout or None, stderr)"
    def call(event, harness, payload, raw=None):
        r = subprocess.run([sys.executable, '-c', 'import sys; from ayvbrg_hooks.hook import main; sys.exit(main())', event, '--harness', harness],
                           input=raw if raw is not None else json.dumps(payload), capture_output=True, text=True, env=env)
        return r.returncode, json.loads(r.stdout) if r.stdout.strip() else None, r.stderr
    return call

