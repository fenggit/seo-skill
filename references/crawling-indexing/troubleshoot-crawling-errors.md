---
source: "https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors"
title: "Troubleshoot Google Search crawling errors"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Troubleshoot Google Search crawling errors

> Source: https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>Here are the key steps to troubleshooting and fixing Google Search crawling issues for your site:</p>

<ol>
<li><a href="https://developers.google.com#availability_issues">See if Googlebot is encountering availability issues on your
    site</a>.</li>
<li><a href="https://developers.google.com#not_crawled_should_be">See whether you have pages that aren't being crawled, but
    should be</a>.</li>
<li><a href="https://developers.google.com#updates">See whether any parts of your site need to be crawled more quickly than
    they already are.</a></li>
<li><a href="https://developers.google.com#improve_crawl_efficiency">Improve your site's crawl efficiency.</a></li>
<li><a href="https://developers.google.com#emergencies">Handle overcrawling of your site</a>.</li>
</ol>

<h2 id="availability_issues">See if Googlebot is encountering availability issues on your site</h2>

<p>Improving your site availability won't necessarily increase your crawl budget; Google
  determines the best crawl rate based on the crawl demand, as described previously. However,
  availability issues do prevent Google from crawling your site as much as it might want to.</p>

<p><b>Diagnosing:</b></p>

<p>
  Use the <a href="https://support.google.com/webmasters/answer/9679690">Crawl Stats report</a>
  to see Googlebot's crawling history for your site. The report shows when Google encountered
  availability issues on your site. If availability errors or warnings are reported for your site,
  look for instances in the <b>Host availability</b> graphs where Googlebot requests exceeded the
  red limit line, click into the graph to see which URLs were failing, and try to correlate
  those with issues on your site.
</p>

<p>
  Additionally, you can also use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
  to test a few URLs on your site. If the tool returns
  <a href="https://support.google.com/webmasters/answer/9012289#live_indexable&amp;zippy=%2Cadditional-response-data%2Curl-status-live-test%2Csite-wide-availability-issues%2Cavailability-live-test"><b>Hostload exceeded</b></a>
  warnings, that means that Googlebot can't crawl as many URLs from your site as it discovered.
</p>

<p><b>Treating:</b></p>

<ul>
<li>Read the <a href="https://support.google.com/webmasters/answer/9679690">documentation
  for the Crawl Stats report</a> to learn how to find and handle some availability issues.</li>
<li><b>Block pages from crawling if you don't want them to be crawled.</b> (See <i><a href="https://developers.google.com/crawling/docs/crawl-budget#manage_inventory">manage
  your inventory</a></i>)</li>
<li><b>Increase page loading and rendering speed.</b> (See <i><a href="https://developers.google.com#improve_crawl_efficiency">Improve
  your site's crawl efficiency</a></i>)</li>
<li><b>Increase your server capacity.</b> If Google consistently seems to be crawling
  your site at its serving capacity limit, but you still have important URLs that aren't being
  crawled or updated as much as they need, having more serving resources might enable Google to
  request more pages on your site. Check your host availability history in the
  <a href="https://support.google.com/webmasters/answer/9679690">Crawl Stats
    report</a> to see if Google's crawl rate seems to be crossing the limit line often. If so,
  increase your serving resources for a month and see whether crawling requests increased during
  that same period.</li>
</ul>

<h2 id="not_crawled_should_be">See if any parts of your site are not crawled, but should be</h2>

<p>Google spends as much time as necessary on your site in order to index all the high-quality,
  user-valuable content that it can find. If you think that Googlebot is missing important
  content, either it doesn't know about the content, the content is blocked from Google, or your
  site availability is throttling Google's access (or Google is trying not to overload your site).</p>

<aside>Remember the difference between <i>crawling</i> and <i>indexing</i>.
  This page is about helping Google <i>crawl</i> your site efficiently, not whether the pages
  found make it into the index.</aside>

<p><b>Diagnosing:</b></p>

<p>Search Console doesn't provide a crawl history for your site that can be filtered by URL or
  path, but you can inspect your site logs to see whether specific URLs have been crawled by
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers">Googlebot</a>. Whether or
  not those crawled URLs have been indexed is another story.</p>

<p>Remember that for most sites, new pages will take several days minimum to be noticed; most
  sites shouldn't expect same-day crawling for URLs, with the exception of time-sensitive sites
  such as news sites.</p>

<p><b>Treating:</b></p>

<p>If you are adding pages to your site and they are not being crawled in a reasonable amount of
  time, either Google doesn't know about them, the content is blocked, your site has reached its
  maximum serving capacity, or you are <a href="https://developers.google.com/crawling/docs/crawl-budget#more-crawl-budget">out of crawl budget</a>.</p>

<ol>
<li>Tell Google about your new pages: update your sitemaps to reflect new URLs.</li>
<li>Examine your robots.txt rules to confirm that you're not accidentally blocking pages.</li>
<li>Review your crawling priorities (a.k.a. use your crawl budget wisely). <a href="https://developers.google.com/crawling/docs/crawl-budget#manage_inventory">Manage
  your inventory</a> and <a href="https://developers.google.com#improve_crawl_efficiency">improve your site's crawling efficiency</a>.</li>
<li><a href="https://developers.google.com#availability_issues">Check that you're not running out of serving capacity</a>.
  Googlebot will scale back its crawling if it detects that your servers are having trouble
  responding to crawl requests.</li>
</ol>

<p>Note that pages might not be shown in search results, even if crawled, if there isn't
  sufficient value or user demand for the content.</p>

<h2 id="updates">See if updates are crawled quickly enough</h2>

<p>If we're missing new or updated pages on your site, perhaps it's because we haven't seen them,
  or haven't noticed that they are updated. Here is how you can help us be aware of page
  updates.</p>

<p>Note that Google strives to check and index pages in a reasonably timely manner. For most
  sites, this is three days or more. Don't expect Google to index pages the same day that you
  publish them unless you are a news site or have other high-value, extremely time-sensitive
  content.</p>

<p><b>Diagnosing:</b></p>

<p>Examine your site logs to see when specific URLs were crawled by <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers">Googlebot</a>.</p>

<p>To learn the indexing date, use the URL Inspection tool or do a search for URLs that
  you updated.</p>

<p><b>Treating:</b></p>

<p><b>Do:</b></p>

<ul>
<li>Use a <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">news sitemap</a> if your site
  has news content.</li>
<li>Use the <code>&lt;lastmod&gt;</code> tag in sitemaps to indicate when an indexed URL has
  been updated.</li>
<li>Use a <a href="https://developers.google.com/search/docs/crawling-indexing/url-structure">crawlable URL structure</a> to help Google find your pages.</li>
<li>Provide standard, <a href="https://developers.google.com/search/docs/crawling-indexing/links-crawlable#crawlable-links">crawlable <code>&lt;a&gt;</code> links</a>
  to help Google find your pages.</li>
<li>If your site uses separate HTML for mobile and desktop versions, provide the same set of links
  on the mobile version as you have on the desktop version. If it's not possible to provide the
  same set of links on the mobile version, ensure that they're included in a
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">sitemap</a> file.
  Google only
  <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing">indexes the
    mobile version</a> of pages, and limiting the links shown there
    can slow down discovery of new pages.</li>
</ul>

<p><b>Avoid:</b></p>

<ul>
<li>Submitting the same, unchanged sitemap multiple times per day.</li>
<li>Expecting that Googlebot will crawl everything in a sitemap, or crawl them immediately.
  Sitemaps are useful suggestions to Googlebot, not absolute requirements.</li>
<li>Including URLs in your sitemaps that <a href="https://developers.google.com#hide_urls">you don't want to appear in Search</a>.
  This can waste your crawl budget on pages that you don't want indexed.</li>
</ul>

<h2 id="improve_crawl_efficiency">Improve your site's crawl efficiency</h2>

<h3 id="increase-your-page-loading-speed">Increase your page loading speed</h3>

<p>
  Google's crawling is limited by bandwidth, time, and availability of Googlebot instances.
  If your server responds to requests quicker, we might be able to crawl more pages on your
  site. That said, Google only wants to crawl high quality content, so just making low
  quality pages faster won't encourage Googlebot to crawl more of your site; conversely, if we
  think that we're missing high-quality content on your site, we'll probably increase your
  budget to crawl that content.
</p>

<p>Here's how you can optimize your pages and resources for crawling:</p>

<ul>
<li>Prevent large but unimportant resources from being loaded by Googlebot using robots.txt.
  Be sure to block only non-critical resources—that is, resources that aren't important to
  understanding the meaning of the page (such as decorative images).</li>
<li>Make sure that your pages are fast to load.</li>
<li>Watch out for long redirect chains, which have a negative effect on crawling.</li>
<li>Both the time to respond to server requests, as well as the time needed to render pages,
  matters, including load and run time for embedded resources such as images and scripts. Be
  aware of large or slow resources required for indexing.</li>
</ul>

<h3 id="if-modified-since">Specify content changes with HTTP status codes</h3>

<p>
  Google generally supports the
  <a href="https://developer.mozilla.org/docs/Web/HTTP/Headers/If-Modified-Since"><code>If-Modified-Since</code> and <code>If-None-Match</code> HTTP request headers</a>
  for crawling. Google's crawlers don't send the headers with all crawl attempts; it depends on
  the use case of the request (for example,
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#adsbot">AdsBot</a> is more
  likely to set the <code>If-Modified-Since</code> and <code>If-None-Match</code> HTTP request
  headers). If our crawlers send the <code>If-Modified-Since</code> header, the header's value
  is the <a href="https://www.rfc-editor.org/rfc/rfc9110#name-if-modified-since">date and time</a>
  the content was last crawled. Based on that value, the server may choose to return a
  <code>304 (Not Modified)</code> HTTP status code with no response body, in which case Google
  will reuse the content version it crawled the last time. If the content is newer than the date
  specified by the crawler in the <code>If-Modified-Since</code> header, the server can return a
  <code>200 (OK)</code> HTTP status code with the response body.
</p>

<p>
  Independently of the request headers, you can send a <code>304 (Not Modified)</code> HTTP
  status code and no response body for any Googlebot request if the content hasn't changed since
  Googlebot last visited the URL. This will save your server processing time and resources,
  which may indirectly improve crawl efficiency.
</p>

<h2 id="hide_urls">Hide URLs that you don't want in search results</h2>

<p>
  Wasting server resources on unnecessary pages can reduce crawl activity from pages that are
  important to you, which may cause a significant delay in discovering great new or updated
  content on a site.
</p>

<aside>
  Blocking or hiding already crawled pages from recrawls won't shift your crawl budget to
  another part of your site unless Google is already hitting your site's serving limits.
</aside>

<p>
  Exposing many URLs on your site that you don't want crawled by Search can negatively affect a
  site's crawling and indexing. Typically these URLs fall into the following categories:
</p>

<ul>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation">Faceted navigation</a>
  and <a href="https://developers.google.com/search/blog/2007/09/google-duplicate-content-caused-by-url">session identifiers</a>:
  Faceted navigation is typically duplicate content from the site; session identifiers and
  other URL parameters that simply sort or filter the page don't provide new content. Learn how to
  <a href="https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation">manage crawling of faceted navigation pages</a>.
</li>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">Duplicate content</a>:
  Help Google identify duplicate content to avoid unnecessary crawling.</li>
<li><a href="https://developers.google.com#soft-404-errors"><code>soft 404</code> pages</a>: Return a <code>404</code>
  code when a page no longer exists.</li>
<li><a href="https://developers.google.com/search/docs/monitor-debug/security/what-is-hacked">Hacked pages</a>: Be sure to check
  the <a href="https://search.google.com/search-console/security-issues">Security
  Issues report</a> and fix or remove any hacked pages you find.</li>
<li><a href="https://developers.google.com/search/blog/2008/08/to-infinity-and-beyond-no">Infinite spaces</a> and proxies:
  Block these from crawling with robots.txt.</li>
<li><a href="https://developers.google.com/search/docs/essentials/spam-policies">Low quality and spam content</a>:
  Good to avoid, obviously.</li>
<li>Shopping cart pages, infinite scrolling pages, and pages that perform an action (such as
  "sign up" or "buy now" pages).</li>
</ul>

<p><b>Do:</b></p>

<ul>
<li>Use robots.txt if you don't want Google to crawl a resource or page at all.</li>
<li>If a common resource is reused on multiple pages (such as a shared image or JavaScript
  file), reference the resource from the same URL in each page, so that Google can cache and
  reuse the same resource without needing to request the same resource multiple times.</li>
</ul>

<p><b>Avoid:</b></p>

<ul>
<li>Don't add or remove pages or directories from robots.txt regularly as a way of reallocating
  crawl budget for your site. Use robots.txt only for pages or resources that
  you don't want to appear on Google for the long run.</li>
<li>Don't rotate sitemaps or use other temporary hiding mechanisms to reallocate budget.</li>
</ul>

<h3 id="soft-404-errors"><code>soft 404</code> errors</h3>

<p>
  A <code>soft 404</code> error is when a URL that returns a page telling the user that the page does
  not exist <b>and also a
  <a href="https://en.wikipedia.org/wiki/List_of_HTTP_status_codes#2xx_Success"><code>200 (success)</code></a>
  status code</b>. In some cases, it might be a page with no main content or empty page.
</p>

<p>
  Such pages may be generated for various reasons by your website's web server or content
  management system, or the user's browser. For example:
</p>

<ul>
<li>A missing server-side include file.</li>
<li>A broken connection to the database.</li>
<li>An empty internal search result page.</li>
<li>An unloaded or otherwise missing JavaScript file.</li>
</ul>

<p>
  It's a bad user experience to return a <code>200 (success)</code> status code, but then
  display or suggest an error message or some kind of error on the page. Users may think the
  page is a live working page, but then are presented with some kind of error. Such pages are
  excluded from Search.
</p>

<p>
  When Google's algorithms detect that the page is actually an error page based on its content,
  Search Console will show a <code>soft 404</code> error in the site's
  <a href="https://support.google.com/webmasters/answer/7440203">Page Indexing report</a>.
</p>

<h4 id="fix-soft-404-errors">Fix <code>soft 404</code> errors</h4>

<p>
  Depending on the state of the page and the outcome you want, you can solve <code>soft 404</code>
  errors in multiple ways:
</p>

<ul>
<li><a href="https://developers.google.com#pagegone">The page and content are no longer available.</a></li>
<li><a href="https://developers.google.com#pagemoved">The page or content is now somewhere else.</a></li>
<li><a href="https://developers.google.com#pageother">The page and content still exist.</a></li>
</ul>

<p>
  Try to determine which solution would be the best for your users.
</p>

<h5 id="pagegone">The page and content are no longer available</h5>

<p>
  If you removed the page and there's no replacement page on your site with similar content,
  return a
  <a href="https://en.wikipedia.org/wiki/List_of_HTTP_status_codes#4xx_Client_errors"><code>404 (not found)</code> or <code>410 (gone)</code></a>
  response (status) code for the page. These status codes indicate to search engines that the
  page doesn't exist and you don't want search engines to index the page.
</p>

<p>
  If you have access to your server's configuration files, you can make these error pages useful
  to users by customizing them. A good custom <code>404</code> page helps people find the
  information they're looking for, and also provides other helpful content that encourages
  people to explore your site further. Here are some tips for designing a useful custom
  <code>404</code> page:
</p>

<ul>
<li>
    Tell visitors clearly that the page they're looking for can't be found. Use language that is
    friendly and inviting.</li>
<li>
    Make sure your <code>404</code> page has the same look and feel (including navigation) as
    the rest of your site.</li>
<li>
    Consider adding links to your most popular articles or posts, as well as a link to your
    site's home page.</li>
<li>Think about providing a way for users to report a broken link.</li>
</ul>

<p>
  Custom <code>404</code> pages are created solely for users. Since these pages are useless from
  a search engine's perspective, make sure the server returns a <code>404</code> HTTP status
  code to prevent having the pages indexed.
</p>

<h5 id="pagemoved">The page or content is now somewhere else</h5>

<p>
  If your page has moved or has a clear replacement on your site, return a
  <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects"><code>301 (permanent redirect)</code></a>
  to redirect the user. This won't interrupt their browsing experience and it's also a great
  way to tell search engines about the new location of the page. Use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
  to verify whether your URL is actually returning the correct code.
</p>

<h5 id="pageother">The page and content still exist</h5>

<p>
  If an otherwise good page was flagged with a <code>soft 404</code> error, it's likely it
  didn't load properly for Googlebot, it was missing critical resources, or it displayed a
  prominent error message during rendering. Use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
  to examine the rendered content and the returned HTTP code. If the rendered page is blank,
  nearly blank, or the content has an error message, it could be that your page references many
  resources that can't be loaded (images, scripts, and other non-textual elements), which can be
  interpreted as a <code>soft 404</code>.
  Reasons that resources can't be loaded include blocked resources (blocked by
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a>), having too many
  resources on a page, various server errors, or slow loading or very large resources.
</p>

<h2 id="emergencies">Handle overcrawling of your site (emergencies)</h2>

<p>Googlebot has algorithms to prevent it from overwhelming your site with crawl requests.
  However, if you find that Googlebot is overwhelming your site, there are a few things you can
  do.</p>

<p><b>Diagnosing</b>:</p>

<p>Monitor your server for excessive Googlebot requests to your site.</p>

<p><b>Treating</b>:</p>

<p>In an emergency, we recommend the following steps to slow down an overwhelming crawl from
  Googlebot:</p>

<ol>
<li>Return <code>503</code> or <code>429</code> HTTP response status codes <i>temporarily</i> for Googlebot requests when your
  server is overloaded. Googlebot will retry these URLs for about 2 days. Note that returning
  "no availability" codes for more than a few days will cause Google to permanently slow or
  stop crawling URLs on your site, so follow the additional next steps.</li>
<li>
  When the crawl rate goes down, stop returning <code>503</code> or <code>429</code> HTTP
  response status codes for crawl requests; returning <code>503</code> or <code>429</code> for
  more than 2 days will cause Google to drop those URLs from the index.
</li>
<li>Monitor your crawling and your host capacity over time.</li>
<li>
  If the problematic crawler is one of the
  <a href="https://developers.google.com/search/docs/crawling-indexing/google-special-case-crawlers#adsbot-mobile-web">AdsBot crawlers</a>,
  the problem is likely that you have created
  <a href="https://support.google.com/google-ads/answer/2497706">Dynamic Search Ad targets</a>
  for your site that Google is trying to crawl. This crawl will reoccur every 3 weeks. If you don't
  have the server capacity to handle these crawls, either limit your ad targets or get increased
  serving capacity.
</li>
</ol>

<devsite-hats-survey></devsite-hats-survey>
