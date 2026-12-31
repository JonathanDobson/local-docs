# useSubmit

_Applies to these modes: framework, data._

## Summary

The imperative version of [`<Form>`](../components/Form) that lets you submit a form
from code instead of a user interaction.

The `viewTransition` submission option is deprecated. Use React's
[`<ViewTransition>`](https://react.dev/reference/react/ViewTransition) component
instead. See the [migration guide](../../how-to/view-transitions).

```tsx
import { useSubmit } from "react-router";

function SomeComponent() {
  const submit = useSubmit();
  return (
    <Form onChange={(event) => submit(event.currentTarget)} />
  );
}
```

## Signature

```tsx
function useSubmit(): SubmitFunction
```

## Returns

A function that can be called to submit a [`Form`](../components/Form) imperatively.
