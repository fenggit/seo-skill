---
source: "https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites"
title: "Designing a URL structure for ecommerce websites"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Designing a URL structure for ecommerce websites

> Source: https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      Well-designed URLs can help Google more efficiently locate and retrieve web pages on your
      ecommerce site. If you control the structure of your URLs (for example, you are building your
      own site from scratch), then this guide can help you decide on your URL structure to avoid
      indexing problems seen by Google on ecommerce sites.
    </p>

<aside>
      If you're using an ecommerce platform, you can most likely skip this section, as the platform
      has most likely already considered these issues for you.
    </aside>

<h2 id="why-url-structure-matters">
      Why URL structure matters
    </h2>

<p>
      A good URL design structure helps Google crawl and index your site, while a poor URL structure can lead to the following issues:
    </p>

<ul>
<li>
<p>
<b>Content can be missed</b> if Googlebot incorrectly thinks two URLs will return the same
          content as only one URL may be retrieved by the crawler (the other is discarded as a
          duplicate). This can happen if fragment identifiers (like <code>#fragment</code>) are
          used to show different content. Google does not use fragment identifiers in indexing.
        </p>
<p>
<b>Example:</b> <code>/product/t-shirt#black</code> and <code>/product/t-shirt#white</code>
          are considered to be the same page by Google.
        </p>
</li>
<li>
<p>
<b>The same content may be retrieved multiple times</b> by the crawler if Google thinks two URLs
          are different but result in the same page being returned. This can slow down
          the crawling of your site and put additional load on your web server for no benefit.
        </p>
<p>
<b>Example:</b> <code>/product/black-t-shirt</code> and <code>/product?sku=1234</code> may return
          the same product page, but Google cannot determine this by looking at the URL alone.
        </p>
</li>
<li>
<p>
<b>The crawler may think your site contains an infinite number of pages</b> if your URLs
          include a continually changing value such as a timestamp. As a result, Google may take
          longer to find all the useful content on your site.
        </p>
<p>
<b>Example:</b> <code>/about?now=12:34am</code> and <code>/about?now=12:35am</code> may be
          treated as different URLs by Google even though both URLs display the same page.
        </p>
</li>
</ul>

<p>
      See <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">How Google Search Works</a>
      and <a href="https://www.google.com/search/howsearchworks/crawling-indexing/">How Google's Site Crawlers Index Your Site</a>
      for more information on how Google crawls and indexes your site.
    </p>

<h2 id="good-url-structure-design-best-practices">
      Good URL structure design best practices
    </h2>

<p>
      To optimize how Google crawls and indexes your website, follow these best practices on how to
      structure your URLs.
    </p>

<h3 id="general-url-recommendations">
      General URL recommendations
    </h3>

<ul>
<li>
        Minimize the number of alternative URLs that return the same content to avoid Google making
        more requests to your site than needed. Google may not realize that two URLs return the same
        page until after both are retrieved.
      </li>
<li>
        If upper and lower case text in a URL is treated the same by the web server, convert all
        text to the same case so it is easier for Google to determine that URLs reference the same
        page.
      </li>
<li>
        Make sure each page in paginated results has a unique URL. We see the most URL mistakes in
        pagination URL structures.
      </li>
<li>
<p>
          Add descriptive words in URL paths. The words in URLs may help Google better understand the page.
        </p>
<p>
<b>Recommended</b>:
          <code>/product/black-t-shirt-with-a-white-collar</code>
</p>
<p>
<b>Not recommended</b>:
          <code>/product/3243</code>
</p>
</li>
</ul>

<h3 id="url-query-parameter-recommendations">
      URL query parameter recommendations
    </h3>

<p>
      Follow these recommendations when using query parameters to help Google successfully crawl and
      index your site.
    </p>

<ul>
<li>
<p>
          Use <code>?key=value</code> URL parameters rather than <code>?value</code>, where possible.
          URL parameters allow Google Search to understand your site's structure and crawl and index more efficiently.
        </p>
<p>
<b>Recommended</b>:
          <code>/photo-frames?page=2</code>, <code>/t-shirt?color=green</code>
</p>
<p>
<b>Not recommended</b>:
          <code>/photo-frames?2</code>, <code>/t-shirt?green</code>
</p>
</li>
<li>
<p>
          Avoid using the same parameters twice. Googlebot may ignore one of the values otherwise.
        </p>
<p>
<b>Recommended</b>:
          <code>?type=candy,sweet</code>
</p>
<p>
<b>Not recommended</b>:
          <code>?type=candy&amp;type=sweet</code>
</p>
</li>
<li>
<p>
          Avoid internally linking to temporary parameters, such as session-IDs, tracking codes,
          user-relative values (<code>location=nearby</code>, <code>time=last-week</code>), and
          the current time. This can result in URLs that have a short life or duplicate URLs
          for the same page. To get the best results from Google Search, use long-term, persistent
          URLs.
        </p>
<p>
<b>Recommended</b>:
          <code>/t-shirt?location=UK</code>
</p>
<p>
<b>Not recommended</b>:
          <code>/t-shirt?location=nearby</code>, <code>/t-shirt?current-time=12:02</code>, <code>/t-shirt?session=123123123</code>
</p>
</li>
</ul>

<h3 id="how-google-understands-urls-for-product-variants">
      How Google understands URLs for product variants
    </h3>

<p>
      A common consideration on ecommerce sites is how to structure URLs when a product is available
      in multiple sizes or colors. Each combination of product attributes is referred to as a
      <i>product variant</i>. To help Google understand your product variants, make sure that each
      variant can be identified by a separate URL. We recommend the following URL structures for variant URLs:
    </p>

<ul>
<li>
        A path segment, such as <code>/t-shirt/green</code>
</li>
<li>
        A query parameter, such as <code>/t-shirt?color=green</code>
</li>
</ul>

<p>For more information, see the <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.
    <p>
      If you use optional query parameters to identify variants, use the URL with the query
      parameter omitted as the <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical URL</a>. This can help Google better understand the
      relationship between product variants.
    </p>
<img alt="A canonical blue T-shirt without color query parameter and a non-canonical green T-shirt with color query parameter specified" src="https://developers.google.com/static/search/docs/images/ecom-variants-and-canonical.png"/>
<h2 id="using-urls-in-your-content">
      Using URLs in your content
    </h2>
<p>
      To help Google Search and Google Shopping correctly identify your products and the
      relationship between product variants, follow these best practices when using URLs in your
      content.
    </p>
<ul>
<li>
        Use the same URL in internal links, sitemap files, and
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls"><code>&lt;link rel="canonical"&gt;</code> tags</a>.
        For example, if linking to the first page in a paginated sequence using a query
        parameter where the default page is page one, either include or exclude <code>?page=1</code>
        on the URL throughout your site consistently.
      </li>
<li>
        Use a self-referencing
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls"><code>&lt;link rel="canonical"&gt;</code> tag</a>
        (one where the URL in the tag points to the current page) on all indexable pages and include those URLs in a
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">sitemap</a>
        file.
      </li>
<li>
        For products with unique URLs per variant, include the canonical product URL on all variant
        pages using a <code>&lt;link rel="canonical"&gt;</code> tag. For more information, see
        <a href="https://support.google.com/merchants/answer/9340054">the <code>canonical_link</code> property of Google Merchant Center</a>.
      </li>
<li>
        Include links directly on the pages using <code>&lt;a href&gt;</code> tags;
        don't use JavaScript to navigate between pages. Googlebot might not detect navigation from
        JavaScript code. For more information about how Google processes JavaScript, see
        <a href="https://developers.google.com/search/docs/guides/javascript-seo-basics">Understand the JavaScript SEO basics</a>.
      </li>
<li>
        Include meaningful text between <code>&lt;a href&gt;</code> and <code>&lt;/a&gt;</code> tags where possible, such as
        the title of the product being linked to. Don't use generic phrases such as "click here".
      </li>
<li>
        Avoid linking to, or at least indexing, pages without useful content. If a category has no items, use a
        <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#noindex"><code>noindex</code> robots <code>meta</code> tag</a>.
        If your site detects that a category has become empty and automatically removes the category
        from on-site search and browse, consider returning a <code>404 (not found)</code> HTTP status code for the page.
      </li>
</ul>
<devsite-recommendations>
<h2 id="additional-resources">
      Additional resources
    </h2>
<p>
      Want to learn more? Check out the following resources:
    </p>
<ul>
<li>
<a href="https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure">Help Google understand your site structure</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">Avoid creating duplicate content</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading">Pagination, incremental page loading, and their impact on Search</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation">Managing crawling of faceted navigation URLs</a>
</li>
</ul></devsite-recommendations>
<devsite-hats-survey></devsite-hats-survey>
</p>
