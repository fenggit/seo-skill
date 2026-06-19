---
source: "https://developers.google.com/search/docs/crawling-indexing/amp/enhance-amp"
title: "Enhance AMP content for Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Enhance AMP content for Google Search

> Source: https://developers.google.com/search/docs/crawling-indexing/amp/enhance-amp
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      You can enhance your <a href="https://developers.google.com/amp">AMP</a> content for Google
      Search by creating a basic AMP page, adding structured data, monitoring your pages, and
      practicing with codelabs.
    </p>

<h2 id="create-basic-amp">Create a basic AMP page</h2>

<ol>
<li>
<a href="https://www.ampproject.org/docs/get_started/create">Create your first AMP page</a>.
      </li>
<li>
        Follow the <a href="https://developers.google.com/search/docs/crawling-indexing/amp">Google Search guidelines for AMP pages</a>.
      </li>
<li>
        Make your content
        <a href="https://www.ampproject.org/docs/guides/discovery">discoverable by linking your pages</a>.
        For crawling and indexing, Google Search requires that an AMP page links to a
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical page</a>. The
        canonical page can be either a non-AMP version of the page or it can be the AMP page itself. For
        more information, see the
        <a href="https://developers.googleblog.com/2017/02/whats-in-amp-url.html">What's in an AMP URL?</a>
        developer blog post.
      </li>
<li>
        Ensure that users can experience the same content and complete the same actions on AMP pages as
        on the corresponding canonical pages, where possible.
      </li>
<li>
        Use the <a href="https://search.google.com/test/amp">AMP Test Tool</a> to ensure that your page
        meets the Google Search requirements for a valid AMP HTML document.
      </li>
<li>
        Use the same
        <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data markup</a> across both the
        canonical and AMP pages.
      </li>
<li>
        Apply common content best practices:
        <ol>
<li>Make sure that your <a href="https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt">robots.txt file</a> doesn't
            block your AMP page.
            Use <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag">robots <code>meta</code> tags,
            <code>data-nosnippet</code>, and <code>X-Robots-Tag</code></a> where appropriate.
          </li>
<li>
            Follow the guidelines for
            <a href="https://developers.google.com/search/docs/specialty/international/localized-versions">hreflang for language and regional URLs</a>.
            For AMP specific examples, see
            <a href="https://amp.dev/documentation/examples/guides/internationalization/">Internationalization</a>.
          </li>
</ol>
</li>
</ol>

<h2 id="create-amp-using-cms">Create an AMP page using a CMS</h2>

<p>If you serve your web content through a Content Management System (CMS), you can
use an existing CMS plugin (such as for <a href="https://wordpress.org/plugins/amp/">WordPress</a>, <a href="https://www.drupal.org/project/amp">Drupal</a>, or Joomla) or implement
custom functionality in your CMS to generate AMP content. If you intend to
customize your CMS, follow these guidelines in addition to <a href="https://developers.google.com#create-basic-amp">Create a basic AMP page</a>:
</p>

<ul>
<li>Consider how AMP HTML files will fit your site's URL path scheme. If you're generating an AMP
  page in addition to a canonical non-AMP page, we recommend choosing one of the following URL schemes:
  <ul>
<li>https://www.example.com/myarticle/amp</li>
<li>https://www.example.com/myarticle.amp.html</li>
</ul>
</li>
<li>Develop a structured data markup template. Here are some guidelines:
  <ul>
<li>Construct the template based on the requirements for the type of content
you are publishing.</li>
<li>Refer to <a href="https://github.com/ampproject/amphtml/tree/main/examples/metadata-examples">AMP Project metadata examples</a> for sample templates for recipes, articles, videos, and reviews.</li>
</ul>
</li>
</ul>

<h2 id="optimize">Optimize for rich results</h2>

<p>
You can use structured data to enhance the appearance of your page in search results. AMP pages with
  structured data can appear as a <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">rich result</a>,
  like the Top stories carousel or host carousel.</p>

<ol>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">Implement structured data</a>.</li>
<li>Verify that your structured data parses correctly by using the <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.</li>
<li>Verify your complete AMP for Google Search by using the <a href="https://search.google.com/test/amp">AMP Test Tool</a>.</li>
</ol>

<h2 id="monitor">Monitor and improve your pages</h2>

<p>
Periodically check all of your AMP pages by monitoring the following reports:
</p>

<ul>
<li><a href="https://search.google.com/search-console/amp">AMP status report</a>: Catch site
  templating and other site-wide implementation issues that can affect large numbers of your AMP
  pages.</li>
<li><a href="https://support.google.com/webmasters/answer/7552505">Rich result status reports</a>:
  Identify problems with your structured data and opportunities to provide additional structured
  data.</li>
</ul>

<p>
If you need to immediately update the Google AMP Cache to serve the latest
version of your content, refer to <a href="https://developers.google.com/amp/cache/update-ping">Update AMP
Content</a>.
</p>

<p>If you need to stop serving your AMP pages from Google Search results, follow <a href="https://developers.google.com/search/docs/crawling-indexing/amp/remove-amp">Remove AMP from Google Search results</a>.
</p>

<h2 id="practice">Practice with codelabs</h2>

<p>
Here are some codelabs to practice building AMP pages for Google Search:
</p>

<ul>
<li>Learn how to build AMP pages with the <a href="https://codelabs.developers.google.com/codelabs/accelerated-mobile-pages-foundations/">AMP
foundations codelab.</a></li>
<li>Add features like analytics, video embedding, social media integration, and
image carousels to your AMP pages with the <a href="https://codelabs.developers.google.com/codelabs/accelerated-mobile-pages-advanced/#0">Advanced concepts codelab.</a></li>
<li>Build a <a href="https://developers.google.com/codelabs/amp-beautiful-interactive-canonical#0">beautiful, interactive, and canonical AMP pages codelab</a> that incorporates many AMP
features and extended components.</li>
<li>Use AMP components to build a <a href="https://developers.google.com/web/progressive-web-apps">PWA</a>
experience with the <a href="https://amp.dev/documentation/guides-and-tutorials/integrate/integrate-with-apps/">AMP+PWA codelab</a>.</li>
</ul>

<h2 id="resources">Resources</h2>

<p>Now that you've created your AMP pages, here are some resources for learning more about other Google
  product integrations for AMP:</p>

<ul>
<li>Learn how to <a href="https://support.google.com/adsense/answer/7183212">Create AMP ad
units.</a></li>
<li>Learn how to <a href="https://support.google.com/dfp_premium/topic/7178122">monetize your AMP pages</a>.</li>
<li>Use <a href="https://support.google.com/tagmanager/answer/9205783">Google Tag
Manager</a> to optimize and measure marketing initiatives.</li>
<li>Add <a href="https://developers.google.com/analytics/devguides/collection/amp-analytics">analytics to your AMP pages</a> to track user interactions with built-in Google Analytics
support.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
