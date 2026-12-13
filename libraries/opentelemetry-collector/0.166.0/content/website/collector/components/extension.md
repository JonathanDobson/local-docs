---
title: "Extensions"
source: https://opentelemetry.io/docs/collector/components/extension/
---

# Extensions

> List of available OpenTelemetry Collector extensions

---

Site [llms.txt](/llms.txt)

---

Extensions provide additional capabilities like health checks and service
discovery. For more information on how to configure extensions, see the
[Collector configuration documentation](/docs/collector/configuration/#extensions).

## Extensions

<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Distributions<sup><a href="#fn:1" class="footnote-ref" role="doc-noteref">1</a></sup></th>
    <th>Stability<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
  </tr>
</thead>
<tbody><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/ackextension" target='_blank'>ACK Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/asapauthextension" target='_blank'>ASAP Client Authentication Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/awsproxy" target='_blank'>AWS Proxy Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/azureauthextension" target='_blank'>Azure Authenticator Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/basicauthextension" target='_blank'>Basic Auth Authenticator Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/bearertokenauthextension" target='_blank'>Bearer Token Authenticator Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/cgroupruntimeextension" target='_blank'>Cgroup Go Runtime Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/datadogextension" target='_blank'>Datadog Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/filetelemetrypolicyextension" target='_blank'>File Telemetry Policy Extension</a></td>
      <td>contrib</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/googleclientauthextension" target='_blank'>Google Client Auth Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/headerssetterextension" target='_blank'>Headers Setter Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/healthcheckextension" target='_blank'>Health Check Extension</a></td>
      <td>contrib, core, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/healthcheckv2extension" target='_blank'>Health Check Extension V2</a></td>
      <td>contrib</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/httpforwarderextension" target='_blank'>HTTP Forwarder Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/jaegerremotesampling" target='_blank'>Jaeger Remote Sampling Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/k8sleaderelector" target='_blank'>Kubernetes Leader Elector Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/mcp" target='_blank'>MCP Server</a></td>
      <td>contrib</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/extension/memorylimiterextension" target='_blank'>Memory Limiter Extension</a></td>
      <td>core</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/oauth2clientauthextension" target='_blank'>OAuth2 Client Credentials Authenticator Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/oidcauthextension" target='_blank'>OIDC Authenticator Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/opampextension" target='_blank'>OpAMP Agent Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/pprofextension" target='_blank'>Performance Profiler Extension</a></td>
      <td>contrib, core, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/remotetapextension" target='_blank'>Remote Tap Extension</a></td>
      <td>contrib</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/sdnotifyextension" target='_blank'>sd_notify Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/sigv4authextension" target='_blank'>SigV4 Authenticator Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/solarwindsapmsettingsextension" target='_blank'>Solarwinds APM Settings extension</a></td>
      <td>contrib</td>
      <td>development</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/sumologicextension" target='_blank'>Sumo Logic Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector/tree/v0.166.0/extension/zpagesextension" target='_blank'>zPages Extension</a></td>
      <td>contrib, core, K8s</td>
      <td>beta</td>
    </tr>
</tbody>
</table>

## Encoding Extensions

<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Distributions<sup><a href="#fn:1" class="footnote-ref" role="doc-noteref">1</a></sup></th>
    <th>Stability<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
  </tr>
</thead>
<tbody><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/avrologencodingextension" target='_blank'>AVRO Log Encoding Extension</a> ⚠️</td>
      <td>contrib</td>
      <td>unmaintained</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/awscloudwatchmetricstreamsencodingextension" target='_blank'>AWS CloudWatch Metric Streams Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/awslogsencodingextension" target='_blank'>AWS Logs Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/azureencodingextension" target='_blank'>Azure Logs/Traces/Metrics Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/googlecloudlogentryencodingextension" target='_blank'>Google Cloud LogEntry Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/jaegerencodingextension" target='_blank'>Jaeger Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/jsonlogencodingextension" target='_blank'>JSON Log Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/otlpencodingextension" target='_blank'>OTLP Encoding Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/skywalkingencodingextension" target='_blank'>Skywalking Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/textencodingextension" target='_blank'>Text Encoding Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/encoding/zipkinencodingextension" target='_blank'>Zipkin Encoding Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr>
</tbody>
</table>

## Observer Extensions

<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Distributions<sup><a href="#fn:1" class="footnote-ref" role="doc-noteref">1</a></sup></th>
    <th>Stability<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
  </tr>
</thead>
<tbody><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/observer/cfgardenobserver" target='_blank'>Cloud Foundry Garden Observer Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/observer/dockerobserver" target='_blank'>Docker Observer Extension</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/observer/ecsobserver" target='_blank'>Amazon Elastic Container Service Observer</a></td>
      <td>contrib</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/observer/hostobserver" target='_blank'>Host Observer Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/observer/k8sobserver" target='_blank'>Kubernetes Observer Extension</a></td>
      <td>contrib, K8s</td>
      <td>alpha</td>
    </tr>
</tbody>
</table>

## Storage Extensions

<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Distributions<sup><a href="#fn:1" class="footnote-ref" role="doc-noteref">1</a></sup></th>
    <th>Stability<sup><a href="#fn:2" class="footnote-ref" role="doc-noteref">2</a></sup></th>
  </tr>
</thead>
<tbody><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/storage/dbstorage" target='_blank'>Database Storage Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/storage/filestorage" target='_blank'>File Storage Extension</a></td>
      <td>contrib, K8s</td>
      <td>beta</td>
    </tr><tr>
      <td><a href="https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/v0.166.0/extension/storage/redisstorageextension" target='_blank'>Redis Storage Extension</a></td>
      <td>contrib</td>
      <td>alpha</td>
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
