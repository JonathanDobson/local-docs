---
title: "HTMLInputElement: value property"
short-title: value
slug: Web/API/HTMLInputElement/value
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.value
---

The **`value`** property of the `HTMLInputElement` interface represents the current value of the `<input>` element as a string.

This property can also be set directly, for example to set a default value based on some condition.

## Value

A string specifying the default value of the `<input>` element.

## Examples

### Retrieving a text input's value

In this example, the log displays the current value as the user enters data into the input.

#### HTML

We include an `<input>` and an associated `<label>`, with a `<pre>` container for our output.

```html
<label for="given-name">Your name:</label>

<input name="given-name" id="given-name" />

<pre id="log"></pre>
```

#### JavaScript

The `<pre>` element's `innerText` is updated to the current value of the `<input>` every time a `keyup` event is fired.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("given-name");

inputElement.addEventListener("keyup", () => {
  logElement.innerText = `Name: ${inputElement.value}`;
});
```

```css hidden
#log {
  height: 20px;
  padding: 0.5rem;
  background-color: #ededed;
}
```

#### Results

### Retrieving a color value

This example demonstrates that the `value` property with an `<input>` of type `color`.

#### HTML

We include an `<input>` of type `color`:

```html
<label for="color">Pick a color:</label>

<input name="color" id="color" type="color" />

<pre id="log"></pre>
```

#### JavaScript

The `<pre>` element's `innerText` is updated with the default color value (`#000000`) and then updated every time a `change` event is fired.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("color");

logElement.innerText = `Color: ${inputElement.value}`;

inputElement.addEventListener("change", () => {
  logElement.innerText = `Color: ${inputElement.value}`;
});
```

```css hidden
#log {
  height: 20px;
  padding: 0.5rem;
  background-color: #ededed;
}
```

#### Results

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.value`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.value`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement.valueAsDate`
- `HTMLInputElement.valueAsNumber`
