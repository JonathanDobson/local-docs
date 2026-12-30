---
title: "ValidityState: stepMismatch property"
short-title: stepMismatch
slug: Web/API/ValidityState/stepMismatch
page-type: web-api-instance-property
browser-compat: api.ValidityState.stepMismatch
---

The read-only **`stepMismatch`** property of the [`ValidityState`](/en-US/docs/Web/API/ValidityState) interface indicates if the value of an `<input>`, after having been edited by the user, does not conform to the constraints set by the element's `step` attribute.

If the field is numeric in nature, including the `date`, `month`, `week`, `time`, `datetime-local`, `number` and `range` types and the step value is not `any`, if the value don't doesn't conform to the constraints set by the [`step`](/en-US/docs/Web/HTML/Reference/Attributes/step) and [`min`](/en-US/docs/Web/HTML/Reference/Attributes/min) values, then `stepMismatch` will be true. If the remainder of the form control's value less the [`min`](/en-US/docs/Web/HTML/Reference/Attributes/min) value, divided by the [`step`](/en-US/docs/Web/HTML/Reference/Attributes/step) value (which defaults to 1 if omitted) is not zero, there is a mismatch.

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Input with step mismatch

The following example checks the validity of a [numeric input element](/en-US/docs/Web/HTML/Reference/Elements/input/number).
A constraint has been added using the [`step` attribute](/en-US/docs/Web/HTML/Reference/Elements/input/number#step) which means the input expects increments of 5 as values.
If the user enters a number that's not divisible by 5, the element fails constraint validation, and the styles matching `:invalid` CSS pseudo-class are applied.

```css
input:invalid {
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
<input type="number" id="degrees" step="5" />
```

```js
const userInput = document.getElementById("degrees");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.stepMismatch) {
    log("Input must be divisible by 5");
  } else {
    log("Input is valid…");
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ValidityState.stepMismatch`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/stepMismatch#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ValidityState.stepMismatch`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/stepMismatch#browser_compatibility>_

## See also

- [Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
- [Forms: Data form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [`step` attribute](/en-US/docs/Web/HTML/Reference/Attributes/step)
