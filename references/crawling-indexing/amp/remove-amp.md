---
source: "https://developers.google.com/search/docs/crawling-indexing/amp/remove-amp"
title: "Remove your AMP pages from Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Remove your AMP pages from Google Search

> Source: https://developers.google.com/search/docs/crawling-indexing/amp/remove-amp
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>This page describes how web developers can remove their AMP pages from Google Search.</p>

<aside><b>Key Point:</b> Throughout this page, we
      refer to canonical pages, AMP pages, and non-AMP pages. The canonical page can be either a
      non-AMP version of the page or it can be the AMP page itself. You may have one of two
      possible page setups:
      <ul>
<li><b>Canonical AMP</b>: One version of a page, where the AMP page is the canonical page.</li>
<li><b>Canonical non-AMP</b>: Two versions of a page that includes an AMP page and a canonical non-AMP page.</li>
</ul>
</aside>

<p>There are three options for removing AMP content:</p>

<ul>
<li><a href="https://developers.google.com#remove-all-content">Quickly remove all versions of a page</a>, including the AMP and canonical non-AMP pages</li>
<li><a href="https://developers.google.com#remove-only-amp">Remove only the AMP page</a> that is paired with a canonical non-AMP page, while keeping the canonical non-AMP page live</li>
<li><a href="https://developers.google.com#remove-amp-with-cms">Remove AMP content with a CMS</a> (with options to remove all versions of a page, or only the AMP version)</li>
</ul>

<h2 id="remove-all-content">Remove all versions of AMP content, including AMP and non-AMP</h2>

<p>This section describes how to remove all versions of AMP content from Google Search, which includes AMP and non-AMP pages.</p>

<aside><b>Caution</b>: This method might display an error message to the user.
      Only use this method to remove your AMP page as quickly as possible from Google Search.</aside>

<p>To remove AMP and non-AMP pages from Google Search, follow these steps:</p>

<ol>
<li>Delete the AMP and non-AMP versions of the page from your server or CMS.</li>
<li>Use the <a href="https://www.google.com/webmasters/tools/removals">Remove
      outdated content</a> tool to request the removal of your page. Enter the URLs
      (web addresses) to your AMP and non-AMP versions of the page that you want to
      remove.</li>
<li><a href="https://developers.google.com/amp/cache/update-cache">Update the
        Google AMP Cache</a> to ensure that your AMP content is removed from the cache.</li>
<li>Verify the removal of your AMP page by searching for your content using
      Google Search. To verify the removal of a large number of AMP pages, use the <a href="https://search.google.com/search-console/amp">AMP status report</a> in Search Console.
        <a href="https://support.google.com/webmasters/answer/7450883">Watch for a
        decreasing trendline on the "indexed AMP pages" graph.</a></li>
</ol>

<p>You can check the status of your request on the <a href="https://www.google.com/webmasters/tools/removals">Remove outdated
content</a> page.
</p>

<aside><b>Note</b>: When you delete your AMP page, there's a delay before the
Googlebot discovers it has been removed. Google Search displays an error to the
      user during this time.</aside>

<h2 id="remove-only-amp">Remove only AMP pages, while preserving the canonical non-AMP pages</h2>

<p>This section describes how to remove only AMP pages from Google Search, while still
      preserving your canonical non-AMP pages.</p>

<p>
<aside><b>Caution</b>: Don't remove AMP content by simply deleting content in
the file. Documents that are empty and missing all markup are considered
invalid. When Google Search recognizes that a document is invalid, Google Search
continues to serve the oldest valid version that's available.</aside>
<p>To remove the AMP version of your page from Google Search (while preserving
the canonical non-AMP page), follow these steps:</p>
<ol>
<li>Remove the <code>rel="amphtml"</code> link from the canonical non-AMP page in the
  source code.</li>
<li>Configure your server to return either an <code>HTTP 301 Moved Permanently</code> or <code>302 Found</code> response for the removed AMP page.</li>
<li>Configure a redirect from the removed AMP page to the canonical non-AMP page.</li>
<li>If you want to remove an AMP page from non-Google platforms in addition to
removing from Google Search, complete these steps:
  <ol>
<li>Remove your AMP page so that it is no longer accessible by configuring your server to send an
   <code>HTTP 404 Not Found</code> for your removed AMP page. This ensures that the Google AMP Cache
   doesn't serve stale content to other platforms.</li>
<li><a href="https://developers.google.com/amp/cache/update-cache">Update the
        Google AMP Cache</a> to ensure that your AMP content is removed from the cache.</li>
<li>Verify the removal of your AMP page by searching for your content in Google Search. To verify
  removal of a large number of AMP pages, use the
  <a href="https://search.google.com/search-console/amp">AMP status report</a> in Search Console.
  <a href="https://support.google.com/webmasters/answer/7450883">Watch for a decreasing trendline on
    the "indexed AMP pages" graph.</a></li>
<li>If you want to keep permalinks active, configure your server to send
an <code>HTTP 301 Redirect</code> for your removed AMP page to your canonical non-AMP
page.</li>
</ol>
</li>
</ol>
<h2 id="remove-amp-with-cms">Remove AMP and non-AMP pages with a CMS</h2>
<p>Generally, CMS providers publish AMP and non-AMP pages at the same time. To
remove a single page, unpublish or delete the page, which removes both the AMP
and non-AMP versions of that page.</p>
<h3 id="delete-single-page">Delete a single page</h3>
<p>To delete a page and stop publishing it in both its AMP and non-AMP forms, use
the CMS interface. Check your CMS provider's help page for details on how to
stop serving AMP:</p>
<ul>
<li><a href="https://en.support.wordpress.com/google-amp-accelerated-mobile-pages/">WordPress.com
help</a></li>
<li><a href="https://cgit.drupalcode.org/amp/tree/README.md?h=8.x-1.x">Drupal
help</a></li>
<li><a href="https://support.squarespace.com/hc/en-us/articles/223766868-Using-AMP-with-Squarespace">SquareSpace
help</a></li>
</ul>
<h3 id="remove-all-amp-pages">Remove all AMP pages</h3>
<p>
  Another option is to disable AMP from your CMS.</p>
<aside><b>Warning</b>: This option removes all AMP pages from your site.</aside>
<p>To disable AMP, check your CMS provider's help page or contact your CMS provider. If your site is
  hosted on a CMS domain, the CMS can redirect users to the canonical non-AMP page after AMP
is disabled. If the redirect doesn't occur, contact your CMS provider for assistance.
</p>
<devsite-hats-survey></devsite-hats-survey>
</p>
