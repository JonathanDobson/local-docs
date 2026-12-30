---
title: HTML cheatsheet for syntax and common tasks
short-title: Cheatsheet
slug: Web/HTML/Guides/Cheatsheet
page-type: guide
sidebar: htmlsidebar
---

While using HTML it can be very handy to have an easy way to remember how to use HTML tags properly and how to apply them. MDN provides you with extended [HTML reference documentation](/en-US/docs/Web/HTML/Reference/Elements) as well as a deep instructional [set of HTML guides](/en-US/docs/Learn_web_development/Core/Structuring_content). However, in many cases we just need some quick hints as we go. That's the whole purpose of the cheat sheet, to give you some quick accurate ready to use code snippets for common usages.

> [!NOTE]
> HTML tags must be used for their semantic value, not their appearance. It's always possible to totally change the look and feel of a given tag using CSS so, when using HTML, take the time to focus on the meaning rather than the appearance.

## Inline elements

An "element" is a single part of a webpage. Some elements are large and hold smaller elements like containers. Some elements are small and are "nested" inside larger ones. By default, "inline elements" appear next to one another in a webpage. They take up only as much width as they need in a page and fit together horizontally like words in a sentence or books shelved side-by-side in a row. All inline elements can be placed within the `<body>` element.

<table class="standard-table">
  <caption>Inline elements: usage and examples</caption>
  <thead>
    <tr>
      <th scope="col">Usage</th>
      <th scope="col">Element</th>
      <th scope="col">Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>A link</td>
      <td>`<a>`</td>
      <td id="a-example">
        <pre class="brush: html">
&#x3C;a href="https://example.org">
A link to example.org&#x3C;/a>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>An image</td>
      <td>`<img>`</td>
      <td id="img-example">
        <pre class="brush: html">&#x3C;img src="beast.png" width="50" /></pre>
      </td>
    </tr>
    <tr>
      <td>An inline container</td>
      <td>`<span>`</td>
      <td id="span-example">
        <pre class="brush: html">
Used to group elements: for example,
to &#x3C;span style="color:blue">style
them&#x3C;/span>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Emphasize text</td>
      <td>`<em>`</td>
      <td id="em-example">
        <pre class="brush: html">&#x3C;em>I'm posh&#x3C;/em>.</pre>
      </td>
    </tr>
    <tr>
      <td>Italic text</td>
      <td>`<i>`</td>
      <td id="i-example">
        <pre class="brush: html">
Mark a phrase in &#x3C;i>italics&#x3C;/i>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Bold text</td>
      <td>`<b>`</td>
      <td id="b-example">
        <pre class="brush: html">Bold &#x3C;b>a word or phrase&#x3C;/b>.</pre>
      </td>
    </tr>
    <tr>
      <td>Important text</td>
      <td>`<strong>`</td>
      <td id="strong-example">
        <pre class="brush: html">&#x3C;strong>I'm important!&#x3C;/strong></pre>
      </td>
    </tr>
    <tr>
      <td>Highlight text</td>
      <td>`<mark>`</td>
      <td id="mark-example">
        <pre class="brush: html">&#x3C;mark>Notice me!&#x3C;/mark></pre>
      </td>
    </tr>
    <tr>
      <td>Strikethrough text</td>
      <td>`<s>`</td>
      <td id="s-example">
        <pre class="brush: html">&#x3C;s>I'm irrelevant.&#x3C;/s></pre>
      </td>
    </tr>
    <tr>
      <td>Subscript</td>
      <td>`<sub>`</td>
      <td id="sub-example">
        <pre class="brush: html">H&#x3C;sub>2&#x3C;/sub>O</pre>
      </td>
    </tr>
    <tr>
      <td>Small text</td>
      <td>`<small>`</td>
      <td id="small-example">
        <pre class="brush: html">
Used to represent the &#x3C;small>small
print &#x3C;/small>of a document.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Address</td>
      <td>`<address>`</td>
      <td id="address-example">
        <pre class="brush: html">
&#x3C;address>Main street 67&#x3C;/address></pre
        >
      </td>
    </tr>
    <tr>
      <td>Textual citation</td>
      <td>`<cite>`</td>
      <td id="cite-example">
        <pre class="brush: html">
For more monsters,
see &#x3C;cite>The Monster Book of Monsters&#x3C;/cite>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Superscript</td>
      <td>`<sup>`</td>
      <td id="sup-example">
        <pre class="brush: html">x&#x3C;sup>2&#x3C;/sup></pre>
      </td>
    </tr>
    <tr>
      <td>Inline quotation</td>
      <td>`<q>`</td>
      <td id="q-example">
        <pre class="brush: html">&#x3C;q>Me?&#x3C;/q>, she said.</pre>
      </td>
    </tr>
    <tr>
      <td>A line break</td>
      <td>`<br>`</td>
      <td id="br-example">
        <pre class="brush: html">Line 1&#x3C;br />Line 2</pre>
      </td>
    </tr>
    <tr>
      <td>A possible line break</td>
      <td>`<wbr>`</td>
      <td id="wbr-example">
        <pre class="brush: html">
&#x3C;div style="width: 200px">
  Llanfair&#x3C;wbr />pwllgwyngyll&#x3C;wbr />gogerychwyrndrobwllllantysiliogogogoch.
&#x3C;/div></pre
        >
      </td>
    </tr>
    <tr>
      <td>Date</td>
      <td>`<time>`</td>
      <td id="time-example">
        <pre class="brush: html">
Used to format the date. For example:
&#x3C;time datetime="2020-05-24">
published on 23-05-2020&#x3C;/time>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Code format</td>
      <td>`<code>`</td>
      <td id="code-example">
        <pre class="brush: html">
This text is in normal format,
but &#x3C;code>this text is in code
format&#x3C;/code>.</pre
        >
      </td>
    </tr>
    <tr>
      <td>Audio</td>
      <td>`<audio>`</td>
      <td id="audio-example">
        <pre class="brush: html">
&#x3C;audio controls>
  &#x3C;source src="/shared-assets/audio/t-rex-roar.mp3" type="audio/mpeg" />
&#x3C;/audio>
        </pre>
      </td>
    </tr>
    <tr>
      <td>Video</td>
      <td>`<video>`</td>
      <td id="video-example">
        <pre class="brush: html">
&#x3C;video controls width="250"
  src="/shared-assets/videos/flower.webm" >
  &#x3C;a href="/shared-assets/videos/flower.webm">Download WebM video&#x3C;/a>
&#x3C;/video></pre
        >
      </td>
    </tr>
  </tbody>
</table>

## Block elements

"Block elements," on the other hand, take up the entire width of a webpage. They also take up a full line of a webpage; they do not fit together side-by-side. Instead, they stack like paragraphs in an essay or toy blocks in a tower.

> [!NOTE]
> Because this cheat sheet is limited to a few elements representing specific structures or having special semantics, the [`div`](/en-US/docs/Web/HTML/Reference/Elements/div) element is intentionally not included — because the `div` element doesn't represent anything and doesn't have any special semantics.

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Usage</th>
      <th scope="col">Element</th>
      <th scope="col">Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>A simple paragraph</td>
      <td>`<p>`</td>
      <td id="p-example">
        <pre class="brush: html">
&#x3C;p>I'm a paragraph&#x3C;/p>
&#x3C;p>I'm another paragraph&#x3C;/p></pre
        >
      </td>
    </tr>
    <tr>
      <td>An extended quotation</td>
      <td>`<blockquote>`</td>
      <td id="blockquote-example">
        <pre class="brush: html">
They said:
&#x3C;blockquote>The blockquote element indicates
an extended quotation.&#x3C;/blockquote></pre
        >
      </td>
    </tr>
    <tr>
      <td>Additional information</td>
      <td>`<details>`</td>
      <td id="details-example">
        <pre class="brush: html">
&#x3C;details>
  &#x3C;summary>HTML Cheat Sheet&#x3C;/summary>
  &#x3C;p>Inline elements&#x3C;/p>
  &#x3C;p>Block elements&#x3C;/p>
&#x3C;/details></pre
        >
      </td>
    </tr>
    <tr>
      <td>An unordered list</td>
      <td>`<ul>`</td>
      <td id="ul-example">
        <pre class="brush: html">&#x3C;ul>
  &#x3C;li>I'm an item&#x3C;/li>
  &#x3C;li>I'm another item&#x3C;/li>
&#x3C;/ul></pre>
      </td>
    </tr>
    <tr>
      <td>An ordered list</td>
      <td>`<ol>`</td>
      <td id="ol-example">
        <pre class="brush: html">&#x3C;ol>
  &#x3C;li>I'm the first item&#x3C;/li>
  &#x3C;li>I'm the second item&#x3C;/li>
&#x3C;/ol></pre>
      </td>
    </tr>
    <tr>
      <td>A definition list</td>
      <td>`<dl>`</td>
      <td id="dl-example">
        <pre class="brush: html">&#x3C;dl>
  &#x3C;dt>A Term&#x3C;/dt>
  &#x3C;dd>Definition of a term&#x3C;/dd>
  &#x3C;dt>Another Term&#x3C;/dt>
  &#x3C;dd>Definition of another term&#x3C;/dd>
&#x3C;/dl></pre>
      </td>
    </tr>
    <tr>
      <td>A horizontal rule</td>
      <td>`<hr>`</td>
      <td id="hr-example">
        <pre class="brush: html">before&#x3C;hr />after</pre>
      </td>
    </tr>
    <tr>
      <td>Text Heading</td>
      <td>
        `<h1>-<h6>`
      </td>
      <td id="h1-h6-example">
        <pre class="brush: html">
&#x3C;h1> This is Heading 1 &#x3C;/h1>
&#x3C;h2> This is Heading 2 &#x3C;/h2>
&#x3C;h3> This is Heading 3 &#x3C;/h3>
&#x3C;h4> This is Heading 4 &#x3C;/h4>
&#x3C;h5> This is Heading 5 &#x3C;/h5>
&#x3C;h6> This is Heading 6 &#x3C;/h6></pre
        >
      </td>
    </tr>
  </tbody>
</table>
