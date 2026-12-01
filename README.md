# Architecture Diagrams as Code

[![render](https://github.com/dhramns/architecture-diagrams-as-code/actions/workflows/render.yml/badge.svg)](https://github.com/dhramns/architecture-diagrams-as-code/actions/workflows/render.yml)

Architecture diagrams for my portfolio projects, written in **Python** with [mingrammer/diagrams](https://diagrams.mingrammer.com) and rendered by **Graphviz** in CI.

Diagrams that live as code get reviewed in pull requests, diffed, and versioned with the infrastructure they describe. That beats a `final_v3_REAL.drawio` sitting on someone's laptop.

## Gallery

### Azure landing zone
Hub-and-spoke networking, a firewall for forced tunnelling, central logging, and policy, Defender and budget guardrails. Source: [azure-landing-zone-terraform](https://github.com/dhramns/azure-landing-zone-terraform)

![Azure landing zone](images/azure_landing_zone.png)

### AWS secure account baseline
VPC, tamper-evident audit logs with a KMS CMK, GuardDuty and Security Hub feeding EventBridge and SNS, and keyless CI through OIDC. Source: [aws-secure-baseline-terraform](https://github.com/dhramns/aws-secure-baseline-terraform)

![AWS secure baseline](images/aws_secure_baseline.png)

### Serverless URL shortener
API Gateway, Lambda and DynamoDB, with alarms and an OIDC deploy pipeline. Source: [aws-serverless-api](https://github.com/dhramns/aws-serverless-api)

![Serverless API](images/serverless_api.png)

### Kubernetes delivery with GitOps
CI with a kind cluster and a zero-downtime test, then GHCR, then an Argo CD ApplicationSet deploying to a hardened deployment. Source: [k8s-gitops-platform](https://github.com/dhramns/k8s-gitops-platform)

![Kubernetes delivery](images/k8s_delivery.png)

### Alerting: from signal to a human
Alert rules and an action group feed the relay Function, which posts to Teams, Slack and Discord with runbook links. Source: [azure-monitoring-as-code](https://github.com/dhramns/azure-monitoring-as-code) and [azure-alert-relay](https://github.com/dhramns/azure-alert-relay)

![Alerting flow](images/alerting_flow.png)

## Render locally

```bash
sudo apt-get install graphviz        # or: brew install graphviz
pip install -r requirements.txt
python render_all.py                 # writes images/*.png
```

## How it's organised

```
diagrams_src/
  style.py              # shared fonts, spacing, output folder → consistent look
  azure_landing_zone.py # one module per diagram, each exposing render()
  ...
render_all.py           # discovers and renders every module
```

CI ([`render.yml`](.github/workflows/render.yml)) re-renders on every change to `diagrams_src/` and commits the updated PNGs, so the images can never drift from their source.
