---
source: "https://developers.google.com/search/docs/essentials/technical"
title: "Google Search technical requirements"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Google Search technical requirements

> Source: https://developers.google.com/search/docs/essentials/technical
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>
      It costs nothing to get your page in search results, no matter what anyone tries to tell you.
      As long as your page meets the minimum technical requirements, it's eligible to be
      indexed by Google Search:
    </p>

<ol>
<li>Googlebot isn't blocked.</li>
<li>The page works, meaning that Google receives an HTTP <code>200 (success)</code> status code.</li>
<li>The page has indexable content.</li>
</ol>

<aside>Just because a page meets these requirements doesn't
      mean that a page will be indexed; indexing isn't guaranteed.</aside>

<h2 id="googlebot">Googlebot isn't blocked (it can find and access the page)</h2>

<p>
      Google only indexes pages on the web that are accessible to the public and which don't
      block our crawler, <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot">Googlebot</a>,
      from crawling them. If a page is made private, such as requiring a log-in to view it,
      Googlebot will not crawl it. Similarly, if one of the
      <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">several mechanisms</a> are
      used to block Google from indexing, the page will not be indexed.
    </p>

<h3 id="check-if-googlebot-can-find-and-access-your-page">Check if Googlebot can find and access your page</h3>

<p>
      Pages that are blocked by <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a>
      are unlikely to show in Google Search results. To see a list of pages that are inaccessible to
      Google (but that you would like to see in Search results), use both the
      <a href="https://support.google.com/webmasters/answer/7440203">Page Indexing report</a>
      and <a href="https://support.google.com/webmasters/answer/9679690">Crawl Stats report</a>
      in Search Console. Each report may contain different information about your URLs, so it's a good idea to look at both reports.
    </p>

<p>
      To test a specific page, use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.
    </p>

<h2 id="page-works">The page works (it's not an error page)</h2>

<p>
      Google only indexes pages that are served with an
      <a href="https://developers.google.com/crawling/docs/troubleshooting/http-status-codes#2xx-success">HTTP <code>200 (success)</code> status code</a>.
      Client and server error pages aren't indexed. You can check the HTTP status code for a given
      page with the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.
    </p>

<h2 id="indexable-content">The page has indexable content</h2>

<p>
      Once Googlebot can find and access a working page, Google checks the page for indexable
      content. Indexable content means:
    </p>

<ul>
<li>The textual content is in a <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">file type that Google Search supports</a>.</li>
<li>The content doesn't violate our <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies</a>.</li>
</ul>

<aside>
      While blocking Googlebot with a robots.txt file will prevent crawling, a page's URL might still appear
      in search results. To instruct Google not to index a page, use
      <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code></a> and allow Google
      to crawl the URL.
    </aside>

<devsite-hats-survey></devsite-hats-survey>
