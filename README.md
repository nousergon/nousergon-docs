# Crucible and the Nous Ergon repositories

[![Part of Crucible](https://img.shields.io/badge/Part_of-Crucible-1a73e8?style=flat-square)](https://nousergon.ai)
[![Changelog](https://img.shields.io/github/actions/workflow/status/nousergon/nousergon-docs/aggregate-changelog-weekly.yml?branch=main&style=flat-square&label=changelog)](https://github.com/nousergon/nousergon-docs/actions)
[![License](https://img.shields.io/github/license/nousergon/nousergon-docs?style=flat-square)](LICENSE)

[Nous Ergon](https://nousergon.ai) builds small, measured systems: Crucible for experiments on trading rules, the tools that run agents and services, and a few products. This page says which repository does what. Each repository's own README says how to run it.

## Crucible: experiments on trading rules

| Repository | What it does |
|---|---|
| [`crucible`](https://github.com/nousergon/crucible) | The experiment harness: scores each trading rule on every trading day, compares it with the current champion, and promotes only on evidence |
| [`crucible-trader`](https://github.com/nousergon/crucible-trader) | The trader: reads the champion and the day's predictions, and refuses to trade without a proven champion |
| [`crucible-executor`](https://github.com/nousergon/crucible-executor) | Order execution and the trading day's jobs, from the first version |
| [`nousergon-data`](https://github.com/nousergon/nousergon-data) | Collects prices, macro data, index members and filings |
| [`crucible-dashboard`](https://github.com/nousergon/crucible-dashboard) | Read-only views, and the public site [nousergon.ai](https://nousergon.ai) |

Harness and trader share only two published files, so each runs without the other:

```mermaid
flowchart LR
    Data[nousergon-data<br/>collect] --> Harness[crucible<br/>score, compare, promote]
    Harness -- champion and predictions --> Trader[crucible-trader<br/>decide]
    Trader --> Executor[crucible-executor<br/>place orders]
    Harness -. read only .-> Dashboard[crucible-dashboard]
    Executor -. read only .-> Dashboard
```

`crucible-research`, `crucible-predictor`, `crucible-backtester` and `crucible-evaluator` belong to the first version of Crucible, which `crucible` replaces.

## Running agents and services

| Repository | What it does |
|---|---|
| [`praxis`](https://github.com/nousergon/praxis) | Turns issues into reviewed, merged pull requests with coding agents |
| [`agens`](https://github.com/nousergon/agens) | Runtime for an agent that works as a teammate in Slack |
| [`krepis`](https://github.com/nousergon/krepis) | Foundation library: model router, trading calendar, alerts and other parts every layer uses |
| [`nousergon-lib`](https://github.com/nousergon/nousergon-lib) | Shared tools on top of krepis: deploys, monitoring, reusable CI workflows |
| [`nousergon-console`](https://github.com/nousergon/nousergon-console) | One read-only page on what runs, what failed and what is unknown |
| [`flow-doctor`](https://github.com/nousergon/flow-doctor) | Error reports for Python pipelines, with a diagnosis |
| [`scannerctl`](https://github.com/nousergon/scannerctl) | Stops secrets from leaving in outbound text |
| [`oiax`](https://github.com/nousergon/oiax) | Gives an agent the rules that fit its current task |

## Products

| Repository | What it does |
|---|---|
| [`metron`](https://github.com/nousergon/metron) | Portfolio analytics |
| [`vires`](https://github.com/nousergon/vires) | Strength-training tracker |
| [`morning-signal`](https://github.com/nousergon/morning-signal) | A daily news briefing as a podcast |
| [`nousergon-auth`](https://github.com/nousergon/nousergon-auth) | Sign-in for the products above |

Code and approach are public. Settings, strategy and prompts are private.

## Development and testing

### What this repository is

The map of the public repositories (this page), the generated Python API reference of the Crucible repositories, and the scripts that collect their changelogs.

### Why it exists

One place to start reading, and one place for tooling that spans several repositories.

### How to run it

The tooling is plain Python scripts. Run them from the repository root, for example `python scripts/aggregate_periodic.py --help`. Each script's usage is described in [scripts/README.md](scripts/README.md).

### How to test it

Run the full suite from the repository root:

```bash
python -m pytest scripts/ -q
```

The README itself is checked by `python -m pytest scripts/test_readme_baseline.py -q`.

### Where to find deeper documentation

- [scripts/README.md](scripts/README.md) — script usage
- [docs/index.md](docs/index.md) — start page of the API reference
- [nousergon.ai](https://nousergon.ai) — module documentation and blog

## License

AGPL-3.0-only — see [LICENSE](LICENSE). Commercial licenses available — contact brian@nousergon.ai.
