---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview"
title: "Learn about sitemaps"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Learn about sitemaps

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  A <i>sitemap</i> is a file where you provide information about the pages, videos, and other
  files on your site, and the relationships between them. Search engines like Google read this
  file to crawl your site more efficiently. A sitemap tells search engines which pages and files you
  think are important in your site, and also provides valuable information about these files.
  For example, when the page was last updated and any alternate language versions of the page.
</p>

<p>
  You can use a sitemap to provide information about specific types of content on your pages,
  including <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">video</a>,
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">image</a>, and
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">news</a> content. For example:
</p>

<ul>
<li>
    A sitemap <i>video entry</i> can specify the video running time, rating, and
    age-appropriateness rating.
  </li>
<li>
    A sitemap <i>image entry</i> can include the location of the images included in a page.
  </li>
<li>
    A sitemap <i>news entry</i> can include the article title and publication date.
  </li>
</ul>

<aside>
  If you're using a CMS such as WordPress, Wix, or Blogger, it's likely that your CMS has already
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#cmssitemap">made a sitemap available to search engines</a>
  and you don't have to do anything.
</aside>

<h2 id="do-i-need-a-sitemap">Do I need a sitemap?</h2>

<p>
  If your site's pages are properly linked, Google can usually discover most of your site.
  Proper linking means that all pages that you deem important can be reached through some form
  of navigation, be that your site's menu or links that you placed on pages. Even so, a sitemap
  can improve the crawling of larger or more complex sites, or more specialized files.
</p>

<aside>
  A sitemap helps search engines discover URLs on your site, but it doesn't guarantee that all
  the items in your sitemap will be crawled and indexed. However, in most cases, your site will
  benefit from having a sitemap.
</aside>

<p><b>You might need a sitemap if:</b></p>

<ul>
<li>
<b>Your site is large.</b> Generally, on large sites it's more difficult to make sure that
    every page is linked by at least one other page on the site. As a result, it's more likely
    <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot">Googlebot</a> might not discover some of your
    new pages.
  </li>
<li>
<b>Your site is new and has few external links to it.</b> Googlebot and other web
    crawlers crawl the web by accessing URLs found in previously crawled pages. As a result,
    Googlebot might not discover your pages if no other sites link to them.
  </li>
<li>
<b>Your site has a lot of rich media content (video, images) or is shown in Google News.</b>
    Google can take additional information from sitemaps into account for Search.
  </li>
</ul>

<p><b>You might not need a sitemap if:</b></p>

<ul>
<li>
<b>Your site is "small".</b> By small, we mean about 500 pages or fewer on your site. Only
     pages that you think need to be in search results count toward this total.
  </li>
<li>
<b>Your site is comprehensively linked internally.</b> This means that Googlebot can
    find all the important pages on your site by following links starting from the home page.
  </li>
<li>
<b>You don't have many media files (video, image) or news pages</b> that you want to show in
    search results. Sitemaps can help  Google find and understand video and image files, or news
    articles, on your site. If you don't need these results to appear in Search you might not
    need a sitemap.
  </li>
</ul>

<h2 id="build-a-sitemap">Build a sitemap</h2>

<p>
  If you decided that you need a sitemap,
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">learn more about how to create one</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
