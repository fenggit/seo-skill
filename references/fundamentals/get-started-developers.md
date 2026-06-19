---
source: "https://developers.google.com/search/docs/fundamentals/get-started-developers"
title: "Get started with Search: a developer's guide"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Get started with Search: a developer's guide

> Source: https://developers.google.com/search/docs/fundamentals/get-started-developers
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      Making your content search-friendly matters because it's how you get more relevant users viewing
      your content. This is called search engine optimization (SEO), which can result in more
      interested users coming to your site. If Google Search has trouble understanding your page,
      you're possibly missing out on an important source of traffic.
    </p>

<p>
      This guide covers what developers can do to make sure that their sites work well with Google
      Search. In addition to the items in this guide, make sure that your site is
      <a href="https://web.dev/explore/secure">secure</a>,
      <a href="https://web.dev/explore/fast">fast</a>,
      <a href="https://web.dev/explore/accessible">accessible to all</a>, and
      <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing">works on all devices</a>.</p>

<aside>For help that's not so technical, visit the
      <a href="https://developers.google.com/search/docs/fundamentals/seo-starter-guide">SEO starter guide</a>. The SEO
      starter guide covers other aspects of SEO, like authoring content.</aside>

<h2 id="find-out-how-google-sees-your-site">Find out how Google sees your site</h2>

<p>
      To get started, test your site in the <a href="https://search.google.com/search-console">URL inspection tool</a> or
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a> to
      see how Google sees your site.
      <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot">Googlebot is Google's web
        crawling bot</a> that discovers new and updated pages for the Google index. For
      more information about the process, go to
      <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">How Google Search Works</a>.</p>

<p>
      You may be surprised to find that Google doesn't always see everything that you see in the
      browser. In the following example, Google doesn't know there are images on this page
      because the page uses a JavaScript feature that isn't supported by Google.
    </p>

<section>
<article>
<header>User view</header>
<p>Here's how a user views the page. Users can view the images and text in the browser.</p>
<p><img alt="A website that shows 6 different images of cats. The title of the website
                  is Cute cat content chronicles." src="https://developers.google.com/static/search/docs/images/get-started01.png"/></p>
</article>
<article>
<header>Google view</header>
<p>Here's how Google views the page. Google doesn't know there are images on this page
      because the page uses a JavaScript feature that isn't supported by Google.</p>
<p><img alt="A website that shows the title of the website. There are supposed to be images of cats on the page, but it just shows loading icons." src="https://developers.google.com/static/search/docs/images/get-started02.png"/></p>
</article>
</section>

<h2 id="check-your-links">Check your links</h2>

<p>
      Googlebot navigates from URL to URL by fetching and parsing links, sitemaps, and redirects. Googlebot
      treats every URL as if it's the first and only URL it has seen from your site. To make sure
      that Googlebot can find all the URLs on your site:
    </p>

<ul>
<li>Use <a href="https://developers.google.com/search/docs/crawling-indexing/links-crawlable#crawlable-links"><code>&lt;a&gt;</code> elements that Google can crawl</a>.
        Ensure that all pages on the site can be reached by a link from another findable page. Make
        sure the referring link includes either text or, for images, an alt
        attribute, that is relevant to the target page.</li>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">Build and submit a sitemap</a>
        to help Googlebot more intelligently crawl your site. A sitemap is a file where
        you provide information about the pages, videos, and other files on your site, and the
        relationships between them.</li>
<li>For JavaScript apps that have only one HTML page, make sure that each screen or piece of
        individual content has a URL.</li>
</ul>

<h2 id="check-how-you're-using-javascript">Check how you're using JavaScript</h2>

<p>
      While Google does run JavaScript, there are some differences and limitations that you need
      to account for when designing your pages and applications to accommodate how crawlers access
      and render your content.

      Learn more about the <a href="https://developers.google.com/search/docs/guides/javascript-seo-basics">basics of JavaScript SEO</a> or how to <a href="https://developers.google.com/search/docs/guides/fix-search-javascript">fix
      Search-related JavaScript problems</a>.
    </p>

<p>
      To learn more about how Google handles JavaScript when crawling, rendering, and indexing, see the following video.
    </p>

<h2 id="keep-google-updated-when-content-changes">Keep Google updated when content changes</h2>

<p>
      To make sure that Google finds your new or updated pages quickly:
    </p>

<ul>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">Submit sitemaps</a>.</li>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">Ask Google to recrawl your
        URLs</a>.</li>
</ul>

<p>If you're still having trouble getting your page indexed, check your server logs for errors.
    </p>

<h2 id="dont-forget-the-words">Don't forget about the words on the page</h2>

<p>
      Googlebot can only find content that is textually visible. For example, text in videos is
      invisible to Googlebot. To make sure that Google Search understands what your page is about:
    </p>

<ul>
<li><b>Make sure that your visual content is expressed in text form.</b>
        For example, a product category page that contains a list of images of shirts with no textual
        context about each image is suboptimal. The product category page should include some
        textual explanation for each image.</li>
<li><b>Make sure that every page has a
        <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles">descriptive title</a> and
        <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">meta description</a></b>.
        Unique titles and meta descriptions help Google show how your
        pages are relevant to users, which in turn can increase your search traffic.</li>
<li><b>Use semantic HTML</b>. While Google indexes HTML, PDF content, images,
        and videos, it doesn't index content that requires plugins (for example, Java or Silverlight)
        or content that is rendered in a canvas. Instead of using a plugin, use semantic HTML markup
        for your content whenever possible.</li>
<li>
<b>Make sure your text content is accessible in the
        <a href="https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction">DOM.</a></b>
        For example, content that is added via the <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/content">CSS <code>content</code> property</a>
        is not part of the DOM and Google Search ignores it at the moment. It's fine to use the <code>content</code> property for decorative content; Google Search may not index this content.
      </li>
</ul>

<h2 id="versions">Tell Google about other versions of your content</h2>

<p>
      Google doesn't automatically know that there are multiple versions of your site or content. For
      example, a mobile and desktop version, or international versions of your site. To make sure
      that Google serves the right version to users, you can:
    </p>

<ul>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">Consolidate duplicate
        URLs</a>.</li>
<li><a href="https://developers.google.com/search/docs/specialty/international/localized-versions">Tell
        Google about localized versions of your site</a>.</li>
<li><a href="https://www.ampproject.org/docs/fundamentals/discovery">Make your AMP pages
        discoverable</a>.</li>
</ul>

<h2 id="control">Control what content Google sees</h2>

<p>
      There are several ways to block Googlebot:</p>

<ul>
<li>To block Google from finding your page, restrict access to your content to logged in
        users (for example, use a login page or
        <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">password-protect your
          page</a>).</li>
<li>To block Googlebot from crawling your page,
        <a href="https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt">create a robots.txt</a>.
        <aside>A robots.txt is not a mechanism for keeping a web page out of Google. To
      keep a web page out of Google, use the <code>noindex</code> robots rules, or
      <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">password-protect</a> your page.
    </aside>
</li>
<li>To block Google from indexing your page but still allow crawling,
      <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#noindex">add a
        <code>noindex</code> tag</a>.
      <aside>Combining multiple crawling and indexing rules might cause some
       rules to counteract other rules. Learn how to configure these rules properly
        by reading
        <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#combining">Combining crawling with indexing / serving rules</a>.</aside>
</li>
</ul>

<p>If your content isn't showing up in Google Search and you want it to show up, follow these
      steps:</p>

<ul>
<li>Check if Googlebot can access the page with the
           <a href="https://support.google.com/webmasters/answer/9012289">URL inspection tool</a>.
         </li>
<li><a href="https://support.google.com/webmasters/answer/6062598">Test your robot.txt</a>
         file to see if you're unintentionally blocking Googlebot from crawling your
         site.</li>
<li>Check your HTML for <code>noindex</code> rules in <code>meta</code> tags.</li>
</ul>

<h2 id="rich-results">Enable rich results for your site</h2>

<p>
      A rich result can include styling, images, or other interactive features that can help your
      site stand out more in Search results. You can help Google understand your page better and
      show rich results for it in Search by providing explicit clues about the meaning of a page
      <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">with structured data on the page</a>. If
      you're not sure where to start, <a href="https://developers.google.com/search/docs/guides/search-gallery">explore our gallery of available features</a>.
    </p>

<img alt="A carousel of recipes in search results" src="https://developers.google.com/static/search/docs/images/recipe-host-carousel-rich-result.png"/>

<devsite-hats-survey></devsite-hats-survey>
