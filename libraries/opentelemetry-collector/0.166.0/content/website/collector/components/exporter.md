---
title: "Exporters"
source: https://opentelemetry.io/docs/collector/components/exporter/
---

# Exporters

> List of available OpenTelemetry Collector exporters

---

Site [llms.txt](/llms.txt)

---

Exporters send telemetry data to observability backends and destinations. For
more information on how to configure exporters, see the
[Collector configuration documentation](/docs/collector/configuration/#exporters).


> [!NOTE]
>
> Components marked with :warning: are unmaintained and have no active
> codeowners. They may not receive regular updates or bug fixes.


<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Distributions<sup><a href="#fn:1" class="footnote-ref" role="doc-noteref">1</a></sup></th>
    <th>Traces<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
    <th>Metrics<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
    <th>Logs<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
  </tr>
</thead>
<tbody><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/alertmanagerexporter" target='_blank'>Alertmanager Exporter</a></td>
      <td>contrib</td>
      <td>development</td>
      <td>-</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/alibabacloudlogserviceexporter" target='_blank'>AlibabaCloud LogService Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/awscloudwatchlogsexporter" target='_blank'>AWS CloudWatch Logs Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/awsemfexporter" target='_blank'>AWS CloudWatch EMF Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/awskinesisexporter" target='_blank'>AWS Kinesis Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/awss3exporter" target='_blank'>AWS S3 Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/awsxrayexporter" target='_blank'>AWS X-Ray Tracing Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/azureblobexporter" target='_blank'>Azure Blob Storage Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/azuredataexplorerexporter" target='_blank'>Azure Data Explorer Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/azuremonitorexporter" target='_blank'>Azure Monitor Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/bmchelixexporter" target='_blank'>BMC Helix Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/cassandraexporter" target='_blank'>Cassandra Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/clickhouseexporter" target='_blank'>ClickHouse Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>alpha</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/coralogixexporter" target='_blank'>Coralogix Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/datadogexporter" target='_blank'>Datadog Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/datasetexporter" target='_blank'>DataSet Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/exporter/debugexporter" target='_blank'>Debug Exporter</a></td>
      <td>contrib, core, K8s</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/dorisexporter" target='_blank'>Apache Doris Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/elasticsearchexporter" target='_blank'>Elasticsearch Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/faroexporter" target='_blank'>Faro Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/fileexporter" target='_blank'>File Exporter</a></td>
      <td>contrib, core, K8s</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/googlecloudexporter" target='_blank'>Google Cloud Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/googlecloudpubsubexporter" target='_blank'>Google Cloud Pub/Sub Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/googlecloudstorageexporter" target='_blank'>Google Cloud Storage Exporter</a></td>
      <td>contrib</td>
      <td>development</td>
      <td>development</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/googlemanagedprometheusexporter" target='_blank'>Google Cloud Managed Prometheus Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/honeycombmarkerexporter" target='_blank'>Honeycomb Marker Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/influxdbexporter" target='_blank'>InfluxDB Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/kafkaexporter" target='_blank'>Kafka Exporter</a></td>
      <td>contrib, core</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/loadbalancingexporter" target='_blank'>Load Balancing Exporter</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
      <td>alpha</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/logicmonitorexporter" target='_blank'>LogicMonitor Exporter</a> ⚠️</td>
      <td>contrib</td>
      <td>unmaintained</td>
      <td>-</td>
      <td>unmaintained</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/logzioexporter" target='_blank'>Logz.io Exporter</a> ⚠️</td>
      <td>contrib</td>
      <td>unmaintained</td>
      <td>-</td>
      <td>unmaintained</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/natsexporter" target='_blank'>NATS Exporter</a></td>
      <td>contrib</td>
      <td>development</td>
      <td>development</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/exporter/nopexporter" target='_blank'>No-op Exporter</a></td>
      <td>contrib, core, K8s</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/opensearchexporter" target='_blank'>OpenSearch Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>development</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/otelarrowexporter" target='_blank'>OpenTelemetry Arrow Exporter</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/exporter/otlpexporter" target='_blank'>OTLP gRPC Exporter</a></td>
      <td>contrib, core, K8s, otlp</td>
      <td>stable</td>
      <td>stable</td>
      <td>stable</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/exporter/otlphttpexporter" target='_blank'>OTLP HTTP Exporter</a></td>
      <td>contrib, core, K8s, otlp</td>
      <td>stable</td>
      <td>stable</td>
      <td>stable</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/prometheusexporter" target='_blank'>Prometheus Exporter</a></td>
      <td>contrib, core</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/prometheusremotewriteexporter" target='_blank'>Prometheus Remote Write Exporter</a></td>
      <td>contrib, core</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/pulsarexporter" target='_blank'>Pulsar Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/rabbitmqexporter" target='_blank'>RabbitMQ Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/sematextexporter" target='_blank'>Sematext Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/sentryexporter" target='_blank'>Sentry Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/signalfxexporter" target='_blank'>SignalFx Exporter</a></td>
      <td>contrib</td>
      <td>deprecated</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/splunkhecexporter" target='_blank'>Splunk HTTP Event Collector (HEC) Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/stefexporter" target='_blank'>STEF Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/sumologicexporter" target='_blank'>Sumo Logic Exporter</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/syslogexporter" target='_blank'>Syslog Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/tencentcloudlogserviceexporter" target='_blank'>TencentCloud LogService Exporter</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/tinybirdexporter" target='_blank'>Tinybird Exporter</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/exporter/zipkinexporter" target='_blank'>Zipkin Exporter</a></td>
      <td>contrib, core</td>
      <td>beta</td>
      <td>-</td>
      <td>-</td>
    </tr>
</tbody>
</table><div class="footnotes">
  <ol>
    <li id="fn:1">
      Shows which <a href="/docs/collector/distributions/">distributions</a> (core, contrib, K8s, etc.) include this component.
    </li><li id="fn:2">
      For details about component stability levels, see the <a href="https://github.com/open-telemetry/opentelemetry-collector/blob/main/docs/component-stability.md" target="_blank" rel="noopener" class="external-link">OpenTelemetry Collector component stability definitions</a>.
    </li></ol>
</div>
