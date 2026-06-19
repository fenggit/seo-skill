---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps"
title: "Image sitemaps"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Image sitemaps

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Image sitemaps are a way of telling Google about other images on your site, especially those that
  we might not otherwise find (such as images your site reaches with JavaScript code). You can
  create a separate image sitemap or add image sitemap tags to your existing sitemap; either
  approach is equally fine for Google.
</p>

<p>
  Image sitemaps are based on generic sitemaps so the
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines">general sitemap best practices</a>
  also apply to image sitemaps. We also recommend that you follow the
  <a href="https://developers.google.com/search/docs/appearance/google-images">general best practices for publishing images</a>.
</p>

<h2 id="example-image-sitemap">Example image sitemap</h2>

<p>
  The following example shows a regular sitemap with image sitemap extension, with two
  <code>&lt;url&gt;</code> elements:
</p>

<ul>
<li><code>https://example.com/sample1.html</code>, which contains two images</li>
<li><code>https://example.com/sample2.html</code>, which contains one image</li>
</ul>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"&gt;
  &lt;url&gt;
    &lt;loc&gt;https://example.com/sample1.html&lt;/loc&gt;
    &lt;image:image&gt;
      &lt;image:loc&gt;https://example.com/image.jpg&lt;/image:loc&gt;
    &lt;/image:image&gt;
    &lt;image:image&gt;
      &lt;image:loc&gt;https://example.com/photo.jpg&lt;/image:loc&gt;
    &lt;/image:image&gt;
  &lt;/url&gt;
  &lt;url&gt;
    &lt;loc&gt;https://example.com/sample2.html&lt;/loc&gt;
    &lt;image:image&gt;
      &lt;image:loc&gt;https://example.com/picture.jpg&lt;/image:loc&gt;
    &lt;/image:image&gt;
  &lt;/url&gt;
&lt;/urlset&gt;</pre></devsite-code>

<h2 id="image-sitemap-reference">Image sitemap reference</h2>

<p>
  The <code>image</code> tags are defined in the Image Sitemaps namespace:
  <a href="http://www.google.com/schemas/sitemap-image/1.1"><code>http://www.google.com/schemas/sitemap-image/1.1</code></a>
</p>

<p>
  To make sure Google can use your image sitemap, you must use the following required tags:
</p>

<table>
<tbody>
<tr>
<th>Required tags</th>
</tr>
<tr>
<td><code>&lt;image:image&gt;</code></td>
<td>
        Encloses all information about a single image. Each <code>&lt;url&gt;</code> tag can
        contain up to 1,000 <code>&lt;image:image&gt;</code> tags.
      </td>
</tr>
<tr>
<td><code>&lt;image:loc&gt;</code></td>
<td>
<p>The URL of the image.</p>
<p>
          In some cases, the image URL may not be on the same domain as your main site. This is
          fine, as long as you verify both domains in Search Console. If, for example, you use
          a content delivery network such as Google Sites to host your images, make sure that
          the hosting site is verified in Search Console. In addition, make sure that your
          <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a> file doesn't
          disallow the crawling of any content you want indexed.
        </p>
</td>
</tr>
</tbody>
</table>

<devsite-expandable>
<h3 id="deprecated-tags-and-attributes">Deprecated tags and attributes</h3>
<p>
    We removed the following tags and attributes from our documentation:
    <code>&lt;image:caption&gt;</code>, <code>&lt;image:geo_location&gt;</code>,
    <code>&lt;image:title&gt;</code>, <code>&lt;image:license&gt;</code>. See the
    <a href="https://developers.google.com/search/blog/2022/05/spring-cleaning-sitemap-extensions">deprecation announcement</a>
    for more information.
  </p>
</devsite-expandable>

<h2 id="troubleshooting">Troubleshooting sitemaps</h2>

<p>
      If you're having trouble with your sitemap, you can investigate the errors with Google Search Console.
      See Search Console's
      <a href="https://support.google.com/webmasters/answer/7451001#errors">sitemaps troubleshooting guide</a>
      for help.
    </p>

<devsite-recommendations>
<h2 id="additional-resources">
    Additional resources
  </h2>
<p>
    Want to learn more? Check out the following resources:
  </p>
<ul>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#addsitemap">Submit your sitemap to Google</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions">Learn how to combine sitemap extensions</a>
</li>
</ul>
</devsite-recommendations>

<devsite-hats-survey></devsite-hats-survey>
