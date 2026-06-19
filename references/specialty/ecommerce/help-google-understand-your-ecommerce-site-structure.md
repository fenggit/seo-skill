---
source: "https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure"
title: "Help Google understand your ecommerce website structure"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Help Google understand your ecommerce website structure

> Source: https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      Google tries to find the best content on your site by analyzing the relationship between pages
      based on their linkages. This means navigation structures on your site (such as menus and
      cross page links) can impact Google's understanding of your site structure.
    </p>

<p>
      For example, Google can use information such as the number of links it needs to follow to
      reach a page and the number of links to a page to infer the relative importance of a page over
      the rest of your site. For more information on how Google determines the
      importance of a page in Google Search, see
      <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">How Google Search Works</a>.
    </p>

<h2 id="make-your-ecommerce-site-navigation-google-crawler-friendly">
      Make your ecommerce site navigation Google crawler friendly
    </h2>

<p>
      To help Google find all pages on your site, make sure that you follow ecommerce site best practices and that
      your pages are reachable by following links through your site's navigation.
      For example, add links from menus to category pages, from category
      pages to sub-category pages, and finally from sub-category pages to all product pages. We also
      recommend that you
      <a href="https://developers.google.com/search/docs/specialty/ecommerce/include-structured-data-relevant-to-ecommerce">add structured data</a>,
      since this can help Google understand the purpose of the different pages on your site to
      reinforce this structure.
    </p>

<img alt="Example site menu with categories from the Google online store." src="https://developers.google.com/static/search/docs/images/ecom-menu-with-categories.png"/>

<p>
      If category pages don't include direct links to all products in a category, Googlebot might
      not find all of your products by crawling alone. These products may be reachable from a search
      box, but not via category browsing. Googlebot generally doesn't try to submit searches into a search box
      as part of crawling a site. It's strongly recommended to link to all products that you wish
      indexed. If it's not possible to link to all pages, use a
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">sitemap</a> or a
      <a href="https://support.google.com/merchants/answer/7439058">Google Merchant Center feed</a>.
      These sources can include links to pages on a site that a crawler would not otherwise find.
    </p>

<p>
      To ensure Googlebot correctly locates the link, use <code>&lt;a href&gt;</code> tags when
      creating links to other content. Don't use JavaScript events on other HTML DOM elements for
      navigation. If you want to learn more about JavaScript and indexing page content, see
      <a href="https://developers.google.com/search/docs/guides/javascript-seo-basics">Understand the JavaScript SEO basics</a>.
    </p>

<h2 id="promote-your-best-categories-or-products">
      Promote your best categories or products
    </h2>

<p>
      Google generally doesn't look at the structure of URLs to work out the structure of a site.
      Instead, it analyzes the linkages between pages to gain insights about the relative importance of
      different pages on a site. As a general rule, the more links a page has to it within a site,
      the higher the relative importance of the page to other pages on your site.
    </p>

<p>
      For example, if you have a best selling product, consider linking to it from the home page or
      in other content, such as blog posts or newsletters on your site. This will help Google
      understand how important the product is in relation to your site.
    </p>

<p>
      At the end of the day, Google is trying to help users find what they are looking for. The
      ultimate ecommerce SEO best practice is to create useful and interesting content that is valuable to
      users.
    </p>

<devsite-recommendations>
<p>
      For further reading, see also
      <a href="https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation">Managing crawling of faceted navigation URLs</a>.
    </p>
</devsite-recommendations>

<devsite-hats-survey></devsite-hats-survey>
