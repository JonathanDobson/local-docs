---
title: "Install the Collector on macOS"
source: https://opentelemetry.io/docs/collector/install/binary/macos/
---

# Install the Collector on macOS

Site [llms.txt](/llms.txt)

---

macOS [releases][] are available for Intel and ARM systems. The releases are
packaged as gzipped tarballs (`.tar.gz`). To unpack them, run the following
commands:

   

    
**Intel**

        
```sh
curl --proto '=https' --tlsv1.2 -fOL https://github.com/open-telemetry/opentelemetry-collector-releases/releases/download/v0.166.0/otelcol_0.166.0_darwin_amd64.tar.gz
tar -xvf otelcol_0.166.0_darwin_amd64.tar.gz
```

    
**ARM**

        
```sh
curl --proto '=https' --tlsv1.2 -fOL https://github.com/open-telemetry/opentelemetry-collector-releases/releases/download/v0.166.0/otelcol_0.166.0_darwin_arm64.tar.gz
tar -xvf otelcol_0.166.0_darwin_arm64.tar.gz
```

Every Collector release includes an executable that you can unpack and run.

[releases]:
  https://github.com/open-telemetry/opentelemetry-collector-releases/releases
