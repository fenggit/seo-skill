---
source: "https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering"
title: "Dynamic rendering as a workaround"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Dynamic rendering as a workaround

> Source: https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<aside>
  Dynamic rendering was a workaround and not a long-term solution for problems with JavaScript-generated content in search engines.
  Instead, we recommend that you use <a href="https://web.dev/articles/rendering-on-the-web#server-side">server-side rendering</a>,
  <a href="https://web.dev/articles/rendering-on-the-web#static">static rendering</a>,
  or <a href="https://web.dev/articles/rendering-on-the-web#rehydration">hydration</a> as a solution.
</aside>

<p>
  On some websites, JavaScript loads additional content when the page is open in a browser.
  This is called <a href="https://web.dev/articles/rendering-on-the-web#client-side">client-side rendering</a>. Google Search sees this content along with the content in the HTML of a website. Keep in mind that there are some <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#write-compatible-code">limitations for JavaScript in Google Search</a>
  and some pages may encounter problems with content not showing up in the rendered HTML. Other search engines may choose to ignore JavaScript and won't see JavaScript-generated content.
</p>

<p>
  Dynamic rendering is a workaround for websites where JavaScript-generated content is not available to search engines.
  A dynamic rendering server detects bots that may have problems with JavaScript-generated content and serves a server-rendered version
  without JavaScript to these bots while showing the client-side rendered version of the content to users.
</p>

<p>
  Dynamic rendering is a workaround and not a recommended solution, because it creates additional complexities and resource requirements.
</p>

<h2 id="which-sites">Sites that might use dynamic rendering</h2>

<p>
  Dynamic rendering was a workaround for indexable, public JavaScript-generated content that changes rapidly, or
  content that uses <a href="https://developers.google.com/search/docs/guides/rendering">JavaScript features that aren't supported by the crawlers</a>
  you care about. Not all sites need to use dynamic rendering, and there are better solutions than dynamic rendering as explained in
  <a href="https://web.dev/articles/rendering-on-the-web">an overview of rendering on the web</a>.
</p>

<h2 id="understand">Understand how dynamic rendering works</h2>

<p>
  Dynamic rendering requires your web server to detect crawlers (for example, by checking the
  user agent). When your web server identifies a request from a crawler that does not support JavaScript or the JavaScript features required to render your content,
  this request is routed to a rendering server. Requests from users and crawlers without JavaScript issues are served normally.
  The rendering server responds to requests with a version of the content that's suitable to the crawler, for example, it may serve a static HTML version.
  You can choose to enable the dynamic renderer for all pages or on a per-page basis.
</p>

<img alt="A diagram that shows how dynamic rendering works. The diagram shows the server serving
          initial HTML and JavaScript content directly to the browser. In contrast, the diagram
          shows the server serving initial HTML and JavaScript to a renderer, which converts the
          initial HTML and JavaScript to static HTML. Once the content is converted, the
          renderer serves static HTML to the crawler." src="https://developers.google.com/static/search/docs/images/how-dynamic-rendering-works.png"/>

<h2 id="cloaking">Dynamic rendering is not cloaking</h2>

<p>
  Googlebot generally doesn't consider dynamic rendering as <a href="https://developers.google.com/search/docs/essentials/spam-policies#cloaking">cloaking</a>.
  As long as your dynamic rendering produces similar content, Googlebot won't view dynamic rendering as cloaking.
</p>

<p>
  When you're setting up dynamic rendering, your site may produce error pages. Googlebot doesn't consider these error pages as cloaking and <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#use-meaningful-http-status-codes">treats the error as any other error page</a>.
</p>

<p>
  Using dynamic rendering to serve completely different content to users and crawlers can be considered cloaking.
  For example, a website that serves a page about cats to users and a page about dogs to crawlers is cloaking.
</p>

<devsite-hats-survey></devsite-hats-survey>
