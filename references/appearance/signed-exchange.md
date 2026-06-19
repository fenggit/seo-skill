---
source: "https://developers.google.com/search/docs/appearance/signed-exchange"
title: "Get started with signed exchanges on Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Get started with signed exchanges on Google Search

> Source: https://developers.google.com/search/docs/appearance/signed-exchange
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
<a href="https://web.dev/articles/signed-exchanges">Signed exchanges</a> (SXG) allow
  Google Search to prefetch your content while preserving the user's privacy. In practice, this
  means that both AMP and non-AMP results shown on Google Search may prefetch a few key
  resources (such as HTML, JavaScript, CSS, images, or fonts) in a privacy-preserving manner,
  if the associated website supports SXG.
</p>

<p>
  When the user ultimately clicks the result, the web page starts rendering much sooner since
  key resources are already available, leading to a better user experience. This could mean a
  lower <a href="https://web.dev/articles/lcp">Largest Contentful Paint (LCP)</a> score
  for your content, which can improve
  <a href="https://developers.google.com/search/docs/appearance/page-experience">page experience</a> overall.
</p>

<h2 id="implement-sxg">Implement SXG</h2>

<p>
  To implement SXG, follow <a href="https://web.dev/articles/signed-exchanges#tooling">web.dev's
  in-depth guide</a>. After implementing, follow
  <a href="https://developer.chrome.com/blog/optimizing-lcp-using-signed-exchanges">Chrome's guide to optimizing LCP using Signed Exchanges</a>.
</p>

<p>
  For AMP pages, follow <a href="https://amp.dev/documentation/guides-and-tutorials/optimize-and-measure/signed-exchange/">amp.dev's in-depth guide</a>.
</p>

<h3 id="additional-requirements-for-google-search">Additional requirements for Google Search</h3>

<p>
  Google uses a cache of SXG to prefetch your content. Google may serve these cached SXG
  multiple times.
</p>

<p>
  To make sure that up-to-date content displays in Google Search, set the SXG expiration values
  appropriately. As a rule of thumb, make sure that the expiration date is less than both of these dates:
</p>

<ul>
<li>The cache expiration determined by your HTTP headers</li>
<li>1 day in the future if the content is JavaScript or inlines JavaScript; otherwise 7 days in the future</li>
</ul>

<p>
  To make sure that content displays properly when served on multiple devices, do the following:
</p>

<ol>
<li>Move personalized content, such as shopping carts, into lazy-loaded elements that are
    outside of the SXG. Alternatively, add the <code>Vary: Cookie</code> signed header;
    SXGs with this header will be shown only to visitors without a cookie for your site.</li>
<li>Build the pages with
    <a href="https://web.dev/articles/responsive-web-design-basics">responsive web design</a>.
    Alternatively, serve desktop and mobile pages on
    <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing#separate-urls">separate URLs</a>, or annotate the
    pages to state that they aren't responsive, using the
    <a href="https://github.com/google/webpackager/blob/main/docs/supported_media.md"><code>supported-media</code> <code>meta</code> tag</a>.
    For example, in the page's <code>&lt;head&gt;</code> element, add the following tag:
    <devsite-code><pre>&lt;meta name=supported-media content="only screen and (max-width: 640px)"&gt;</pre></devsite-code>
</li>
</ol>

<h2 id="monitor-and-debug-sxg">Monitor and debug SXG</h2>

<p>
  For a list of tools that you can use to debug SXG, check out <a href="https://web.dev/articles/signed-exchanges#tooling">web.dev's guide to SXG tools</a>.
</p>

<p>
  In the event that Googlebot can't parse an SXG, it may recrawl the URL without <code>application/signed-exchange;v=b3</code>
  in the <code>Accept</code> header, in order to retrieve the <code>text/html</code> variant. In
  the event of any SXG indexing error, Google Search will link to the original URL, without SXG.
</p>

<p>
  For AMP pages, use the <a href="https://support.google.com/webmasters/answer/7450883">AMP
  status report</a> in Search Console to monitor <a href="https://support.google.com/webmasters/answer/7450883#sgx_warning_list">SXG errors</a>.
</p>

<h2 id="debug-the-google-sxg-cache">Debug the Google SXG cache</h2>

<p>
  To determine whether SXG meets the cache requirements, use the
  <a href="https://chrome.google.com/webstore/detail/sxg-validator/hiijcdgcphjeljafieaejfhodfbpmgoe">SXG Validator Chrome extension</a>.
</p>

<p>
  Alternatively, query the Google SXG cache directly.
  For example, if the SXG URL is <code>https://signed-exchange-testing.dev/sxgs/valid.html</code>, formulate
  the corresponding cache URL:
</p>

<p>
<code>https://signed--exchange--testing-dev.webpkgcache.com/doc/-/s/signed-exchange-testing.dev/sxgs/valid.html</code>
</p>

<p>
  The algorithm for computing the subdomain and the URL path suffix is the
  <a href="https://amp.dev/documentation/guides-and-tutorials/learn/amp-caches-and-cors/amp-cache-urls/">same as for the AMP Cache</a>,
  while the infix string <code>/doc/-/</code> is different.
</p>

<p>
  If the response is a SXG, then this means the response from the origin server meets the
  Google SXG <a href="https://github.com/google/webpackager/blob/main/docs/cache_requirements.md">cache requirements</a>.
  Otherwise, it will include an HTTP header that indicates the reason.
</p>

<ul>
<li>If there is a <code>Warning</code> header, then it indicates an error that prevented the SXG from
    meeting the cache requirements.</li>
<li>If there is a <code>Location</code> header, then it has not yet been fetched by the cache. This is not
    an error in your SXG.</li>
</ul>

<p>
  Regardless of the response, the cache enqueues a request to the original URL for an updated
  copy. There are several factors for when and if this request happens, including how fast
  Googlebot can crawl your site.
</p>

<p>
  Google doesn't cache SXGs for longer than the <code>expires</code> value of the SXG signature
  or the
  <a href="https://datatracker.ietf.org/doc/html/rfc7234#section-4.2.1">freshness
  lifetime</a> of the unsigned headers of the SXG response.
</p>

<p>
  For AMP pages, you can use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
  to debug caching errors.
</p>

<h2 id="stay-informed">Stay informed</h2>

<p>
  Subscribe to the <a href="https://groups.google.com/g/webpackaging-announce">webpackaging-announce</a>
  mailing list to stay up-to-date with the following changes:
</p>

<ul>
<li>Changes to the Google SXG cache that enable new capabilities or deprecate other capabilities.</li>
<li>Major changes to the SXG tools Web Packager, NGINX SXG module, and libsxg.</li>
</ul>

<p>
  If you have questions about SXG on Google Search, visit the
  <a href="https://support.google.com/webmasters/community">Search Central Help Community</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
