---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps"
title: "Manage your sitemaps with a sitemap index file"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Manage your sitemaps with a sitemap index file

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  If you have a sitemap that exceeds the
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">size limits</a>,
  you'll need to split up your large sitemap into multiple sitemaps such that each new sitemap
  is below the size limit. Once you've split up your sitemap, you can use a sitemap index file
  as a way to submit many sitemaps at once.
</p>

<h2 id="sitemap-index-best-practices">Sitemap index best practices</h2>

<p>
  The XML format of a sitemap index file is very
  similar to the XML format of a sitemap file, and it's defined by the
  <a href="https://www.sitemaps.org/protocol.html#index">Sitemap Protocol</a>.
  This means that all the sitemap requirements apply to sitemap index files also.
</p>

<p>
  The referenced sitemaps must be hosted on the same site as your sitemap index file. This
  requirement is waived if you set up
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#cross-submit">cross-site submission</a>.
</p>

<p>
  Sitemaps that are referenced in the sitemap index file must be in the same
  directory as the sitemap index file, or lower in the site hierarchy. For example, if the
  sitemap index file is at <code>https://example.com/public/sitemap_index.xml</code>, it can
  only contain sitemaps that are in the same or deeper directory, like
  <code>https://example.com/public/shared/...</code>.
</p>

<p>
  You can submit up to 500 sitemap index files for each site in your Search Console account.
</p>

<h2 id="example-sitemap-index">Example sitemap index</h2>

<p>
  The following example shows a sitemap index in XML format that lists two sitemaps:
</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"&gt;
  &lt;sitemap&gt;
    &lt;loc&gt;https://www.example.com/sitemap1.xml.gz&lt;/loc&gt;
    &lt;lastmod&gt;2024-08-15&lt;/lastmod&gt;
  &lt;/sitemap&gt;
  &lt;sitemap&gt;
    &lt;loc&gt;https://www.example.com/sitemap2.xml.gz&lt;/loc&gt;
    &lt;lastmod&gt;2022-06-05&lt;/lastmod&gt;
  &lt;/sitemap&gt;
&lt;/sitemapindex&gt;</pre></devsite-code>

<h2 id="sitemap-index-reference">Sitemap index reference</h2>

<p>
  The sitemap index tags are defined by the same namespace as generic sitemaps:
  <a href="http://www.sitemaps.org/schemas/sitemap/0.9"><code>http://www.sitemaps.org/schemas/sitemap/0.9</code></a>
</p>

<p>To make sure Google can use your sitemap index, you must use the following required tags:</p>

<table>
<tr><th>Required tags</th></tr>
<tr>
<td><code>sitemapindex</code></td>
<td>The root tag of the XML tree. It contains all the other tags.</td>
</tr>
<tr>
<td><code>sitemap</code></td>
<td>
      The parent tag for each sitemap listed in the file. It's the only direct child of the <code>sitemapindex</code>
      tag.
    </td>
</tr>
<tr>
<td><code>loc</code></td>
<td>
      The location (URL) of the sitemap. It's a child of the <code>sitemap</code> tag. A sitemap
      index file may have up to 50,000 <code>loc</code> tags.
    </td>
</tr>
</table>

<p>
  Additionally, the following optional tags may help Google schedule your sitemaps for crawling:
</p>

<table>
<tr><th>Optional tags</th></tr>
<tr>
<td><code>lastmod</code></td>
<td>
      Identifies the time that the corresponding sitemap file was modified. It
      can be a child of a <code>sitemap</code> tag. The value for the <code>lastmod</code> tag must be in
      <a href="https://www.w3.org/TR/NOTE-datetime">W3C Datetime format</a>.
    </td>
</tr>
</table>

<h2 id="troubleshooting">Troubleshooting sitemaps</h2>

<p>
      If you're having trouble with your sitemap, you can investigate the errors with Google Search Console.
      See Search Console's
      <a href="https://support.google.com/webmasters/answer/7451001#errors">sitemaps troubleshooting guide</a>
      for help.
    </p>

<devsite-recommendations>
<h2 id="additional-resources">
    Additional resources
  </h2>
<p>
    Want to learn more? Check out the following resources:
  </p>
<ul>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#addsitemap">Submit your sitemap to Google</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions">Learn how to combine sitemap extensions</a>
</li>
</ul>
</devsite-recommendations>

<devsite-hats-survey></devsite-hats-survey>
