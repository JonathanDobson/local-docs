---
title: Hono
description: Create a Hono application and deploy it to Cloudflare Workers with Workers Assets.
source_url: https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/hono/
last_updated: Apr 23, 2026
---

# Hono

**Start from CLI** - scaffold a full-stack app with a Hono API, React SPA and the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/) for lightning-fast development.

```
npm create cloudflare@latest -- my-hono-app --template=cloudflare/templates/vite-react-template
```

```
yarn create cloudflare my-hono-app --template=cloudflare/templates/vite-react-template
```

```
pnpm create cloudflare@latest my-hono-app --template=cloudflare/templates/vite-react-template
```

---

**Or just deploy** - create a full-stack app using Hono, React and Vite, with CI/CD and previews all set up for you.

[![Deploy to Workers](https://deploy.workers.cloudflare.com/button)](https://dash.cloudflare.com/?to=/:account/workers-and-pages/create/deploy-to-workers&repository=https://github.com/cloudflare/templates/tree/main/vite-react-template)

## What is Hono?

[Hono ↗︎](https://hono.dev/) is an ultra-fast, lightweight framework for building web applications, and works fantastically with Cloudflare Workers. With Workers Assets, you can easily combine a Hono API running on Workers with a SPA to create a full-stack app.

## Creating a full-stack Hono app with a React SPA

1. **Create a new project with the create-cloudflare CLI (C3)**npmyarnpnpm

   ```
   npm create cloudflare@latest -- my-hono-app --template=cloudflare/templates/vite-react-template
   ```

   ```
   yarn create cloudflare my-hono-app --template=cloudflare/templates/vite-react-template
   ```

   ```
   pnpm create cloudflare@latest my-hono-app --template=cloudflare/templates/vite-react-template
   ```

   <details><summary>

   How is this project set up?</summary>

Below is a simplified file tree of the project.
   - my-hono-app
     - src
       - worker/
         - index.ts
       - react-app/
     - index.html
     - vite.config.ts
     - wrangler.jsonc

   <code>wrangler.jsonc</code> is your <a href="https://developers.cloudflare.com/workers/wrangler/configuration/">Wrangler configuration file</a>. In this file:
   - <code>main</code> points to <code>src/worker/index.ts</code>. This is your Hono app, which will run in a Worker.
   - <code>assets.not_found_handling</code> is set to <code>single-page-application</code>, which means that routes that are handled by your SPA do not go to the Worker, and are thus free.
   - If you want to add bindings to resources on Cloudflare's developer platform, you configure them here. Read more about <a href="https://developers.cloudflare.com/workers/runtime-apis/bindings/">bindings</a>.

   <code>vite.config.ts</code> is set up to use the <a href="https://developers.cloudflare.com/workers/vite-plugin/">Cloudflare Vite plugin</a>. This runs your Worker in the Cloudflare Workers runtime, ensuring your local development environment is as close to production as possible.

   <code>src/worker/index.ts</code> is your Hono app, which contains a single endpoint to begin with, <code>/api</code>. At <code>src/react-app/src/App.tsx</code>, your React app calls this endpoint to get a message back and displays this in your SPA.</details>

2. **Develop locally with the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/)**

   After creating your project, run the following command in your project directory to start a local development server.npmyarnpnpm

   ```
   npm run dev
   ```

   ```
   yarn run dev
   ```

   ```
   pnpm run dev
   ```

   <details><summary>

   What's happening in local development?</summary>

This project uses Vite for local development and build, and thus comes with all of Vite's features, including hot module replacement (HMR).

   In addition, <code>vite.config.ts</code> is set up to use the Cloudflare Vite plugin. This runs your application in the Cloudflare Workers runtime, just like in production, and enables access to local emulations of bindings.</details>

3. **Deploy your project**

   Your project can be deployed to a `*.workers.dev` subdomain or a [Custom Domain](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/), from your own machine or from any CI/CD system, including Cloudflare's own [Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/).

   The following command will build and deploy your project. If you are using CI, ensure you update your ["deploy command"](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/#build-settings) configuration appropriately.npmyarnpnpm

   ```
   npm run deploy
   ```

   ```
   yarn run deploy
   ```

   ```
   pnpm run deploy
   ```

---

## Bindings

The [Hono documentation ↗︎](https://hono.dev/docs/getting-started/cloudflare-workers#bindings) provides information on how you can access bindings in your Hono app.

With bindings, your application can be fully integrated with the Cloudflare Developer Platform, giving you access to compute, storage, AI and more.

### [Bindings](https://developers.cloudflare.com/workers/runtime-apis/bindings/)

Access to compute, storage, AI and more.
