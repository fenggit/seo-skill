---
source: "https://developers.google.com/search/docs/monitor-debug/search-operators"
title: "Overview of Google search operators"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Overview of Google search operators

> Source: https://developers.google.com/search/docs/monitor-debug/search-operators
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Google Search supports
  <a href="https://support.google.com/websearch/answer/2466433">several search operators</a>
  that you can use to refine or target your searches. The following search operators may also be
  useful for debugging your website.
</p>

<p>
  For example, the <code>site:</code> search operator may be useful to monitor comment spam on
  your website, and the image search <code>imagesize:</code> operator may be helpful to find
  images on your site that are small.
</p>

<aside>
  Because search operators are bound by indexing and retrieval limits, the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection</a>
  tool in Search Console is more reliable for debugging purposes.
</aside>

<p>
  The following table contains the search operators that you can use to inspect different aspects of
  your pages in Search:
</p>

<table>
<thead>
<tr>
<th>Search operators</th>
</tr>
</thead>
<tbody>
<tr>
<td><h2 id="filetype:"><code>filetype:</code></h2></td>
<td>
<p>
            Find search results in a
            <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">specific file type</a>
            as defined by the <code>content-type</code> HTTP header, or file extension.
            For example, you can search for RTF files and URLs ending in <code>.rtf</code> whose
            content contains the term "galway":
          </p>
<devsite-code><pre>filetype:rtf galway</pre></devsite-code>
</td>
</tr>
<tr>
<td><h2 id="imagesize:"><a href="https://developers.google.com/search/docs/monitor-debug/search-operators/image-search#imagesize"><code>imagesize:</code></a></h2></td>
<td>
<p>
            Find pages that contain images of a specific dimension. This search operator only works on Google Images. For example:
          </p>
<devsite-code><pre>imagesize:1200x800</pre></devsite-code>
</td>
</tr>
<tr>
<td><h2 id="site:"><a href="https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site"><code>site:</code></a></h2></td>
<td>
<p>
            Find search results from a particular domain, URL, or URL prefix. For example:
          </p>
<devsite-code><pre>site:https://www.google.com/</pre></devsite-code>
</td>
</tr>
<tr>
<td><h2 id="src:"><a href="https://developers.google.com/search/docs/monitor-debug/search-operators/image-search#src"><code>src:</code></a></h2></td>
<td>
<p>Find pages that reference a particular image URL in the <code>src</code> attribute. This search operator only works on Google Images. For example:</p>
<devsite-code><pre>src:https://www.example.com/images/peanut-butter.png</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<devsite-hats-survey></devsite-hats-survey>
