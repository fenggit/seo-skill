---
source: "https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages"
title: "How Google crawls locale-adaptive pages"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# How Google crawls locale-adaptive pages

> Source: https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>If your site has <i>locale-adaptive</i> pages (that is, your site returns different content
  based on the perceived country or preferred language of the visitor), Google might not crawl,
  index, or rank all your content for different locales. This is because the default IP
  addresses of the Googlebot crawler appear to be based in the USA. In addition, the crawler
  sends HTTP requests without setting <code>Accept-Language</code> in the request header.</p>

<aside><b>Important</b>: We recommend using separate locale URL
  configurations and annotating them with <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>rel="alternate"</code>
  hreflang annotations</a>.</aside>

<h2 id="geo-distributed-crawling">Geo-distributed crawling</h2>

<p>Googlebot crawls with IP addresses based outside the USA, in addition to the US-based IP addresses.</p>

<p>As we have always recommended, when Googlebot appears to come from a certain country, treat
  it like you would treat any other user from that country. This means that if you block
  USA-based users from accessing your content, but allow visitors from Australia to see it,
  your server should block Googlebot if it appears to be coming from the USA, but allow access
  to Googlebot if it appears to come from Australia.</p>

<h3 id="other-considerations">Other considerations</h3>

<ul>
<li>Googlebot uses the same user agent string for all crawling configurations. Learn more about
    the <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers">user agent strings used
    by Google crawlers</a>.</li>
<li>You can <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">verify Googlebot
    geo-distributed crawls</a> using reverse DNS lookups.</li>
<li>If your site is using the <a href="https://www.rfc-editor.org/rfc/rfc9309.html"><i>robots exclusion protocol</i></a>,
    make sure you apply it consistently
    across locales. This means that <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag">robots <code>meta</code> tags</a>
    and the <a href="https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt">robots.txt file</a> must
    specify the same rules in each locale.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
