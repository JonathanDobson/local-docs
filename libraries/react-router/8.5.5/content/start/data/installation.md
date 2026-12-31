# Installation

_Applies to these modes: data._

## Bootstrap with a Bundler Template

You can start with a React template from Vite and choose "React", otherwise bootstrap your application however you prefer (Parcel, Webpack, etc).

```shellscript
npx create-vite@latest
```

## Install React Router

Next install React Router from npm:

```shellscript
npm i react-router
```

## Create a Router and Render

Create a router and pass it to `RouterProvider`:

```tsx
import React from "react";
import ReactDOM from "react-dom/client";
import { createBrowserRouter } from "react-router";
import { RouterProvider } from "react-router/dom";

const router = createBrowserRouter([
  {
    path: "/",
    element: <div>Hello World</div>,
  },
]);

const root = document.getElementById("root");

ReactDOM.createRoot(root).render(
  <RouterProvider router={router} />,
);
```

> Data Routers should not be held in React state. You should create your router
> once outside of the React tree and pass it to `<RouterProvider>`. You can use
> `patchRoutesOnNavigation` to add additional routes programmatically.

---

Next: [Routing](./routing)
