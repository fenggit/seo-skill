---
source: "https://developers.google.com/search/docs/fundamentals/get-started"
title: "Maintaining your website's SEO"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Maintaining your website's SEO

> Source: https://developers.google.com/search/docs/fundamentals/get-started
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>If your site is on Google and you're familiar with the <a href="https://developers.google.com/search/docs/fundamentals/seo-starter-guide">fundamentals of SEO</a>, there are more
      things you can do to improve how your site appears on Google. As you manage and maintain your
      website, you may come across more unique scenarios that affect Google Search. This guide covers
      more in-depth SEO tasks, such as preparing for a site move or managing a multi-lingual site.</p>

<h2 id="crawling_indexing">Control how Google crawls and indexes your site</h2>

<p>Read our guide to understand <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">how Google Search works</a>;
      if you don't understand the crawl/index/serving pipeline well, it
      will be difficult to debug issues or anticipate Search behavior on your site.</p>

<h3 id="duplicate-content">
      Duplicate content
    </h3>

<p>
      Be sure that you understand what
      <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#definition">canonical pages are</a>,
      and how they affect crawling and indexing of your site.
    </p>

<h3 id="resources">
      Resources
    </h3>

<p>Be sure that any resources (images, CSS files, and so on) or pages that Google is meant to
      crawl are accessible to Google; that is, they are not blocked by any robots.txt rules and are
      accessible to an anonymous user. Inaccessible pages will not appear in the
      <a href="https://search.google.com/search-console/index">Page Indexing report</a>,
      and the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
      will show them as not crawled. Blocked resources are shown only at the
      individual URL level, in the URL Inspection tool. If important resources on a page are blocked,
      this can prevent Google from crawling your page properly. Use the URL Inspection tool to render
      the live page to verify whether Google sees the page as you expect.</p>

<h3 id="robots.txt">
      Robots.txt
    </h3>

<p>Use robots.txt rules to prevent crawling, and sitemaps to encourage crawling. Block crawling
      of duplicate content on your site, or unimportant resources (such as small, frequently used
      graphics such as icons or logos) that might overload your server with requests. Don't use
      robots.txt as a mechanism to prevent indexing; use the <code>noindex</code> tag or login
      requirements for that. <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">Read more about blocking access to your content.</a></p>

<h3 id="sitemaps">Sitemaps</h3>

<p>Sitemaps are a very important way to tell Google which pages are important to your site, and
      also provide additional information (such as update frequency), and are very important for
      crawling non-textual content (such as images or video). Although Google won't limit crawling
      to pages listed in your sitemaps, it will prioritize crawling these pages. This is especially
      important for sites with rapidly changing content, or with pages that might not be discovered
      through links. Using sitemaps helps Google discover and prioritize which pages to crawl on
      your site. <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">Read all about sitemaps here.</a>
</p>

<h3 id="internationalized-or-multi-lingual-sites">Internationalized or multi-lingual sites</h3>

<p>If your site includes multiple languages, or is targeted at users in specific locales:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites">Read about
      multi-regional and multi-lingual sites</a> for high-level advice on how to manage sites that
      have localized content for different languages or regions.</li>
<li><a href="https://developers.google.com/search/docs/specialty/international/localized-versions">Use hreflang</a> to tell
      Google about different language variations of pages on your site.</li>
<li>If your site adapts the content of its pages based on the locale of the request, read
      <a href="https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages">how this can affect Google's crawl of your site</a>.</li>
</ul>

<h3 id="migrating-a-page-or-a-site">Migrating a page or a site</h3>

<p>On the occasion that you might need to move a single URL or even a whole site, follow these guidelines:</p>

<h4 id="migrating-a-single-url">Migrating a single URL</h4>

<p>If you move a page permanently to another location, don't forget
      <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects">to implement <code>301</code> redirects for your
        page</a>. If the move is only temporary for some reason, return <code>302</code> instead to tell
      Google to continue to crawl your page.</p>

<p>When a user requests a page that has been removed, you can create a custom <code>404</code> page to
      provide a better experience. Just be sure that when a user requests a page that is no longer
      there, you return a true <code>404</code> error, not a <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#soft-404-errors"><code>soft 404</code></a>.</p>

<h4 id="migrating-a-site">Migrating a site</h4>

<p>If you're migrating an entire site, implement all the <code>301</code> and sitemap changes you need, then
      tell Google about the move so that we can start crawling the new site and forwarding your
      signals to the new site.
      <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes">Learn how to migrate your site.</a>
</p>

<h3 id="follow-crawling-and-indexing-best-practices">Follow crawling and indexing best practices</h3>

<ul>
<li><b><a href="https://developers.google.com/search/docs/crawling-indexing/links-crawlable#crawlable-links">Make your links crawlable</a>.</b></li>
<li><b><a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links">Use <code>rel=nofollow</code></a>
        for paid links</b>, links that require login, or untrusted content (such as
        user-submitted content) to avoid passing your quality signals on to them, or having their
        bad quality reflect on you.</li>
<li><b><a href="https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget">Managing your crawl budget</a></b>:
        If your site is particularly large (hundreds of millions of pages that change periodically,
        or perhaps tens of millions of pages that change frequently), Google might not be able to
        crawl your entire site as often as you'd
        like, so you might need to point Google to the most important pages on your site. The best
        mechanism for doing so at present is to list your most recently updated or most important
        pages in your sitemaps, and hiding your less important pages using
        robots.txt rules.</li>
<li><b>JavaScript usage</b>: Follow <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics">Google's recommendations for JavaScript on websites</a>.</li>
<li><b>Multi-page articles</b>: If you have an article broken into several pages, be
        sure that there are prominent next and previous links for users to click (and that these are
        crawlable links). That's all you need for the page set to be crawled by Google.</li>
<li><b>Infinite scroll pages</b>: Google can have trouble scrolling through infinite
        scroll pages; provide a paginated version if you want the page to be crawled.
        <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading#paginated-infinite-scroll">Learn more about search-friendly infinite scroll pages.</a></li>
<li><b>Block access to URLs that change state,</b> such as posting comments,
        creating accounts, adding items to a cart, and so on. Use <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a>
        to block these URLs.</li>
<li>Review the <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">list of which file types are indexable by Google</a>.</li>
<li>In the unlikely situation that <b>Google seems to be crawling your site too
        much</b>, you can <a href="https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate">reduce the crawl rate</a>
        for your site. However, this should be a rare occurrence.</li>
<li>If your site is still HTTP, we recommend <a href="https://web.dev/articles/enable-https">migrating to HTTPS</a>,
        for your <a href="https://developers.google.com/search/blog/2018/12/why-how-to-secure-your-website-https">users' security, as well as your own</a>.</li>
</ul>

<h2 id="help-google-understand-your-site">Help Google understand your site</h2>

<p>Put key information in text, not graphics, on the site. Although Google can parse and index
      <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">many file types</a>,
      text is still the safest bet to help us understand the content of the page. If
      you use non-text content, or if you want to provide additional guidance about the content of
      the site, add <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a> to your
      pages to help us understand your content (and in some cases, provide special search features
      such as <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">rich results</a>).</p>

<p>If you feel comfortable with HTML and basic coding, you can add structured data by hand
      following the <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">developer guidelines</a>.
      If you want a little help, you can use the WYSIWYG <a href="https://support.google.com/webmasters/answer/3069489">Structured Data Markup helper</a>
      to help you generate basic structured data for you.</p>

<p>If you don't have the ability to add structured data to your pages, you might use the
      <a href="https://support.google.com/webmasters/answer/2753960">Data Highlighter tool</a>,
      which lets you highlight portions of a page and tell Google what each section
      represents (an event, a date, a price, and so on). This is simple, but it can break if you
      change the layout of your page.</p>

<p><a href="https://developers.google.com/search/docs/fundamentals/seo-starter-guide#understand_your_content">Read more about helping Google understand your site content.</a></p>

<h2 id="follow-our-guidelines">Follow our guidelines</h2>

<aside><b>Caution</b>: Be sure to follow our
      <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>. Some
      of these are recommendations and best practices; others can lead to a site being removed from
      the Google index if you do not follow them.</aside>

<h3 id="content-specific-guidelines">Content-specific guidelines</h3>

<p>If you have specific types of content on your site, here are some recommendations for getting
      them on Google in the best way:</p>

<ul>
<li><b>Video</b>: Be sure to follow our <a href="https://developers.google.com/search/docs/appearance/video">video best practices</a>
        to enable Google to find, crawl, and show results for videos hosted on
        your site.</li>
<li><b>Images</b>: Follow our <a href="https://developers.google.com/search/docs/appearance/google-images">image best practices</a>
        to get your images to appear in Search. You can show additional information
        about your image in Google Images by <a href="https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata">providing image metadata</a>
        on the image host page. To block an image from being indexed,
        <a href="https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page">use a robots.txt <code>Disallow</code> rule</a>.</li>
<li><b>For children:</b> If your content is specifically for children,
        <a href="https://developers.google.com/search/docs/advanced/guidelines/tag-child-directed-treatment">tag your pages or site as child-directed</a>
        in order to comply with the Children's Online
        Privacy Protection Act (<a href="https://business.ftc.gov/privacy-and-security/childrens-privacy">COPPA</a>).</li>
<li><b>Adult sites</b>: If your site (or specific pages) contain adult-only content, you
    might consider <a href="https://developers.google.com/search/docs/crawling-indexing/safesearch">tagging it as adult content</a>,
    which will filter it in SafeSearch results.</li>
<li><b>News:</b> If you run a news site, here are some important considerations:
        <ul>
<li>If you have news content, be sure to read the <a href="https://support.google.com/news/publisher-center/">Google Publisher Center help documentation</a>.</li>
<li>In addition, create a <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">News sitemap</a>
            to help Google discover content more quickly.</li>
<li>Be sure to <a href="https://developers.google.com/search/docs/monitor-debug/prevent-abuse">prevent abuse</a>
            on your site.</li>
<li>If you want to provide a limited number of views to visitors without a subscription or login, read about
            <a href="https://developers.google.com/search/docs/appearance/flexible-sampling">flexible sampling</a> to
            learn some best practices about providing limited access to your content.</li>
<li>See how to <a href="https://developers.google.com/search/docs/appearance/structured-data/paywalled-content">indicate subscription and paywalled content</a>
            on your site to Google while still enabling crawling.</li>
<li>See how to use <code>meta</code> tags to <a href="https://developers.google.com/search/docs/crawling-indexing/special-tags">limit text or image use when generating search result snippets</a>.</li>
<li>Consider using <a href="https://amp.dev">AMP</a> or <a href="https://amp.dev/about/stories/">Web Stories</a> for fast-loading
            content.</li>
</ul>
</li>
<li><b>Other sites</b> (for example, sites about businesses, books, apps, scholarly
        works): See <a href="https://developers.google.com/search/docs/fundamentals/get-on-google">other Google services</a> where you
        can post your information.</li>
<li>See if <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">Google supports a Search feature specific for your content type</a>.
        Google supports specialized Search features for recipes, events, job posting sites, and more.</li>
</ul>

<h2 id="manage-the-user-experience">Manage the user experience</h2>

<p>Providing a good user experience should be your site's top goal, and a good user experience
      is a ranking factor. There are many elements to providing a good user experience; here are a
      few of them.</p>

<p><a href="https://developers.google.com/search/blog/2018/12/why-how-to-secure-your-website-https">Google recommends that websites use HTTPS</a>,
      rather than HTTP, to improve user and site security. Sites that use HTTP
      can be marked as "not secure" in the Chrome browser.
      <a href="https://web.dev/articles/enable-https">Learn how to secure your site with HTTPS</a>.</p>

<p>A fast page usually beats a slow page in user satisfaction. You can use the
      <a href="https://search.google.com/search-console/core-web-vitals">Core Web Vitals report</a>
      to see your site-wide performance numbers, or <a href="https://pagespeed.web.dev/">PageSpeed Insights</a>
      to test performance for individual pages. You can learn more about building fast
      pages on the <a href="https://web.dev/explore/fast">web.dev site</a>. Also consider
      using <a href="https://amp.dev/about/stories/">AMP</a> for fast pages.</p>

<h3 id="mobile-considerations">Mobile considerations</h3>

<p>With <a href="https://www.statista.com/topics/779/mobile-internet/#topicOverview">over 60 percent of the global internet population using a mobile device to go online</a>,
      it's important that your site be mobile-friendly. Google now uses a mobile crawler as the
      default crawler for websites.
      <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing">Read about how to make your site mobile friendly</a>.</p>

<h2 id="control-your-search-appearance">Control your search appearance</h2>

<p>Google provides <a href="https://developers.google.com/search/docs/appearance/search-result-features">many kinds of search result features and experiences in Google Search</a>,
      including review stars and special result types for specific types of information such as
      events or recipes. See which ones are appropriate for your site and consider implementing them.
      You can <a href="https://developers.google.com/search/docs/appearance/favicon-in-search">provide a favicon</a>
      to show in search results for your site. You can also <a href="https://developers.google.com/search/docs/appearance/publication-dates">provide an article date</a>
      to appear in search results.</p>

<p>Be sure to read the articles on how to help Google
      provide good <a href="https://developers.google.com/search/docs/appearance/title-link">titles links</a> and
      <a href="https://developers.google.com/search/docs/appearance/snippet">snippets</a>. You can also restrict the snippet length, or omit it
      entirely if you wish. See how to use <code>meta</code> tags to <a href="https://developers.google.com/search/docs/appearance/snippet#nosnippet">limit text or image use when generating search result snippets</a>.</p>

<h2 id="using-search-console">Using Search Console</h2>

<p>
      Search Console offers a broad range of reports to help you monitor and optimize your site
      performance on Google Search. Learn more about <a href="https://developers.google.com/search/docs/advanced/guidelines/search-console">what reports to use</a>.
    </p>

<devsite-hats-survey></devsite-hats-survey>
