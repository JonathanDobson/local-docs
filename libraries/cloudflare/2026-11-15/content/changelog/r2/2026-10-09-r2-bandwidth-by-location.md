---
title: R2 bandwidth by Cloudflare location
description: View R2 bandwidth by the Cloudflare location that served each request.
source_url: https://developers.cloudflare.com/changelog/post/2026-10-09-r2-bandwidth-by-location/
---

October 9, 2026

## R2 bandwidth by Cloudflare location

[R2](https://developers.cloudflare.com/r2/)

You can now view R2 bandwidth by the Cloudflare location that served each request in the Cloudflare UI. This helps you see which locations consume the most bandwidth with options to select a specific bucket and download (read) vs upload (write) bandwidth.

[Go to **R2 overview** ↗](https://dash.cloudflare.com/?to=/:account/r2/metrics) ![R2 bandwidth by location chart showing throughput for the top five Cloudflare locations](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=665,height=427,format=webp/_astro/r2-bandwidth-by-location.JMiyoI-0.png)

By default, the chart shows the top five locations by total bandwidth consumed during the selected time range. Use the **Top 5 locations** dropdown to select other locations, up to six at a time.

For more information, refer to [R2 metrics and analytics](https://developers.cloudflare.com/r2/platform/metrics-analytics/).
