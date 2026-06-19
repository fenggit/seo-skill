---
source: "https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading"
title: "Pagination, incremental page loading, and their impact on Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Pagination, incremental page loading, and their impact on Google Search

> Source: https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      You can improve the experience of users on your site by displaying a subset of results to
      improve page performance, but you may need to take action to ensure the Google
      crawler can find all your site content.
    </p>

<p>
      For example, you may display a subset of available products in response to a user using the
      search box on your ecommerce site—the full set of matches may be too large to display on a
      single web page, or take too long to retrieve.
    </p>

<p>
      Beyond search results, you may load partial results on your ecommerce site for:
    </p>

<ul>
<li>
        Category pages where all products in a category are displayed
      </li>
<li>
        Blog posts or newsletter titles that a site has published over time
      </li>
<li>
        User reviews on a product page
      </li>
<li>
        Comments on a blog post
      </li>
</ul>

<p>
      Having your site incrementally load content, in response to user actions, can benefit your users by:
    </p>

<ul>
<li>
        Improving user experience as the initial page load is faster than loading all results at once.
      </li>
<li>
        Reducing network traffic, which is particularly important for mobile devices.
      </li>
<li>
        Improving backend performance by reducing the volume of content retrieved from databases or similar.
      </li>
<li>
        Improving reliability by avoiding excessively long lists that may hit resource limits
        leading to errors in the browser and backend systems.
      </li>
</ul>

<h2 id="selecting-the-best-ux-pattern-for-your-site">
      Selecting the best UX pattern for your site
    </h2>

<p>
      To display a subset of a larger list, you can choose between different UX patterns:
    </p>

<ul>
<li>
<b>Pagination</b>: Where a user can use links such as "next", "previous", and page numbers to
        navigate between pages that display one page of results at a time.
      </li>
<li>
<b>Load more</b>: Buttons that a user can click to extend an initial set of displayed results.
      </li>
<li>
<b>Infinite scroll</b>:
        Where a user can scroll to the end of the page to cause more content to be loaded.
        (Learn more about
        <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading#paginated-infinite-scroll">infinite scroll search-friendly recommendations</a>.)
      </li>
</ul>

<img alt="Typical pagination, load more, and infinite scroll patterns for mobile devices" src="https://developers.google.com/static/search/docs/images/ecom-pagination-load-more-infinite-scroll.png"/>

<p>
      Consider the following table when choosing the most suitable user experience for your site.
    </p>

<table>
<tbody>
<tr>
<th>UX Pattern</th>
</tr>
<tr>
<td>
            Pagination
          </td>
<td>
<table>
<tr>
<td>
<p>
<b>Pros:</b>
</p>
<ul>
<li>
                      Gives users insight into result size and current position
                    </li>
</ul>
</td>
<td>
<p>
<b>Cons:</b>
</p>
<ul>
<li>
                      More complex controls for users to navigate through results
                    </li>
<li>
                      Content is split across multiple pages rather than being a single continuous list
                    </li>
<li>
                      Viewing more requires new page loads
                    </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td>
            Load more
          </td>
<td>
<table>
<tr>
<td>
<p>
<b>Pros:</b>
</p>
<ul>
<li>
                      Uses a single page for all content
                    </li>
<li>
                      Can inform user of total result size (on or near the button)
                    </li>
</ul>
</td>
<td>
<p>
<b>Cons:</b>
</p>
<ul>
<li>
                      Can't handle very large numbers of results as all of the results are included on a single web page
                    </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td>
            Infinite scroll
          </td>
<td>
<table>
<tr>
<td>
<p>
<b>Pros:</b>
</p>
<ul>
<li>
                      Uses a single page for all content
                    </li>
<li>
                      Intuitive – the user just keeps scrolling to view more content
                    </li>
</ul>
</td>
<td>
<p>
<b>Cons:</b>
</p>
<ul>
<li>
                      Can lead to "scrolling fatigue" because of unclear result size
                    </li>
<li>
                      Can't handle very large numbers of results
                    </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
</tbody>
</table>

<h2 id="how-google-indexes-the-different-strategies">
      How Google indexes the different strategies
    </h2>

<p>
      Once you've selected the most appropriate UX strategy for your site and SEO, make sure the Google
      crawler can find all of your content.
    </p>

<p>
      For example, you can implement pagination using links to new pages on your ecommerce site, or
      using JavaScript to update the current page. "Load more" functionalities and infinite scroll
      are generally implemented using JavaScript. When crawling a site to find pages to index,
      Google generally crawls URLs found in the <code>href</code> attribute of
      <code>&lt;a&gt;</code> elements. Google's crawlers don't "click" buttons and generally don't
      trigger JavaScript functions that require user actions to update the current page contents.
    </p>

<p>
      If your site uses JavaScript, follow these
      <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics">JavaScript SEO best practices</a>.
      In addition to best practices, such as making sure links on your site are crawlable, consider using a
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">sitemap</a>
      file or a
      <a href="https://support.google.com/merchants/answer/7439058">Google Merchant Center feed</a>
      to help Google find all of the products on your site.
    </p>

<h2 id="best-practices-when-implementing-pagination">
      Best practices when implementing pagination
    </h2>

<p>
      To make sure Google can crawl and index your paginated content, follow these best practices:
    </p>

<ul>
<li>
<a href="https://developers.google.com#sequentially">Link pages sequentially</a>
</li>
<li>
<a href="https://developers.google.com#use-urls-correctly">Use URLs correctly</a>
</li>
<li>
<a href="https://developers.google.com#avoid-indexing-variations">Avoid indexing URLs with filters or alternative sort orders</a>
</li>
</ul>

<h3 id="sequentially">
      Link pages sequentially
    </h3>

<p>
      To make sure search engines understand the relationship between pages of paginated content,
      include links from each page to the following page using <code>&lt;a href&gt;</code> tags. This
      can help Googlebot (the Google web crawler) find subsequent pages.
    </p>

<img alt="Example of paginated search results" src="https://developers.google.com/static/search/docs/images/ecom-paginated-results.png"/>

<p>
      In addition, consider linking from all individual pages in a collection back to the first page
      of the collection to emphasize the start of the collection to Google. This can give Google a
      hint that the first page of a collection might be a better landing page than other pages in
      the collection.
    </p>

<aside>
      Normally, we recommend that you give web pages distinct titles to help differentiate
      them. However, pages in a paginated sequence don't need to follow this recommendation. You can
      use the same titles and descriptions for all pages in the sequence. Google tries to recognize
      pages in a sequence and index them accordingly.
    </aside>

<h3 id="use-urls-correctly">
      Use URLs correctly
    </h3>

<ul>
<li>
<b>Give each page a unique URL</b>.
        For example, include a <code>?page=n</code> query parameter, as URLs in a
        paginated sequence are treated as separate pages by Google.
      </li>
<li>
<b>Don't use the first page of a paginated sequence as the canonical page</b>.
        Instead, give each page its own
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical URL</a>.
      </li>
<li>
<b>Don't use URL fragment identifiers (the text after a <code>#</code> in a URL) for page numbers in a collection</b>.
        Google ignores fragment identifiers. If Googlebot sees a URL to the next page that only differs by the text
        after the <code>#</code>, it may not follow the link, thinking it has already retrieved the page.
      </li>
<li>
<b>Consider using
        <a href="https://web.dev/learn/performance/resource-hints">preload, preconnect, or prefetch</a></b>
        to optimize the performance for a user moving to the next page.
      </li>
</ul>

<aside>
      In the past, Google used <code>&lt;link rel="next" href="..."&gt;</code> and
      <code>&lt;link rel="prev" href="..."&gt;</code> to identify next page and previous page
      relationships. Google no longer uses these tags, although these links may still be used
      by other search engines.
    </aside>

<h3 id="avoid-indexing-variations">
      Avoid indexing URLs with filters or alternative sort orders
    </h3>

<p>
      You may choose to support filters or different sort orders for long lists of results on your
      site. For example, you may support <code>?order=price</code> on URLs to return the same
      list of results ordered by price.
    </p>

<p>
      To avoid indexing variations of the same list of results, block unwanted URLs from being indexed with the
      <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code> robots <code>meta</code> tag</a>
      or discourage crawling of particular
      <a href="https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt#url-matching-based-on-path-values">URL patterns with a robots.txt file</a>.
    </p>

<devsite-hats-survey></devsite-hats-survey>
