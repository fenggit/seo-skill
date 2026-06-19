---
source: "https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site"
title: "site: search operator"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# site: search operator

> Source: https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      A <code>site:</code> query is a search operator that allows you to request search results from
      the particular domain, URL, or URL prefix specified in the operator. For example:
    </p>

<table>
<thead>
<tr>
<th><code>site:</code> examples</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>site:example.com</code>
</td>
<td>
            Show results only from the <code>example.com</code> domain (<code>www.example.com</code>
            and <code>recipes.example.com</code>).
          </td>
</tr>
<tr>
<td><code>site:https://www.example.com/ramen</code> tsukemen
          </td>
<td>
            Shows results for pages that contain URLs that start with
            <code>https://www.example.com/ramen</code> and are relevant to the term tsukemen.
          </td>
</tr>
</tbody>
</table>

<p>The <code>site:</code> search operator is available on all Google Search properties.</p>

<aside>
      If a URL is indexed in Google, it can show up in search results for <code>site:</code> queries
      that are related to the URL, however it's not guaranteed. If a URL doesn't show in a
      <code>site:</code> query, use the
      <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
      to make sure the URL can be indexed and to submit the URL to indexing. Also, double-check the
      query is correct; <code>site:https://www.example.com</code> doesn't return the same results as
      <code>site:https://example.com/</code>.
    </aside>

<h2 id="uses-for-site-owners">Uses for site owners</h2>

<p>A <code>site:</code> query can help in a few ways with debugging a site. A few examples:</p>

<table>
<thead>
<tr>
<th><code>site:</code> examples</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>site:example.com</code></td>
<td><p>Returns a list of indexed and serving URLs.</p>
<aside>
              The list of URLs returned is not always exhaustive. Bigger sites shouldn't expect to
              see all their URLs in the results. A more specific prefix in the query may yield more
              results than broader prefixes.
            </aside>
</td>
</tr>
<tr>
<td><code>site:https://example.com/recipes/tsukemen.html</code></td>
<td>May help you understand whether a specific URL is indexed and served.</td>
</tr>
<tr>
<td><code>site:example.com viagra casino</code></td>
<td>Helps with identifying and monitoring spam problems on your site.</td>
</tr>
<tr>
<td><code>site:https://example.com/</code> lemon</td>
<td>Shows which URLs on the site can show up for the term "lemon".</td>
</tr>
<tr>
<td><code>site:https://example.com/recipes/tsukemen.html</code> lemon</td>
<td>Shows whether the specific URL is indexed for the term "lemon".</td>
</tr>
</tbody>
</table>

<h2 id="limitations">Limitations</h2>

<p>
      The <code>site:</code> operator was designed primarily for search users and so it has some
      restrictions that site owners might find limiting. Specifically:
    </p>

<ul>
<li>
        The <code>site:</code> operator doesn't necessarily return all the URLs that are indexed
        under the prefix specified in the query. Keep this in mind if you want to use the
        <code>site:</code> operator for tasks like identifying how many URLs are indexed and serving
        under a prefix.
      </li>
<li>
        A <code>site:</code> operator without a query (for example <code>site:example.com</code>)
        doesn't rank the results. It will generally show the shortest URL for the prefix at the top,
        but otherwise the results are relatively random.
      </li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
