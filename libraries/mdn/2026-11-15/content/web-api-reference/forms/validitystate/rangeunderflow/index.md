---
title: "ValidityState: rangeUnderflow property"
short-title: rangeUnderflow
slug: Web/API/ValidityState/rangeUnderflow
page-type: web-api-instance-property
browser-compat: api.ValidityState.rangeUnderflow
---

The read-only **`rangeUnderflow`** property of the [`ValidityState`](/en-US/docs/Web/API/ValidityState) interface indicates if the value of an `<input>`, after having been edited by the user, does not conform to the constraints set by the element's [`min`](/en-US/docs/Web/HTML/Reference/Attributes/min) attribute.

If the field is numeric in nature, including the `date`, `month`, `week`, `time`, `datetime-local`, `number` and `range` types and a `min` value is set, if the value doesn't conform to the constraints set by the [`min`](/en-US/docs/Web/HTML/Reference/Attributes/step) value, the `rangeUnderflow` property will be true.

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Input with numeric underflow

The following example checks the validity of a [numeric input element](/en-US/docs/Web/HTML/Reference/Elements/input/number).
A constraint has been added using the [`min` attribute](/en-US/docs/Web/HTML/Reference/Elements/input/number#min) which sets a minimum value of `18` for the input.
If the user enters a number lower than 18, the element fails constraint validation, and the styles matching `:invalid` and `:out-of-range` CSS pseudo-classes

```css
/* or :invalid */
input:out-of-range {
  outline: red solid 3px;
}
```

```css hidden
body {
  margin: 0.5rem;
}
pre {
  padding: 1rem;
  height: 2rem;
  background-color: lightgrey;
  outline: 1px solid grey;
}
```

```html
<pre id="log">Validation logged here...</pre>
<input type="number" id="age" min="18" />
```

```js
const userInput = document.getElementById("age");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.rangeUnderflow) {
    log("Number is too low!");
  } else {
    log("Valid…");
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ValidityState.rangeUnderflow`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ValidityState.rangeUnderflow`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow#browser_compatibility>_

## See also

- `ValidityState.rangeOverflow`
- [Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
- [Forms: Data form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [`step` attribute](/en-US/docs/Web/HTML/Reference/Attributes/step)
- [`max` attribute](/en-US/docs/Web/HTML/Reference/Attributes/max)
