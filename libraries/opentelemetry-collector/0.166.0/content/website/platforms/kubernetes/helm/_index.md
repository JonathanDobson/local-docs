---
title: "OpenTelemetry Helm Charts"
source: https://opentelemetry.io/docs/platforms/kubernetes/helm/
---

# OpenTelemetry Helm Charts

Site [llms.txt](/llms.txt)

---

## Introduction

[Helm](https://helm.sh/) is a CLI solution for managing Kubernetes applications.

If you chose to use Helm, you can use
[OpenTelemetry Helm Charts](https://github.com/open-telemetry/opentelemetry-helm-charts)
to manage installs of the [OpenTelemetry Collector](/docs/collector),
[OpenTelemetry Operator](/docs/platforms/kubernetes/operator), and
[OpenTelemetry Demo](/docs/demo).

Add the OpenTelemetry Helm repository with:

```sh
helm repo add open-telemetry https://open-telemetry.github.io/opentelemetry-helm-charts
```

---

Section pages:

- [OpenTelemetry Collector Chart](/docs/platforms/kubernetes/helm/collector/)
- [OpenTelemetry Demo Chart](/docs/platforms/kubernetes/helm/demo/)
- [OpenTelemetry Operator Chart](/docs/platforms/kubernetes/helm/operator/)
