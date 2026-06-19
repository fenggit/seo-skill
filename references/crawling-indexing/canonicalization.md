---
source: "https://developers.google.com/search/docs/crawling-indexing/canonicalization"
title: "What is canonicalization"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# What is canonicalization

> Source: https://developers.google.com/search/docs/crawling-indexing/canonicalization
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Canonicalization is the process of selecting the representative
  –<strong>canonical</strong>– URL of a piece of content. Consequently, a canonical
  URL is the URL of a page that Google chose as the most representative from a set of duplicate
  pages. Often called deduplication, this process helps Google show only one version of the
  otherwise duplicate content in its search results.
</p>

<p>There are many reasons why a site may have duplicate content:</p>

<ul>
<li>
<b>Region variants</b>: for example, a piece of content for the USA and the
    UK, accessible from different URLs, but essentially the same content in the same
    language
  </li>
<li>
<b>Device variants</b>: for example, a page with both a mobile and a desktop version
  </li>
<li>
<b>Protocol variants</b>: for example, the HTTP and HTTPS versions of a site
  </li>
<li>
<b>Site functions</b>: for example, the results of sorting and filtering functions of a category
     page
  </li>
<li>
<b>Accidental variants</b>: for example, the demo version of the site is accidentally left
    accessible to crawlers
  </li>
</ul>

<p>
  Some duplicate content on a site is normal and it's not a violation of
  <a href="https://developers.google.com/search/docs/essentials/spam-policies">Google's spam policies</a>. However, having the
  same content accessible through many different URLs can be a bad user experience (for example,
  people might wonder which is the right page, and whether there's a difference between the two) and
  it may make it harder for you to track how your <em>content</em> performs in search results.
</p>

<h3 id="canonical-how">How Google indexes and chooses the canonical URL</h3>

<p>
  When <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">Google indexes a page</a>, it
  determines the primary content (or <em>centerpiece</em>) of each page. If Google finds
  multiple pages that seem to be the same or the primary content very similar, it chooses the
  page that, based on the factors (or <em>signals</em>) the indexing process collected, is
  objectively the most complete and useful for search users, and marks it as canonical. The
  canonical page will be crawled most regularly; duplicates are crawled less frequently in
  order to reduce the crawling load on sites.
</p>

<p>
  There are a handful of factors that play a role in canonicalization: whether the page
  is served over HTTP or HTTPS, redirects, presence of the URL in a sitemap, and
  <code>rel="canonical"</code> <code>link</code> annotations. You can
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#define-canonical">indicate your preference to Google</a>
  using these techniques, but Google may choose a different page as canonical than you do,
  for various reasons. That is, indicating a canonical preference is a hint, not a rule.
</p>

<p>
  Different language versions of a single page are considered duplicates only if the primary
  content is in the same language (that is, if only the header, footer, and other non-critical
  text is translated, but the body remains the same, then the pages are considered to be
  duplicates). To learn more about setting up localized sites, see our documentation about
  <a href="https://developers.google.com/search/docs/specialty/international/localized-versions">managing multi-lingual and multi-regional sites</a>.
</p>

<p>
  Google uses the canonical page as the main source to evaluate content and quality. A Google
  Search result usually points to the canonical page, unless one of the duplicates is explicitly
  better suited for a search user. For example, the search result will probably point to the
  mobile page if the user is on a mobile device, even if the desktop page is the canonical.
</p>

<p>
  Read more about
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">how to indicate your preference for the canonical URL, and whether you need to</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
