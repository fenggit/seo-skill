---
source: "https://developers.google.com/search/docs/monitor-debug/search-operators/image-search"
title: "Google Images search operators"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Google Images search operators

> Source: https://developers.google.com/search/docs/monitor-debug/search-operators/image-search
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Similarly to web search, Google Images supports dedicated search operators, namely
  <code>src:</code> and <code>imagesize:</code>. These operators only work on Google Images;
  they have no effect on other Google properties.
</p>

<h2 id="src"><code>src:</code> search operator</h2>

<p>
  The <code>src:</code> search operator returns pages that reference the image URL in the <code>src</code> attribute
  that's provided in the operator. For example:
</p>

<devsite-code><pre><strong>src:</strong>https://example.com/media/carrot.jpg</pre></devsite-code>

<p>
  The operator returns pages from any domain, not just the domain of the URL specified in the
  operator. This may be helpful to learn which images you're hosting on your site are
  <a href="https://en.wikipedia.org/wiki/Hotlink">hotlinked</a> by other sites.
</p>

<h2 id="imagesize"><code>imagesize:</code> search operator</h2>

<p>
  The <code>imagesize:</code> search operator returns images of the dimension specified in the
  operator. You must specify the dimension in width <code>x</code> height format. For example:
</p>

<devsite-code><pre><strong>imagesize:</strong>1500x1000</pre></devsite-code>

<p>
  This operator can be helpful in conjunction with the <code>src:</code> and <code>site:</code>
  operator. For example, you can find an image of a certain size that was indexed on your site:
</p>

<devsite-code><pre><strong>src:</strong>https://example.com/media/carrot.jpg <strong>imagesize:</strong>500x1200</pre></devsite-code>

<p>
  Using <code>imagesize:</code> with the <code>site:</code> operator, you can find images of the
  exact size:
</p>

<devsite-code><pre><strong>site:</strong>https://example.com/ <strong>imagesize:</strong>500x1200</pre></devsite-code>

<h2 id="limitations">Limitations</h2>

<p>
  Because image search operators are bound by indexing and retrieval limits, you might not see
  all of the results that may appear for a standard search query.
</p>

<devsite-hats-survey></devsite-hats-survey>
