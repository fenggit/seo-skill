---
source: "https://developers.google.com/search/docs/appearance/featured-snippets"
title: "Featured snippets and your website"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Featured snippets and your website

> Source: https://developers.google.com/search/docs/appearance/featured-snippets
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Featured snippets are special boxes where the format of a regular search result is reversed, showing
  the descriptive <a href="https://developers.google.com/search/docs/appearance/snippet">snippet</a>
  first. They can also appear within a <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#related-questions-group">related questions group</a> (also known as "People Also Ask").
  <a href="https://support.google.com/websearch/answer/9351707">Read more about how Google's Featured Snippets work.</a></p>

<h2 id="how-can-i-opt-out-of-featured-snippets">How can I opt out of featured snippets?</h2>

<p>There are two ways that you can opt out of featured snippets: </p>

<ul>
<li><a href="https://developers.google.com#block-both">Block both featured and regular search snippets</a></li>
<li><a href="https://developers.google.com#block-fs">Block featured snippets only</a></li>
</ul>

<h3 id="block-both">Block all snippets</h3>

<p>To block all snippets (including featured snippets and regular snippets) from appearing for
  a given page, add the <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#nosnippet"><code>nosnippet</code> rule</a>
  to that page.
</p>

<ul>
<li>Text marked by the
    <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#data-nosnippet-attr"><code>data-nosnippet</code> HTML attribute</a>
    won't appear in featured snippets or regular snippets either.</li>
<li>If both <code>nosnippet</code> and
    <code>data-nosnippet</code> rules appear in a page,
    <code>nosnippet</code> takes priority, and snippets won't be shown for the
    page.</li>
</ul>

<h3 id="block-fs">Block featured snippets only</h3>

<p>If you want to retain snippets in regularly-formatted search results, but you don't want to appear in
  featured snippets, experiment with setting the
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#max-snippet"><code>max-snippet</code> rule</a>
  to lower lengths. Featured snippets will only appear if enough text can be shown to generate a
  useful featured snippet.</p>

<p>Keep lowering the value if pages continue to show for featured snippets. In general, the
  shorter your <code>max-snippet</code> rule setting, the less likely the page
  will appear as a featured snippet.</p>

<p>Google does not provide an exact minimum length required to appear as a featured snippet.
  This is because the minimum length is variable based on a number of factors, including—but not
  limited to—the information in the snippet, the language, and the platform (mobile device, app,
  or desktop).</p>

<div>
  Using a low <code>max-snippet</code> setting doesn't guarantee that Google will
  stop showing featured snippets for your page. If you need a guaranteed solution, use the
  <code>nosnippet</code> rule.
</div>

<h2 id="how-can-i-mark-my-page-as-a-featured-snippet">How can I mark my page as a featured snippet?</h2>

<p>You can't. Google systems determine whether a page would make a good featured snippet for a
  user's search request, and if so, elevates it.</p>

<h2 id="what-happens-when-a-user-clicks-a-featured-snippet">What happens when a user clicks a featured snippet?</h2>

<p>Clicking a featured snippet takes the user directly to the section of the page that appeared
  in the featured snippet. Scrolling to the position that appeared in the snippet happens
  automatically, without any additional annotation by the site. If a browser doesn't support the
  underlying technology needed, or if our systems can't confidently determine exactly where
  within a page to direct a click, clicking a featured snippet will take a user to the top of
  the source web page.</p>

<devsite-hats-survey></devsite-hats-survey>
