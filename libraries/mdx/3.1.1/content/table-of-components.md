# Components

A great thing about MDX is that you can write markdown and specify a component
to be used instead of an HTML element. 
The following table lists those HTML elements that can be overwritten,
the needed markdown,
and what the normal JSX equivalent would be.
But, taking the first row for `a` as an example, you can replace that hyperlink
with `<FancyLink>` by doing:

```tsx
import Readme from './readme.md' // Assumes an integration is used to compile MDX -> JS.
import {FancyLink} from './components/fancy-link.js'

<Readme components={{a: FancyLink}} />
```

More information on how to use markdown can be found in [CommonMark][].

## `a`

Markdown syntax:

```mdx
[MDX](https://mdxjs.com "title")
```

Equivalent JSX:

```tsx
<>
  <p><a href="https://mdxjs.com" title="title">MDX</a></p>
</>
```

## `blockquote`

Markdown syntax:

```mdx
> A greater than…
```

Equivalent JSX:

```tsx
<>
  <blockquote>
    <p>A greater than…</p>
  </blockquote>
</>
```

## `br`

Markdown syntax:

```mdx
A backslash\
before a line break…
```

Equivalent JSX:

```tsx
<>
  <p>
    A backslash<br />
    before a line break…
  </p>
</>
```

## `code`

Markdown syntax:

````mdx
Some `backticks` for inline.

```javascript
backtick.fences('for blocks')
```
````

Equivalent JSX:

```tsx
<>
  <p>
    Some <code>backticks</code> for inline.
  </p>
  <pre><code className="language-javascript">backtick.fences('for blocks')
  </code></pre>
</>
```

## `em`

Markdown syntax:

```mdx
Some *asterisks* for emphasis.
```

Equivalent JSX:

```tsx
<>
  <p>Some <em>asterisks</em> for emphasis.</p>
</>
```

## `h1`

Markdown syntax:

```mdx
# One number sign…
```

Equivalent JSX:

```tsx
<>
  <h1>One number sign…</h1>
</>
```

## `h2`

Markdown syntax:

```mdx
## Two number signs…
```

Equivalent JSX:

```tsx
<>
  <h2>Two number signs…</h2>
</>
```

## `h3`

Markdown syntax:

```mdx
### Three number signs…
```

Equivalent JSX:

```tsx
<>
  <h3>Three number signs…</h3>
</>
```

## `h4`

Markdown syntax:

```mdx
#### Four number signs…
```

Equivalent JSX:

```tsx
<>
  <h4>Four number signs…</h4>
</>
```

## `h5`

Markdown syntax:

```mdx
##### Five number signs…
```

Equivalent JSX:

```tsx
<>
  <h5>Five number signs…</h5>
</>
```

## `h6`

Markdown syntax:

```mdx
###### Six number signs…
```

Equivalent JSX:

```tsx
<>
  <h6>Six number signs…</h6>
</>
```

## `hr`

Markdown syntax:

```mdx
Three asterisks for a thematic break:

***
```

Equivalent JSX:

```tsx
<>
  <p>Three asterisks for a thematic break:</p>
  <hr />
</>
```

## `img`

Markdown syntax:

```mdx
![Alt text](/logo.png "title")
```

Equivalent JSX:

```tsx
<>
  <p><img src="/logo.png" alt="Alt text" title="title" /></p>
</>
```

## `li`

Markdown syntax:

```mdx
* asterisks for unordered items

1. decimals and a dot for ordered items
```

Equivalent JSX:

```tsx
<>
  <ul>
    <li>asterisks for unordered items</li>
  </ul>
  <ol>
    <li>decimals and a dot for ordered items</li>
  </ol>
</>
```

## `ol`

Markdown syntax:

```mdx
1. decimals and a dot for ordered
```

Equivalent JSX:

```tsx
<>
  <ol>
    <li>decimals and a dot for ordered</li>
  </ol>
</>
```

## `p`

Markdown syntax:

```mdx
Just some text…
```

Equivalent JSX:

```tsx
<>
  <p>Just some text…</p>
</>
```

## `pre`

Markdown syntax:

````mdx
```javascript
backtick.fences('for blocks')
```
````

Equivalent JSX:

```tsx
<>
  <pre><code className="language-javascript">backtick.fences('for blocks')
  </code></pre>
</>
```

## `strong`

Markdown syntax:

```mdx
Two **asterisks** for strong.
```

Equivalent JSX:

```tsx
<>
  <p>Two <strong>asterisks</strong> for strong.</p>
</>
```

## `ul`

Markdown syntax:

```mdx
* asterisks for unordered
```

Equivalent JSX:

```tsx
<>
  <ul>
    <li>asterisks for unordered</li>
  </ul>
</>
```

The components you can overwrite use their standard HTML names.
Normally, in markdown, those names are: `a`, `blockquote`, `br`, `code`, `em`,
`h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `hr`, `img`, `li`, `ol`, `p`, `pre`,
`strong`, and `ul`.
With [`remark-gfm`][gfm] ([see guide][guide-gfm]), you can also use: `del`,
`input`, `section`, `sup`, `table`, `tbody`, `td`, `th`, `thead`, and `tr`.
Other remark plugins that add support for new constructs and advertise that they
work with rehype, will also work with MDX.

More information on components is available in
[¶ Components in § Using MDX][components].

[commonmark]: https://spec.commonmark.org/current/

[components]: /docs/using-mdx/#components

[gfm]: https://github.com/remarkjs/remark-gfm

[guide-gfm]: /guides/gfm/
