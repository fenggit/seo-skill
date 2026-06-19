---
source: "https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page"
title: "Remove images hosted on your site from search results"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Remove images hosted on your site from search results

> Source: https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<aside>
  Trying to <b>remove images of yourself</b>? See
  <a href="https://support.google.com/websearch/troubleshooter/3111061">Remove your personal information from Google</a>
  instead.
</aside>

<h2 id="for-emergency-image-removal">For emergency image removal</h2>

<p>
  To quickly remove images hosted on your site from Google's search results, use the
  <a href="https://support.google.com/webmasters/answer/9689846#zippy=%2Cimage-url">Removals tool</a>.
  Keep in mind that unless you also remove the images from your site or otherwise block the images
  as described in the <a href="https://developers.google.com#non-emergency-image-removal">non-emergency image removal section</a>,
  the images may resurface in Google's search results once the removal request expires.
</p>

<h2 id="non-emergency-image-removal">For non-emergency image removal</h2>

<p>
  There are two ways to remove images from your site from Google's search results:
</p>

<ul>
<li><a href="https://developers.google.com#robotstxt">robots.txt disallow rules</a></li>
<li>
<a href="https://developers.google.com#noindex">The <code>noindex</code> <code>X-Robots-Tag</code> HTTP header</a>
</li>
</ul>

<p>
  The two methods have the same effect, choose the method that is more convenient for your site.
  Keep in mind that Googlebot has to crawl the URLs to extract the HTTP headers, so implementing
  both methods at the same time doesn't make sense.
</p>

<p>
  If you don't have access to the site that's hosting your images (for example a CDN) or your CMS
  doesn't provide a way to block images with the <code>noindex</code> <code>X-Robots-Tag</code> HTTP
  header or robots.txt, you might need to delete the images altogether from your site.
</p>

<h3 id="robotstxt">Remove images using robots.txt rules</h3>

<p>
  To prevent images from your site appearing in Google's search results, add a
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a> file to the root of the
  site that hosts the image, for example <code>https://yoursite.example.com/robots.txt</code>. While
  it takes longer to remove an image from Google's search results using robots.txt rules than it
  does to use the Removals tool, it gives you more flexibility and control through the use of
  wildcards or subpath blocking. It also applies to all search engines, whereas the Removals tool
  only applies to Google.
</p>

<p>
  For example, if you want Google to exclude the <code>dogs.jpg</code> image that appears on your
  site at <code>yoursite.example.com/images/dogs.jpg</code>, add the following to your robots.txt
  file:
</p>

<devsite-code><pre>
User-agent: Googlebot-Image
Disallow: /images/dogs.jpg</pre></devsite-code>

<p>
  The next time Google crawls the <code>dogs.jpg</code> image, we'll see this rule and drop your
  image from our search results.
</p>

<p>
  Rules may include
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt#url-matching-based-on-path-values">special characters</a>
  for more flexibility and control. Specifically, the <code>*</code> character matches any sequence
  of characters which lets you to match multiple image paths with one rule.
</p>

<p>
  To remove multiple images on your site from Google's index, add a <code>disallow</code> rule for
  each image, or if the images share a common pattern such as a suffix in the filename, use a
  the <code>*</code> character in the filename. For example:
</p>

<devsite-code><pre>
User-agent: Googlebot-Image
# Repeated 'disallow' rules for each image:
Disallow: /images/dogs.jpg
Disallow: /images/cats.jpg
Disallow: /images/llamas.jpg

# Wildcard character in the filename for
# images that share a common suffix. For example,
#   animal-picture-UNICORN.jpg and
#   animal-picture-SQUIRREL.jpg
# in the "images" directory
# will be matched by this pattern.
Disallow: /images/animal-picture-*.jpg</pre></devsite-code>

<p>
  To remove all the images on your site from our index, place the following rule in your robots.txt
  file:
</p>

<devsite-code><pre>
User-agent: Googlebot-Image
Disallow: /</pre></devsite-code>

<p>
  To remove all files of a specific file type (for example, to include <code>.jpg</code> but not
  <code>.gif</code> images), you'd use the following robots.txt entry:
</p>

<devsite-code><pre>
User-agent: Googlebot-Image
Disallow: /*.gif$</pre></devsite-code>

<p>
  By specifying <code>Googlebot-Image</code> as the <code>User-agent</code>, the images will be
  excluded from Google Images. If you would like to exclude the images from all Google searches
  (including Google Search and Google Images), specify the <code>Googlebot</code> user agent.
</p>

<h3 id="noindex">
  Remove images with the <code>noindex</code> <code>X-Robots-Tag</code> HTTP header
</h3>

<p>
  Alternatively, you can remove images hosted on your site from Google's search results by
  adding the <code>noindex</code> <code>X-Robots-Tag</code> to the HTTP response headers of the
  images you want to remove. In this case you must allow crawling the image URLs in order for
  Googlebot to be able to extract the <code>noindex</code> rule. To implement the
  <code>noindex</code> <code>X-Robots-Tag</code> HTTP response header,
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#xrobotstag-implementation">follow our documentation about <code>noindex</code></a>.
</p>

<p>
  Note that adding the <code>noimageindex</code> robots tag to a particular page will also prevent
  that images embedded in that page from getting indexed. However, if the same images also appear in
  other pages, they might get indexed through those pages. To make sure a particular image is
  blocked no matter where it appears, use the <code>noindex</code> <code>X-Robots-Tag</code> HTTP
  response header.
</p>

<h2 id="how-do-i-remove-images-from-properties-that-i-dont-own">How do I remove images from properties that I don't own?</h2>

<p>
  See the
  <a href="https://support.google.com/websearch/answer/4628134">Google Search help documentation on how to remove an image from search results</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
