---
source: "https://developers.google.com/search/docs/appearance/enable-web-stories"
title: "Enable Web Stories on Google"
last_updated: "2026-06-09 UTC"
fetched_at: "2026-06-19"
---

# Enable Web Stories on Google

> Source: https://developers.google.com/search/docs/appearance/enable-web-stories
> Last updated: 2026-06-09 UTC
> Fetched: 2026-06-19

<img alt="An illustration of a Web Story in Google Search results" src="https://developers.google.com/static/search/docs/images/web-stories-single-result.png"/>

<p>
  Web Stories are a web-based version of the popular "Stories" format that blend video, audio,
  images, animation and text to create a dynamic consumption experience. This visual format
  lets you explore content at your own pace by tapping through it, or swiping from one piece of
  content to the next.
</p>

<p>
  This guide explains how to make your Web Stories eligible to appear on Google Search (including
  <a href="https://developers.google.com/search/docs/appearance/google-discover">Discover</a>).
</p>

<aside>If you're a creator, check out
  <a href="https://amp.dev/about/stories">these resources on creating stories</a>,
  without any coding involved.</aside>

<p>
  Here's an overview of how to enable Web Stories on Google:
</p>

<ol>
<li><a href="https://developers.google.com#create">Create the Web Story</a>.</li>
<li><a href="https://developers.google.com#valid-amp">Make sure the Web Story is valid AMP</a>.</li>
<li><a href="https://developers.google.com#metadata">Verify the metadata</a>.</li>
<li><a href="https://developers.google.com#indexed">Check if the Web Story is indexed</a>.</li>
<li>Follow the <a href="https://developers.google.com/search/docs/guides/web-stories-content-policy">Web Story Content Policies</a>.</li>
</ol>

<h2 id="feature-availability">
  Feature availability
</h2>

<p>
  Web Stories can appear as a single result on Google Search, which is available in all
  regions and languages where Google Search is available.
</p>

<p>
  In the Discover feed, Web Stories can appear as a single card where you can tap through the
  story. While this appearance is available in all regions and languages where Google Discover is
  available, it's most likely to appear in the United States, India, and Brazil.
</p>

<h2 id="create">Create the Web Story</h2>

<p>
  Web Stories are web pages under the hood and must follow the same guidelines and best practices
  that apply to publishing regular web pages. There are two ways to get started:
</p>

<ul>
<li>Pick one of several <a href="https://amp.dev/documentation/tools/stories/">Story editor tools</a> to start creating stories without any coding involved.</li>
<li>If you have engineering resources, you can
    <a href="https://amp.dev/about/stories">get started with AMP</a>. To ensure
    your Web Story renders appropriately, we suggest using
    <a href="https://developers.google.com/web/tools/chrome-devtools/device-mode#device">Chrome Developer Tools</a>
    to simulate different device sizes and formats.</li>
</ul>

<p>
  To ensure a smooth process, review the <a href="https://developers.google.com/search/docs/guides/web-stories-creation-best-practices">Best practices for creating Web Stories</a>.
</p>

<h2 id="valid-amp">Make sure the Web Story is valid AMP</h2>

<p>
  After you've developed the story, make sure the Web Story is valid AMP. A valid AMP story is
  one that adheres to various <a href="https://amp.dev/documentation/guides-and-tutorials/learn/webstory_technical_details/">AMP specifications</a>. This allows the Story to be served via the AMP cache and ensures performance and the best experience for your users. You can use the following tools ensure that your Web Story is valid AMP:
</p>

<ul>
<li><a href="https://search.google.com/test/amp">Web Stories Google Test
    Tool</a>: Check that the Web Story is valid.</li>
<li><a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>: Check
    that the Web Story is valid AMP and the Google indexing status of a URL.</li>
<li><a href="https://github.com/ampproject/amp-toolbox/tree/main/packages/linter">AMP Linter</a>:
    Validate Web Stories during development via command line.</li>
</ul>

<h2 id="metadata">Verify metadata </h2>

<p>
  For your Web Stories to be eligible to appear on Google Search or Google Discover experiences,
  supply the necessary metadata to surface the Web Story in the preview.
</p>

<ol>
<li>Refer to the <a href="https://amp.dev/documentation/components/amp-story/#metadata-guidelines">full
    list of metadata</a>.
  <li>Verify that your Web Story preview appears correctly in the <a href="https://search.google.com/test/amp">Web Stories Google Test Tool</a>.</li>
</li></ol>

<p>
  Remember that the following fields are required on every Web Story: <code>publisher-logo-src</code>,
  <code>poster-portrait-src</code>, <code>title</code>, and <code>publisher</code>.
</p>

<img alt="Remember that the following fields are required on every Web Story: publisher-logo-src, poster-portrait-src, title, and publisher." src="https://developers.google.com/static/search/docs/images/web-stories-fields.png"/>

<h2 id="indexed">Check if the Web Story is indexed </h2>

<p>
  Check to see if Google Search has indexed your Web Story. Use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
  to submit individual URLs or review status using
  <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">Page Indexing report</a>
  or
  <a href="https://support.google.com/webmasters/answer/7440203">Sitemaps report</a>.
  If your Web Story isn't indexed:
</p>

<ol>
<li>To make it easier for Google to discover your Web Story, link to your Web Stories from
    your site or add your Web Story URL to your sitemap.</li>
<li>All Web Stories must be canonical. Make sure that each Web Story has a
    <a href="https://amp.dev/documentation/guides-and-tutorials/optimize-and-measure/discovery/"><code>link rel="canonical"</code></a>
    to itself. For example: <code>&lt;link rel="canonical" href="https://www.example.com/url/to/webstory.html"&gt;</code>
<aside>If there are multiple versions of the same story in different
      languages, make sure to <a href="https://developers.google.com/search/docs/specialty/international/localized-versions">tell Google about localized versions</a>.
    </aside>
</li>
<li>Check to make sure the Web Story URL isn't
    <a href="https://developers.google.com/search/docs/crawling-indexing">blocked to Googlebot</a> via robot.txt or the
    <code>noindex</code> tag. </li>
</ol>

<devsite-hats-survey></devsite-hats-survey>
