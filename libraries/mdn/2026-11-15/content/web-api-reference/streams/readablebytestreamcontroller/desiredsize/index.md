---
title: "ReadableByteStreamController: desiredSize property"
short-title: desiredSize
slug: Web/API/ReadableByteStreamController/desiredSize
page-type: web-api-instance-property
browser-compat: api.ReadableByteStreamController.desiredSize
---

> **Note:** This feature is available in Web Workers.

The **`desiredSize`** read-only property of the `ReadableByteStreamController` interface returns the number of bytes required to fill the stream's internal queue to its "desired size".

The value is used by the stream to indicate a preferred flow rate to the underlying source.
Sources that support throttling or pausing their inflow of data (not all do!) should control the inflow such that `desiredSize` of the stream buffer is kept positive and as close to zero as possible.

The `desiredSize` is used to apply [backpressure](/en-US/docs/Web/API/Streams_API/Concepts#backpressure) from downstream consumers.

## Value

A number, or `null`.

The number can be negative if the queue is over-full. Although the queue size is measured in bytes, a fractional [high water mark](/en-US/docs/Web/API/Streams_API/Concepts#internal_queues_and_queuing_strategies) can cause the number to have a fractional component. The value is `null` if the stream has errored and `0` if it is closed.

## Examples

The [A readable stream with an underlying push source and backpressure support](https://streams.spec.whatwg.org/#example-rs-push-backpressure) example in the spec provides a good example of using `desiredSize` to manually detect when the stream is full and apply backpressure.

While the example uses a default source, the concepts are exactly the same as for readable byte sources.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableByteStreamController.desiredSize`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/desiredSize#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableByteStreamController.desiredSize`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/desiredSize#browser_compatibility>_

## See also

- [Using readable byte streams](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
- `ReadableByteStreamController`
