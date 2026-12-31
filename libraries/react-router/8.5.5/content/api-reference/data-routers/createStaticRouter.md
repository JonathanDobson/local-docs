# createStaticRouter

_Applies to these modes: data._

## Summary

Create a static [`DataRouter`](https://api.reactrouter.com/v8/interfaces/react-router.DataRouter.html) for server-side rendering

```tsx
export async function handleRequest(request: Request) {
  let { query, dataRoutes } = createStaticHandler(routes);
  let context = await query(request);

  if (context instanceof Response) {
    return context;
  }

  let router = createStaticRouter(dataRoutes, context);
  return new Response(
    ReactDOMServer.renderToString(<StaticRouterProvider ... />),
    { headers: { "Content-Type": "text/html" } }
  );
}
```

## Signature

```tsx
function createStaticRouter(
  routes: RouteObject[],
  context: StaticHandlerContext,
  opts: {},
)
```

## Params

### routes

The route objects to create a static [`DataRouter`](https://api.reactrouter.com/v8/interfaces/react-router.DataRouter.html) for

### context

The [`StaticHandlerContext`](https://api.reactrouter.com/v8/interfaces/react-router.StaticHandlerContext.html) returned from [`StaticHandler`](https://api.reactrouter.com/v8/interfaces/react-router.StaticHandler.html)'s `query`

### opts.future

Future flags for the static [`DataRouter`](https://api.reactrouter.com/v8/interfaces/react-router.DataRouter.html)

### opts.branches

Deprecated optional pre-computed route branches. This option is no longer used because branch caching is done automatically inside the static router.

## Returns

A static [`DataRouter`](https://api.reactrouter.com/v8/interfaces/react-router.DataRouter.html) that can be used to render the provided routes
