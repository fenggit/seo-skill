---
source: "https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading"
title: "Fix lazy-loaded content"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Fix lazy-loaded content

> Source: https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
Deferring loading of non-critical or non-visible content, also commonly known as "lazy-loading", is a common performance and UX best practice. For more information, see <a href="https://web.dev/fast#lazy-load-images-and-video">web.dev's resources on lazy-loading images and video</a>.
However, if not implemented correctly, this technique can inadvertently hide content from Google. This document explains how to make sure Google can crawl and index lazy-loaded content.
</p>

<h2 id="load-visible">Load content when it's visible in the viewport</h2>

<p>To ensure that Google sees all content on your page, make sure that your lazy-loading implementation loads all relevant content whenever it is visible in the viewport. Here are a few methods to implement lazy-loading:</p>

<ul>
<li><a href="https://web.dev/articles/browser-level-image-lazy-loading">Browser built-in lazy-loading</a> for images and iframes</li>
<li><a href="https://web.dev/articles/intersectionobserver">IntersectionObserver API</a> and <a href="https://github.com/GoogleChromeLabs/intersection-observer">a polyfill</a></li>
<li>A JavaScript library that supports loading data when it enters the viewport</li>
</ul>

<p>The methods mentioned don't rely on user actions, such as scrolling or clicking, to load content, which is important as Google Search does not interact with your page.</p>

<p>Don't add lazy-loading to content that is likely to be immediately visible when a user opens a page. That might cause content to take longer to load and show up in the browser, which will be very noticeable to the user.</p>

<p>Make sure to <a href="https://developers.google.com#test">test your implementation</a>.</p>

<h2 id="paginated-infinite-scroll">Support paginated loading for infinite scroll</h2>

<p>
  At a high level, infinite scroll is a technique that loads more content, more distinct pages,
  as the user scrolls down a long page. This could be one long article that's split into multiple
  chunks, or a collection of items that's similarly split into chunks. To implement infinite scroll
  in an indexable way, make sure your website supports paginated loading of these chunks by doing
  the following:
</p>

<ul>
<li>Give each chunk its own persistent, unique URL.</li>
<li>Ensure that the content shown on each URL remains the same every time it's loaded in a browser.
    One way this can be done is to use absolute page numbers in the URL, for example by using
    <code>?page=12</code> as a query parameter.</li>
<li>Avoid using relative elements like <code>?date=yesterday</code> in these URLs.
    This allows search engines and users to consistently find the same content under a given URL,
    making it easier for search engines to properly index the content, and allowing users to share
    and reengage with that part of your content.</li>
<li>Link sequentially to the individual URLs so that search engines can discover the URLs in a
    paginated set. Find out more about
    <a href="https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading#best-practices-when-implementing-pagination">best
      practices when implementing pagination</a>.</li>
<li>When a new page chunk is loaded in response to the user scrolling, and it becomes the
    primary visible element for the user, update the displayed URL using the
    <a href="https://developer.mozilla.org/en-US/docs/Web/API/History_API">History API</a>.
    This allows the user to refresh, share, and link to the current URL displayed in the browser.</li>
</ul>

<h2 id="test">Test</h2>

<p>
  After you set up your implementation, make sure it works correctly.
  You can use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a> in Search Console to see if all content was loaded.
  Check the rendered HTML to make sure your content is in the rendered HTML by looking for it in URL Inspection Tool. If your image or video URLs appear in the <code>src</code> attribute on the <code>&lt;img&gt;</code> or <code>&lt;video&gt;</code> elements in the rendered HTML, your setup works correctly.
</p>

<devsite-hats-survey></devsite-hats-survey>
