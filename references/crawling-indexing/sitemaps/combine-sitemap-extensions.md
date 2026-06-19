---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions"
title: "How to combine sitemap extensions"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# How to combine sitemap extensions

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Sitemap extensions are a great way to tell Google about the different kinds of content and
  their metadata that you're using on your site. Often the content on your pages may fit into
  multiple kinds of extensions; for example, you might be publishing news articles that embed
  images and videos. Additionally, your pages may be localized as well, which might mean that
  you could add <code>hreflang</code> annotations for your localized pages.
</p>

<h2 id="namespaces">Namespaces</h2>

<p>
  For each sitemap extension that you want to use in a sitemap you need to specify the
  respective namespace that declares the tags the extension supports. This is done with the
  <code>xmlns</code> attribute of the <code>urlset</code> tag. The namespaces for the sitemap
  extensions Google supports are:
</p>

<table>
<tr><th>Extension tags and their namespace definitions</th></tr>
<tr>
<td><code>image:</code></td>
<td>
<a href="http://www.google.com/schemas/sitemap-image/1.1"><code>http://www.google.com/schemas/sitemap-image/1.1</code></a>
</td>
</tr>
<tr>
<td><code>news:</code></td>
<td>
<a href="http://www.google.com/schemas/sitemap-news/0.9"><code>http://www.google.com/schemas/sitemap-news/0.9</code></a>
</td>
</tr>
<tr>
<td><code>video:</code></td>
<td>
<a href="http://www.google.com/schemas/sitemap-video/1.1"><code>http://www.google.com/schemas/sitemap-video/1.1</code></a>
</td>
</tr>
<tr>
<td><code>xhtml:</code> (for <code>hreflang</code>)</td>
<td>
<a href="http://www.w3.org/1999/xhtml"><code>http://www.w3.org/1999/xhtml</code></a>
</td>
</tr>
</table>

<h3 id="declaring-multiple-namespaces">Declaring multiple namespaces</h3>

<p>
  To declare multiple namespaces, add the respective namespace references to your sitemap as
  described in the documentation of the respective extensions. Here's an example that shows how
  to add the news, video, and xhtml (for <code>hreflang</code>) extensions to a sitemap:
</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
           xmlns:news="http://www.google.com/schemas/sitemap-news/0.9"
           xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"
           xmlns:xhtml="http://www.w3.org/1999/xhtml"&gt;
  &lt;url&gt;
&lt;!-- rest of the sitemap --&gt;</pre></devsite-code>

<h2 id="combining-sitemap-extensions">Combining sitemap extensions</h2>

<p>
  Once you declared the namespaces, follow the implementation details from the respective sitemap
  extension documentation you're going to use.
</p>

<ul>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">Image sitemap</a></li>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">News sitemap</a></li>
<li><a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">Video sitemap</a></li>
<li>
<a href="https://developers.google.com/search/docs/specialty/international/localized-versions#sitemap"><code>hreflang</code></a>
</li>
</ul>

<p>
  To combine extensions, add the tags from whatever sitemap extensions you're using, one after the
  other, to the appropriate <code>&lt;url&gt;</code> tag, as described in each sitemap extension's
  documentation.
</p>

<p>
  For example, to add news, video, and xhtml (<code>hreflang</code>) extensions to a sitemap:
</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    xmlns:news="http://www.google.com/schemas/sitemap-news/0.9"
    xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"
    xmlns:xhtml="http://www.w3.org/1999/xhtml"&gt;
  &lt;url&gt;
    &lt;loc&gt;https://www.example.com/english/page.html&lt;/loc&gt;
    &lt;!-- Starting with the news extension tags --&gt;
    &lt;news:news&gt;
      &lt;news:publication&gt;
        &lt;news:name&gt;The Example Times&lt;/news:name&gt;
        &lt;news:language&gt;en&lt;/news:language&gt;
      &lt;/news:publication&gt;
      &lt;news:publication_date&gt;2008-12-23&lt;/news:publication_date&gt;
      &lt;news:title&gt;Companies A, B in Merger Talks&lt;/news:title&gt;
    &lt;/news:news&gt;
    &lt;!-- Next we add video extension tags --&gt;
    &lt;video:video&gt;
      &lt;video:thumbnail_loc&gt;https://www.example.com/thumbs/123.jpg&lt;/video:thumbnail_loc&gt;
      &lt;video:title&gt;Lizzi is painting the wall&lt;/video:title&gt;
      &lt;video:description&gt;
        Gary is watching the paint dry on the wall Lizzi painted.
      &lt;/video:description&gt;
      &lt;video:player_loc&gt;
        https://player.example.com/video/987654321
      &lt;/video:player_loc&gt;
    &lt;/video:video&gt;
    &lt;!-- And finally the xhtml tags for hreflang --&gt;
    &lt;xhtml:link
                rel="alternate"
                hreflang="de"
                href="https://www.example.de/deutsch/page.html"/&gt;
    &lt;xhtml:link
                rel="alternate"
                hreflang="de-ch"
                href="https://www.example.de/schweiz-deutsch/page.html"/&gt;
    &lt;xhtml:link
                rel="alternate"
                hreflang="en"
                href="https://www.example.com/english/page.html"/&gt;
  &lt;/url&gt;
&lt;!-- Add more &lt;url&gt; tags --&gt;</pre></devsite-code>

<p>
  The order of the extension in the sitemap is irrelevant after the <code>&lt;loc&gt;</code>
  tag. Keep in mind the
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines">general sitemap best practices</a>,
  especially the file size limits. Combining sitemap extensions increases the file size of your
  sitemap significantly.
</p>

<h2 id="troubleshooting">Troubleshooting sitemaps</h2>

<p>
      If you're having trouble with your sitemap, you can investigate the errors with Google Search Console.
      See Search Console's
      <a href="https://support.google.com/webmasters/answer/7451001#errors">sitemaps troubleshooting guide</a>
      for help.
    </p>

<devsite-hats-survey></devsite-hats-survey>
