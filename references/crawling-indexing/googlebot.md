---
source: "https://developers.google.com/search/docs/crawling-indexing/googlebot"
title: "Googlebot"
last_updated: "2026-02-03 UTC"
fetched_at: "2026-06-19"
---

# Googlebot

> Source: https://developers.google.com/search/docs/crawling-indexing/googlebot
> Last updated: 2026-02-03 UTC
> Fetched: 2026-06-19

<p>
  Googlebot is the generic name for two types of
  <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">web crawlers</a> used by Google Search:
</p>

<ul>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#googlebot-smartphone"><b>Googlebot Smartphone</b></a>:
    a mobile crawler that simulates a user on a mobile device.
  </li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#googlebot-desktop"><b>Googlebot Desktop</b></a>:
    a desktop crawler that simulates a user on desktop.
  </li>
</ul>

<p>
  You can identify the subtype of Googlebot by looking at the
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers">HTTP <code>user-agent</code> request header</a>
  in the request. However, both crawler types obey the same product token (user agent token) in
  robots.txt, and so you cannot selectively target either Googlebot Smartphone or Googlebot
  Desktop using robots.txt.
</p>

<p>
  For most sites Google Search primarily
  <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing">indexes the mobile version</a>
  of the content. As such the majority of Googlebot crawl requests will be made using the mobile
  crawler, and a minority using the desktop crawler.
</p>

<h2 id="how-googlebot-accesses-your-site">How Googlebot accesses your site</h2>

<p>
  For most sites, Googlebot shouldn't access your site more than once every few seconds on
  average. However, due to delays it's possible that the rate will appear to be slightly higher
  over short periods. If your site is having trouble keeping up with Google's crawling requests, you
  can <a href="https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate">reduce the crawl rate.</a>
</p>

<p>
  When crawling for Google Search, Googlebot crawls the first 2MB of a
  <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">supported file type</a>, and
  the first 64MB of a PDF file. From a rendering perspective, each resource referenced in the HTML
  (such as CSS and JavaScript) is fetched separately, and each resource fetch is bound by the same
  file size limit that applies to other files (except PDF files).<br/>
  Once the cutoff limit is reached, Googlebot stops the fetch and only sends the already downloaded
  part of the file for indexing consideration. The file size limit is applied on the uncompressed
  data.
  Other Google crawlers, for example Googlebot Video and Googlebot Image, may have
  <a href="https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers#file-size-limits">different limits</a>.
</p>

<p>
  When crawling from IP addresses in the US, the timezone of Googlebot is
  <a href="https://g.co/kgs/WSf8oR">Pacific Time</a>.
</p>

<p>
  Other
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#crawl-technical-props">technical properties of Googlebot</a>
  are described in the overview of Google's crawlers.
</p>

<h2 id="blocking-googlebot-from-visiting-your-site">Blocking Googlebot from visiting your site</h2>

<p>
  Googlebot discovers new URLs to crawl primarily from links embedded in previously crawled pages.
  It's almost impossible to keep a site secret by not publishing links to it. For example, as soon
  as someone clicks a link from your "secret" site to another site, your "secret" site URL may
  appear in the referrer tag and can be stored and published by the other site in its referrer log.
</p>

<p>
  If you want to prevent Googlebot from crawling content on your site, you have a
  <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">number of options</a>. Remember
  there's a difference between <i>crawling</i> and <i>indexing</i>; blocking Googlebot from crawling
  a page doesn't prevent the URL of the page from appearing in search results:
</p>

<ul>
<li>
<b>Prevent Googlebot from crawling a page?</b> Use a
    <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt file</a>.
  </li>
<li>
<b>Don't want Google to index a page?</b> Use
    <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code></a>.
  </li>
<li>
<b>Prevent a page from being accessible at all by both crawlers or users?</b> Use
    <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">another method, such as password protection</a>.
  </li>
</ul>

<p>
  Blocking Googlebot affects Google Search (including Discover and all Google Search features), as
  well as other products such as Google Images, Google Video, and Google News.
</p>

<h2 id="verifying-googlebot">Verifying Googlebot</h2>

<p>
  Before you decide to block Googlebot, be aware that the HTTP <code>user-agent</code> request
  header used by Googlebot is often spoofed by other crawlers. It's important to verify that a
  problematic request actually comes from Google. The best way to verify that a request actually
  comes from Googlebot is to
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot#manual">use a reverse DNS lookup</a>
  on the source IP of the request, or to match the source IP against the
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot#use-automatic-solutions">Googlebot IP ranges</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
