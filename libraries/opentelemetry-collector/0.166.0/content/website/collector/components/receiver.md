---
title: "Receivers"
source: https://opentelemetry.io/docs/collector/components/receiver/
---

# Receivers

> List of available OpenTelemetry Collector receivers

---

Site [llms.txt](/llms.txt)

---

Receivers collect telemetry data from various sources and formats. For more
information on how to configure receivers, see the
[Collector configuration documentation](/docs/collector/configuration/#receivers).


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
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/activedirectorydsreceiver" target='_blank'>Active Directory Domain Services Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/activedirectoryinvreceiver" target='_blank'>Windows Active Directory Inventory Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/aerospikereceiver" target='_blank'>Aerospike Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/apachereceiver" target='_blank'>Apache Web Server Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/apachesparkreceiver" target='_blank'>Apache Spark Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awscloudwatchreceiver" target='_blank'>AWS CloudWatch Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awscontainerinsightreceiver" target='_blank'>AWS Container Insights Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awsecscontainermetricsreceiver" target='_blank'>AWS ECS Container Metrics Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awsfirehosereceiver" target='_blank'>AWS Kinesis Data Firehose Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awslambdareceiver" target='_blank'>AWS Lambda Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awss3receiver" target='_blank'>AWS S3 Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/awsxrayreceiver" target='_blank'>AWS X-Ray Receiver</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/azureblobreceiver" target='_blank'>Azure Blob Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/azureeventhubreceiver" target='_blank'>Azure Event Hub Receiver</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/azurefunctionsreceiver" target='_blank'>Azure Functions Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/azuremonitorreceiver" target='_blank'>Azure Monitor Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/carbonreceiver" target='_blank'>Carbon Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/chronyreceiver" target='_blank'>Chrony Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/ciscoosreceiver" target='_blank'>Cisco OS Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/cloudflarereceiver" target='_blank'>Cloudflare Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/cloudfoundryreceiver" target='_blank'>Cloud Foundry Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/collectdreceiver" target='_blank'>CollectD `write_http` plugin JSON receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/couchdbreceiver" target='_blank'>CouchDB Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/datadogreceiver" target='_blank'>Datadog Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/dnscheckreceiver" target='_blank'>DNS Check Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/dockerstatsreceiver" target='_blank'>Docker Stats Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/elasticsearchreceiver" target='_blank'>Elasticsearch Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/envoyalsreceiver" target='_blank'>Envoy ALS (Access Log Service) Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/expvarreceiver" target='_blank'>Expvar Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/faroreceiver" target='_blank'>Faro Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/filelogreceiver" target='_blank'>File Log Receiver</a></td>
      <td>contrib, core, K8s</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/filestatsreceiver" target='_blank'>File Stats Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/flinkmetricsreceiver" target='_blank'>FlinkMetrics Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/fluentforwardreceiver" target='_blank'>Fluent Forward Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/githubreceiver" target='_blank'>GitHub Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/gitlabreceiver" target='_blank'>GitLab Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/gnmireceiver" target='_blank'>gNMI Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/googlecloudmonitoringreceiver" target='_blank'>Google Cloud Monitoring Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/googlecloudpubsubpushreceiver" target='_blank'>Google Pub/Sub Push Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/googlecloudpubsubreceiver" target='_blank'>Google Pub/Sub Receiver</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/googlecloudspannerreceiver" target='_blank'>Google Cloud Spanner Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/haproxyreceiver" target='_blank'>HAProxy Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/hostmetricsreceiver" target='_blank'>Host Metrics Receiver</a></td>
      <td>contrib, core, K8s</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/httpcheckreceiver" target='_blank'>HTTP Check Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/huaweicloudcesreceiver" target='_blank'>Huawei Cloud CES Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/icmpcheckreceiver" target='_blank'>ICMP Check Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/iisreceiver" target='_blank'>Microsoft IIS Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/influxdbreceiver" target='_blank'>InfluxDB Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/jaegerreceiver" target='_blank'>Jaeger Receiver</a></td>
      <td>contrib, core, K8s</td>
      <td>beta</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/journaldreceiver" target='_blank'>Journald Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/k8sclusterreceiver" target='_blank'>Kubernetes Cluster Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/k8seventsreceiver" target='_blank'>Kubernetes Events Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/k8sobjectsreceiver" target='_blank'>Kubernetes Objects Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/kafkametricsreceiver" target='_blank'>Kafka Metrics Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/kafkareceiver" target='_blank'>Kafka Receiver</a></td>
      <td>contrib, core</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/kubeletstatsreceiver" target='_blank'>Kubelet Stats Receiver</a></td>
      <td>contrib, K8s</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/libhoneyreceiver" target='_blank'>Libhoney Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/lokireceiver" target='_blank'>Loki Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/macosunifiedloggingreceiver" target='_blank'>macOS Unified Logging Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/memcachedreceiver" target='_blank'>Memcached Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/mongodbatlasreceiver" target='_blank'>MongoDB Atlas Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/mongodbreceiver" target='_blank'>MongoDB Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/mysqlreceiver" target='_blank'>MySQL Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/namedpipereceiver" target='_blank'>Named Pipe Receiver</a> ⚠️</td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>unmaintained</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/natsreceiver" target='_blank'>NATS Receiver</a></td>
      <td>contrib</td>
      <td>development</td>
      <td>development</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/netflowreceiver" target='_blank'>Netflow Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/nginxreceiver" target='_blank'>NGINX Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/receiver/nopreceiver" target='_blank'>No-op Receiver</a></td>
      <td>contrib, core</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/nsxtreceiver" target='_blank'>NSX-T Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/ntpreceiver" target='_blank'>NTP Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/oracledbreceiver" target='_blank'>Oracle DB Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/osqueryreceiver" target='_blank'>osquery Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/otelarrowreceiver" target='_blank'>Apache Arrow OTLP Receiver</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/otlpjsonfilereceiver" target='_blank'>OTLP JSON File Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/receiver/otlpreceiver" target='_blank'>OTLP Receiver</a></td>
      <td>contrib, core, K8s, otlp</td>
      <td>stable</td>
      <td>stable</td>
      <td>stable</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/podmanreceiver" target='_blank'>Podman Stats Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/postgresqlreceiver" target='_blank'>PostgreSQL Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/pprofreceiver" target='_blank'>Pprof Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/prometheusreceiver" target='_blank'>Prometheus Receiver</a></td>
      <td>contrib, core, K8s</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/prometheusremotewritereceiver" target='_blank'>Prometheus Remote Write Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/pulsarreceiver" target='_blank'>Pulsar Receiver</a></td>
      <td>contrib</td>
      <td>alpha</td>
      <td>alpha</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/purefareceiver" target='_blank'>Pure Storage FlashArray Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/purefbreceiver" target='_blank'>Pure Storage FlashBlade Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/rabbitmqreceiver" target='_blank'>RabbitMQ Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/receivercreator" target='_blank'>Receiver Creator</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
      <td>beta</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/redfishreceiver" target='_blank'>Redfish Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>development</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/redisreceiver" target='_blank'>Redis Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/riakreceiver" target='_blank'>Riak Receiver</a> ⚠️</td>
      <td>contrib</td>
      <td>-</td>
      <td>unmaintained</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/saphanareceiver" target='_blank'>SAP HANA Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/simpleprometheusreceiver" target='_blank'>Simple Prometheus Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/skywalkingreceiver" target='_blank'>SkyWalking Receiver</a></td>
      <td>contrib</td>
      <td>beta</td>
      <td>development</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/snmpreceiver" target='_blank'>SNMP Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/snowflakereceiver" target='_blank'>Snowflake Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/solacereceiver" target='_blank'>Solace Receiver</a> ⚠️</td>
      <td>contrib</td>
      <td>unmaintained</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/splunkenterprisereceiver" target='_blank'>Splunk Enterprise Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/splunkhecreceiver" target='_blank'>Splunk HEC Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/sqlqueryreceiver" target='_blank'>SQL Query Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/sqlserverreceiver" target='_blank'>Microsoft SQL Server Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/sshcheckreceiver" target='_blank'>SSH Check Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/statsdreceiver" target='_blank'>StatsD Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/stefreceiver" target='_blank'>STEF Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/syslogreceiver" target='_blank'>Syslog Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/systemdreceiver" target='_blank'>Systemd Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/tcpcheckreceiver" target='_blank'>TCP Check Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/tcplogreceiver" target='_blank'>TCP Log Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/tlscheckreceiver" target='_blank'>TLS Check Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/udplogreceiver" target='_blank'>UDP Log Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/vcenterreceiver" target='_blank'>vCenter Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/vcrreceiver" target='_blank'>VCR Receiver</a></td>
      <td>contrib</td>
      <td>development</td>
      <td>development</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/webhookeventreceiver" target='_blank'>Webhook Event Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/windowseventlogreceiver" target='_blank'>Windows Event Log Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>-</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/windowsperfcountersreceiver" target='_blank'>Windows Performance Counters Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>beta</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/windowsservicereceiver" target='_blank'>Windows Service Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/yanggrpcreceiver" target='_blank'>YANG gRPC Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/zipkinreceiver" target='_blank'>Zipkin Receiver</a></td>
      <td>contrib, core, K8s</td>
      <td>beta</td>
      <td>-</td>
      <td>-</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/receiver/zookeeperreceiver" target='_blank'>Zookeeper Receiver</a></td>
      <td>contrib</td>
      <td>-</td>
      <td>alpha</td>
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
