# Agent Builder

A skills-only ChatGPT/Codex plugin for building, repairing, and evolving agentic software and automations.

It does not ship an MCP server or require its own model API key. It uses capabilities the current host already provides and only introduces external infrastructure when the system being built actually needs it.

## Install

In Codex:

```sh
codex plugin marketplace add tdotlab/agent-builder
codex plugin add agent-builder@agent-builder
```

Later, `codex plugin marketplace upgrade agent-builder` fetches new versions.

## Skills

- **agent-builder** — greenfield agents, monitors, bots, autonomous/scheduled workflows.
- **agent-repair** — existing systems that are broken, incomplete, unreliable, or technically healthy but failing their real objective.
- **agent-evolve** — extensions, migrations, optimization, production hardening.
- **host-workspace-operator** — safe portable policy for repository/workspace operations.
- **sandbox-python-executor** — deterministic host-Python verification policy.

## Design stance

The default is not “use an agent framework.” The default is “use the smallest architecture that works.” Deterministic automation beats an LLM when rules suffice; one model call beats an agent loop when one judgment suffices; multi-agent systems have to earn their coordination cost.

## Check the package

```sh
python -m unittest discover -s tests
```

This checks that the manifests agree and that every skill and reference exists.

Version: 0.1.1
