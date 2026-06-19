---
source: "https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata"
title: "Use valid HTML to specify page metadata"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Use valid HTML to specify page metadata

> Source: https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      Using valid HTML for page metadata ensures that Google can use the metadata as documented.
      Google tries to understand HTML even when it is invalid or inconsistent with the
      <a href="https://html.spec.whatwg.org/multipage/">HTML standard</a>,
      but errors in the markup can cause problems with how your metadata is used in Google Search.
      The primary element for specifying metadata about a page is the <code>&lt;head&gt;</code>
      element of an HTML document. If you use an invalid element in the <code>&lt;head&gt;</code> element, Google ignores any
      elements that appear after the invalid element.
    </p>

<h2 id="use-valid-elements-in-the-head-element">Use valid elements in the <code>&lt;head&gt;</code> element</h2>

<p>
      The <code>&lt;head&gt;</code> element must only contain the following valid elements (and no other invalid elements), as per
      the HTML standard:
    </p>

<ul>
<li><code>title</code></li>
<li><code>meta</code></li>
<li><code>link</code></li>
<li><code>script</code></li>
<li><code>style</code></li>
<li><code>base</code></li>
<li><code>noscript</code></li>
<li><code>template</code></li>
</ul>

<h2 id="dont-use-invalid-elements-in-the-head-element">Don't use invalid elements in the <code>&lt;head&gt;</code> element</h2>

<p>
      No element other than the aforementioned is permitted by the HTML standard in the
      <code>&lt;head&gt;</code> element. Common elements that appear in the <code>&lt;head&gt;</code> element,
      rendering it invalid are:
    </p>

<ul>
<li><code>iframe</code></li>
<li><code>img</code></li>
</ul>

<p>
      We strongly recommend that you don't use these invalid elements in the
      <code>&lt;head&gt;</code> element, but if you must, place these invalid elements after the ones you
      want Google to see. Once Google detects one of these invalid elements, it assumes the end of
      the <code>&lt;head&gt;</code> element and stops reading any further elements in the
      <code>&lt;head&gt;</code> element.
    </p>

<devsite-hats-survey></devsite-hats-survey>
