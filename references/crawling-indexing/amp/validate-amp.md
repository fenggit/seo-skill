---
source: "https://developers.google.com/search/docs/crawling-indexing/amp/validate-amp"
title: "Validate AMP content for Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Validate AMP content for Google Search

> Source: https://developers.google.com/search/docs/crawling-indexing/amp/validate-amp
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>After you've <a href="https://developers.google.com/search/docs/guides/enhance-amp">created AMP content</a>, here are
  some ways to validate your AMP content for Google Search:</p>

<ul>
<li>Use the <a href="https://search.google.com/test/amp">AMP Test Tool</a> to
ensure that your AMP content is valid for Google Search.</li>
<li>For <a href="https://developers.google.com/search/docs/guides/about-amp">applicable AMP content types</a>, use the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> to verify that your structured data parses properly.</li>
<li>Use the <a href="https://search.google.com/search-console/amp">AMP status report</a>
    to monitor the performance of all AMP pages on your site.</li></ul>

<h2 id="fix-common-amp-errors">Fix common AMP errors</h2>

<p>
If your AMP page doesn't appear in Google Search, try the following steps:
</p>

<aside><b>Note</b>: It may take time for Google to index your AMP content.
  If Google has indexed your content and you need to immediately update the Google AMP Cache to serve
  the latest version
of your content, <a href="https://developers.google.com/amp/cache/update-ping">update the Google AMP
  Cache</a>.</aside>

<ol>
<li><a href="https://www.ampproject.org/docs/guides/discovery">Make your page
discoverable</a> by linking your pages.
  <ul>
<li>Did you add <code>rel="amphtml"</code> to the canonical page?</li>
<li>Did you add <code>rel="amphtml"</code> to other non-AMP pages (for example, mobile)?</li>
<li>Did you add <code>rel="canonical"</code> to the AMP page?</li>
</ul>
</li>
<li>Follow the <a href="https://developers.google.com/search/docs/crawling-indexing/amp">Google Search guidelines for AMP pages</a>.</li>
<li>Make your AMP content accessible to Googlebot:
      <ul>
<li>Edit your site's robots.txt to allow Googlebot to crawl the canonical page, AMP page, and
          links in the structured data (if applicable). </li>
<li>Remove all robots <code>meta</code> tags and <code>X-Robots-Tag</code> HTTP headers from your
canonical and AMP content. For more information, see <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag">Robots <code>meta</code> tag and <code>X-Robots-Tag</code> HTTP header specifications</a>.</li>
</ul></li>
<li>Ensure that your structured data follows the structured data guidelines for
<a href="https://developers.google.com/search/docs/guides/search-gallery">your page and feature type</a>. For more information about structured data
requirements for AMP, see <a href="https://developers.google.com/search/docs/guides/about-amp">About AMP on Google Search</a>.</li>
</ol>

<p>If your AMP page still isn't appearing in Google Search after completing the
 steps, here are some additional reasons:</p>

<ul>
<li>Certain Google Search features might not be available in your country.</li>
<li>Your site might not be indexed yet. For more information about crawling and indexing, see the <a href="https://developers.google.com/search/help/crawling-index-faq">Crawling and indexing FAQ</a>.</li>
</ul>

<h2 id="resources">Resources</h2>

<p>To debug validation and cache errors, see the following <a href="https://www.ampproject.org/">ampproject.org</a> resources:</p>

<ul>
<li><a href="https://www.ampproject.org/docs/reference/validation_errors">AMP validation errors</a></li>
<li><a href="https://www.ampproject.org/docs/guides/validate#how-do-i-fix-validation-errors?">How do I fix validation errors?</a></li>
<li><a href="https://www.ampproject.org/docs/guides/amp-cache-debugging">Debug AMP Cache issues</a></li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
