---
source: "https://developers.google.com/search/docs/appearance/structured-data/breadcrumb"
title: "Breadcrumb ( BreadcrumbList ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Breadcrumb ( BreadcrumbList ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="Breadcrumb in search results" src="https://developers.google.com/static/search/docs/images/breadcrumb.png"/>

<p>A breadcrumb trail on a page indicates the page's position in the site hierarchy, and it may
  help users understand and explore a site effectively. A user can navigate all the way up in
  the site hierarchy, one level at a time, by starting from the last breadcrumb in the
  breadcrumb trail.</p>

<h2 id="availability">Feature availability</h2>

<p>This feature is available on desktop in all regions and languages where Google Search is available.</p>

<h2 id="add-structured-data">
    How to add structured data
  </h2>

<p>
    Structured data is a standardized format for providing information about a page and classifying the page
    content. If you're new to structured data, you can learn more about
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
    </p>

<p>
    Here's an overview of how to build, test, and release structured data.</p>

<ol>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required properties</a>. Based on the
      format you're using, learn where to <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
    <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
      <br/>
<b>Using JavaScript?</b> Learn how to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.</aside>
</li>
<li>Follow the <a href="https://developers.google.com#guidelines">guidelines</a>.</li>
<li>Validate your code using the
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a>
      and fix any critical errors. Consider also fixing any non-critical issues that may be flagged
      in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results). </li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
      accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
      login requirements. If the page looks okay, you can
      <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
    <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
      may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You can automate this with the
      <a href="https://developers.google.com/webmaster-tools/v1/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h2 id="example">Examples</h2>

<p>Google Search uses breadcrumb markup in the body of a web page to categorize
the information from the page in search results. Often, as illustrated in
following use cases, users can arrive at a page from very different types of
search queries. While each search may return the same web page, the breadcrumb
categorizes the content within the context of the Google Search query. The page
for the winners of a fictional book award might use the following breadcrumb trails:</p>

<h3 id="year-genre example">Single breadcrumb trail</h3>

<p>If there is only one breadcrumb trail that can lead to the page, the page could specify the
  following breadcrumb trail:</p>

<p><a href="https://www.example.com/books">Books</a> ›
<a href="https://www.example.com/books/sciencefiction">Science Fiction</a> ›
  Award Winners</p>

<div>
<section>
<h3 id="json-ld">JSON-LD</h3>
<p>Here's an example in JSON-LD to support that breadcrumb:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Books",
        "item": "https://example.com/books"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Science Fiction",
        "item": "https://example.com/books/sciencefiction"
      },{
        "@type": "ListItem",
        "position": 3,
        "name": "Award Winners"
      }]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Books",
        "item": "https://example.com/books"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Science Fiction",
        "item": "https://example.com/books/sciencefiction"
      },{
        "@type": "ListItem",
        "position": 3,
        "name": "Award Winners"
      }]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa">RDFa</h3>
<p>Here's an example in RDFa to support that breadcrumb:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books"&gt;
          &lt;span property="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction"&gt;
          &lt;span property="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;span property="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta property="position" content="3"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books"&gt;
          &lt;span property="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction"&gt;
          &lt;span property="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;span property="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta property="position" content="3"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata">Microdata</h3>
<p>Here's an example in Microdata to support that breadcrumb:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books"&gt;
            &lt;span itemprop="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemscope itemtype="https://schema.org/WebPage"
           itemprop="item" itemid="https://example.com/books/sciencefiction"
           href="https://example.com/books/sciencefiction"&gt;
          &lt;span itemprop="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;span itemprop="name"&gt;Award winners&lt;/span&gt;
        &lt;meta itemprop="position" content="3" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books"&gt;
            &lt;span itemprop="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemscope itemtype="https://schema.org/WebPage"
           itemprop="item" itemid="https://example.com/books/sciencefiction"
           href="https://example.com/books/sciencefiction"&gt;
          &lt;span itemprop="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;span itemprop="name"&gt;Award winners&lt;/span&gt;
        &lt;meta itemprop="position" content="3" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="html">
      HTML
    </h3>
<p>Here's an example of an HTML breadcrumb block within the page as part of the visual design.</p>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol&gt;
      &lt;li&gt;
        &lt;a href="https://www.example.com/books"&gt;Books&lt;/a&gt;
      &lt;/li&gt;
      &lt;li&gt;
        &lt;a href="https://www.example.com/sciencefiction"&gt;Science Fiction&lt;/a&gt;
      &lt;/li&gt;
      &lt;li&gt;
        Award Winners
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="html_example">Multiple breadcrumb trail</h3>

<p>If there are multiple ways to navigate to a page on your site, you can specify multiple
  breadcrumb trails for a single page. Here's one breadcrumb trail that leads to a page
  for award winning books:</p>

<p><a href="https://www.example.com/books">Books</a> ›
<a href="https://www.example.com/books/sciencefiction">Science Fiction</a> ›
  Award Winners
</p>

<p>
  Here's the another breadcrumb trail that leads to the same page:
</p>

<p>
<a href="https://www.example.com/literature">Literature</a> ›
  Award Winners</p>

<div>
<section>
<h3 id="json-ld_1">JSON-LD</h3>
<p>Here's the example JSON-LD that supports multiple breadcrumb trails:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [{
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Books",
        "item": "https://example.com/books"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Science Fiction",
        "item": "https://example.com/books/sciencefiction"
      },{
        "@type": "ListItem",
        "position": 3,
        "name": "Award Winners"
      }]
    },
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Literature",
        "item": "https://example.com/literature"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Award Winners"
      }]
    }]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [{
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Books",
        "item": "https://example.com/books"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Science Fiction",
        "item": "https://example.com/books/sciencefiction"
      },{
        "@type": "ListItem",
        "position": 3,
        "name": "Award Winners"
      }]
    },
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Literature",
        "item": "https://example.com/literature"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Award Winners"
      }]
    }]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_1">RDFa</h3>
<p>Here's the example RDFa that supports multiple breadcrumb trails:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books"&gt;
          &lt;span property="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction"&gt;
          &lt;span property="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction/awardwinners"&gt;
          &lt;span property="name"&gt;Award Winners&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="3"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/literature"&gt;
          &lt;span property="name"&gt;Literature&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;span property="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books"&gt;
          &lt;span property="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction"&gt;
          &lt;span property="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/books/sciencefiction/awardwinners"&gt;
          &lt;span property="name"&gt;Award Winners&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="3"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
    &lt;ol vocab="https://schema.org/" typeof="BreadcrumbList"&gt;
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;a property="item" typeof="WebPage"
            href="https://example.com/literature"&gt;
          &lt;span property="name"&gt;Literature&lt;/span&gt;&lt;/a&gt;
        &lt;meta property="position" content="1"&gt;
      &lt;/li&gt;
      ›
      &lt;li property="itemListElement" typeof="ListItem"&gt;
        &lt;span property="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta property="position" content="2"&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_1">Microdata</h3>
<p>Here's the example Microdata that supports multiple breadcrumb trails:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books"&gt;
            &lt;span itemprop="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemscope itemtype="https://schema.org/WebPage"
           itemprop="item" itemid="https://example.com/books/sciencefiction"
           href="https://example.com/books/sciencefiction"&gt;
          &lt;span itemprop="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books/sciencefiction/awardwinners"&gt;
          &lt;span itemprop="name"&gt;Award Winners&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="3" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/literature"&gt;
          &lt;span itemprop="name"&gt;Literature&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;span itemprop="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books"&gt;
            &lt;span itemprop="name"&gt;Books&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemscope itemtype="https://schema.org/WebPage"
           itemprop="item" itemid="https://example.com/books/sciencefiction"
           href="https://example.com/books/sciencefiction"&gt;
          &lt;span itemprop="name"&gt;Science Fiction&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/books/sciencefiction/awardwinners"&gt;
          &lt;span itemprop="name"&gt;Award Winners&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="3" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
    &lt;ol itemscope itemtype="https://schema.org/BreadcrumbList"&gt;
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;a itemprop="item" href="https://example.com/literature"&gt;
          &lt;span itemprop="name"&gt;Literature&lt;/span&gt;&lt;/a&gt;
        &lt;meta itemprop="position" content="1" /&gt;
      &lt;/li&gt;
      ›
      &lt;li itemprop="itemListElement" itemscope
          itemtype="https://schema.org/ListItem"&gt;
        &lt;span itemprop="name"&gt;Award Winners&lt;/span&gt;
        &lt;meta itemprop="position" content="2" /&gt;
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="html_1">
      HTML
    </h3>
<p>Here's an example of an HTML breadcrumb block within the page as part of the visual design.</p>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Award Winners&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;ol&gt;
      &lt;li&gt;
        &lt;a href="https://www.example.com/books"&gt;Books&lt;/a&gt;
      &lt;/li&gt;
      &lt;li&gt;
        &lt;a href="https://www.example.com/books/sciencefiction"&gt;Science Fiction&lt;/a&gt;
      &lt;/li&gt;
      &lt;li&gt;
        Award Winners
      &lt;/li&gt;
    &lt;/ol&gt;
    &lt;ol&gt;
      &lt;li&gt;
        &lt;a href="https://www.example.com/literature"&gt;Literature&lt;/a&gt;
      &lt;/li&gt;
      &lt;li&gt;
        Award Winners
      &lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h2 id="guidelines">Guidelines</h2>

<p>
  You must follow these guidelines to be eligible to appear with breadcrumbs in Google Search.
</p>

<aside>
<b>Warning:</b> If Google detects that some of the markup on your pages
  may be using techniques that are outside our structured data guidelines, your site may receive
  a <a href="https://support.google.com/webmasters/answer/2604824">manual action</a>.
</aside>

<ul>
<li>
<a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a>
</li>
</ul>

<p>
  We recommend providing breadcrumbs that represent a typical user path to a page, instead of
  mirroring the URL structure. It is not required to include a breadcrumb <code>ListItem</code>
  for the top level path (your site's domain or host name), nor for the page itself.
</p>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>To specify breadcrumbs, define a <code>BreadcrumbList</code> that contains at least two
<code>ListItems</code>. You must include the required properties for your content to be eligible
for display with breadcrumbs.</p>

<aside>Data-vocabulary.org markup is no longer
  eligible for Google rich result features. Learn more about
  <a href="https://developers.google.com/search/blog/2020/01/data-vocabulary">sunsetting support for data-vocabulary</a>.
</aside>

<h3 id="breadcrumb-list"><code>BreadcrumbList</code></h3>

<p><code>BreadcrumbList</code> is the container item that holds all elements in the list. The
  full definition of <code>BreadcrumbList</code> is available at
  <a href="https://schema.org/BreadcrumbList">schema.org/BreadcrumbList</a>.
  The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>itemListElement</code></td>
<td><p><code><a href="https://schema.org/ListItem">ListItem</a></code></p>
<p>An array of breadcrumbs listed in a specific order. Specify each breadcrumb with a
          <a href="https://developers.google.com#list-item"><code>ListItem</code></a>. For example:</p>
<devsite-code><pre>{
"@context": "https://schema.org",
"@type": "BreadcrumbList",
  "itemListElement": [{
    "@type": "ListItem",
    "position": 1,
    "name": "Books",
    "item": "https://example.com/books"
  },{
    "@type": "ListItem",
    "position": 2,
    "name": "Authors",
    "item": "https://example.com/books/authors"
  },{
    "@type": "ListItem",
    "position": 3,
    "name": "Ann Leckie",
    "item": "https://example.com/books/authors/annleckie"
  }]
}</pre></devsite-code></td>
</tr>
</tbody>
</table>

<h3 id="list-item"><code>ListItem</code></h3>

<p><code>ListItem</code> contains details about an individual item in the list. The full
  definition of <code>ListItem</code> is available at
  <a href="https://schema.org/ListItem">schema.org/ListItem</a>.
  The Google-supported properties are the following:
  </p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>item</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code> or a
          subtype of <code><a href="https://schema.org/Thing">Thing</a></code></p>
<p>The URL to the webpage that represents the breadcrumb. There are two ways to specify
            <code>item</code>:</p>
<ul>
<li><code>URL</code>: Specify the URL of the page. For example:
              <devsite-code><pre>"item": "https://example.com/books"</pre></devsite-code>
</li>
<li><code>Thing</code>: Use an id to specify the URL based on the markup format
                you're using:
                <ul>
<li><b>JSON-LD</b>: Use <code>@id</code> to specify the URL.</li>
<li><b>Microdata</b>: You can use <code>href</code> or <code>itemid</code>
                    to specify the URL.</li>
<li><b>RDFa</b>: You can use <code>about</code>, <code>href</code>,
                    or <code>resource</code> to specify the URL.</li>
</ul>
</li>
</ul>
<p>
            If the breadcrumb is the last item in the breadcrumb trail, <code>item</code> is not
            required. If <code>item</code> isn't included for the last item, Google uses the URL
            of the containing page.
          </p>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The title of the breadcrumb displayed for the user. If you're using a
          <code>Thing</code> with a <code>name</code> instead of a <code>URL</code> to specify <code>item</code>, then <code>name</code> is not required.</p></td>
</tr>
<tr>
<td><code>position</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The position of the breadcrumb in the breadcrumb trail. Position 1 signifies
        the beginning of the trail.</p></td>
</tr>
</tbody>
</table>

<h2 id="monitor">Monitor rich results with Search Console</h2>

<p>
   Search Console is a tool that helps you monitor how your pages perform in Google Search.
   You don't have to sign up for Search Console to be included in Google Search results,
   but it can help you understand and improve how Google sees your site. We
   recommend checking Search Console in the following cases:
  <ol>
<li><a href="https://developers.google.com#after-deploying">After deploying structured data for the first time</a></li>
<li><a href="https://developers.google.com#after-releasing">After releasing new templates or updating your code</a></li>
<li><a href="https://developers.google.com#analyzing-periodically">Analyzing traffic periodically</a></li>
</ol>

<h3 id="after-deploying">
    After deploying structured data for the first time
  </h3>
<p>
    After Google has indexed your pages, look for issues using the relevant
    <a href="https://support.google.com/webmasters/answer/7552505">Rich result status report</a>.
    Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues
    in your structured data:</p>
<ol>
<li><a href="https://developers.google.com#troubleshooting">Fix the invalid items</a>.</li>
<li><a href="https://support.google.com/webmasters/answer/9012289#test_live_page">Inspect a live URL</a> to check if the issue persists.</li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Request validation</a> using the status report.</li>
</ol>
<h3 id="after-releasing">
    After releasing new templates or updating your code
  </h3>
     When you make significant changes to your website, monitor for increases in structured data invalid items.
  <ul>
<li>If you see an <b>increase in invalid items</b>, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing
    template in a new and bad way.</li>
<li>If you see a <b>decrease in valid items</b> (not matched by an increase in invalid items), perhaps you are
      no longer embedding structured data in your pages. Use the <a href="https://support.google.com/webmasters/answer/9012289">
      URL Inspection tool</a> to learn what is causing the issue.</li>
</ul>
<h3 id="analyzing-periodically">
    Analyzing traffic periodically
  </h3>
    Analyze your Google Search traffic using the <a href="https://support.google.com/webmasters/answer/7576553">Performance Report</a>.
      The data will show you how often your page appears as a rich result in Search, how often users click on it and what is
      the average position you appear on search results. You can also automatically pull these
      results with the <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/how-tos/search_analytics">Search Console API</a>.

  <h2 id="troubleshooting">Troubleshooting</h2>
<p>
    If you're having trouble implementing or debugging structured data, here are some resources that
    may help you.
  </p>
<ul>
<li>If you're using a content management system (CMS) or someone else is taking care of your site,
      ask them to help you. Make sure to forward any Search Console message that details the issue to them.</li>
<li>Google does not guarantee that features that consume structured data will show up in search results.
      For a list of common reasons why Google may not show your content in a rich result, see the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General Structured Data Guidelines</a>.</li>
<li>You might have an error in your structured data. Check the
      <a href="https://support.google.com/webmasters/answer/13300873">list of structured data errors</a>
      and the <a href="https://support.google.com/webmasters/answer/9166415">Unparsable structured data report</a>.</li>
<li>If you received a structured data manual action against your page, the structured data on
      the page will be ignored (although the page can still appear in Google Search results). To fix
      <a href="https://support.google.com/webmasters/answer/9044175#zippy=%2Cstructured-data-issue">structured data issues</a>, use the <a href="https://support.google.com/webmasters/answer/9044175">Manual Actions report</a>.
    </li>
<li>Review the <a href="https://developers.google.com#guidelines">guidelines</a> again to identify if your content isn't compliant
      with the guidelines. The problem can be caused by either spammy content or spammy markup usage.
        However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to
        identify these issues.
    </li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Troubleshoot missing rich results / drop in total rich results</a>.</li>
<li>Allow time for re-crawling and re-indexing. Remember that it may take several days after
      publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the
      <a href="https://developers.google.com/search/help/crawling-index-faq">Google Search crawling and indexing FAQ</a>.
    </li>
<li>Post a question in the <a href="https://support.google.com/webmasters/community">Google Search Central forum</a>.</li>
</ul>
<devsite-hats-survey></devsite-hats-survey>
</p>
