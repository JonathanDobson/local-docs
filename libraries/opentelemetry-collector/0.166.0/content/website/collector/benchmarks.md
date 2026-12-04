---
title: "Benchmarks"
source: https://opentelemetry.io/docs/collector/benchmarks/
---

# Benchmarks

> CPU and memory use of the Collector under 10k-per-second log, metric and trace loads

---

Site [llms.txt](/llms.txt)

---

The OpenTelemetry Collector runs load tests on every commit to the
[opentelemetry-collector-contrib][] repository. These load tests run the binary
of collector with various configuration options per test and send traffic
through the collector. For more details about the testing environment, see
[Testbed][].

This page charts a subset of the benchmark [data][]. For the full dashboard, see
[Collector Benchmarks][].

> [!TIP]
>
> In a chart below, hover over a point for its value and commit; click it for a
> link to the commit.



<!-- prettier-ignore-start -->
[Collector Benchmarks]: https://open-telemetry.github.io/opentelemetry-collector-contrib/benchmarks/loadtests/
[opentelemetry-collector-contrib]: https://github.com/open-telemetry/opentelemetry-collector-contrib/
[data]: <https://open-telemetry.github.io/opentelemetry-collector-contrib/benchmarks/loadtests/data.js>
[Testbed]: https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/testbed#opentelemetry-collector-testbed
<!-- prettier-ignore-end -->
