---
source: "https://developers.google.com/search/docs/appearance/google-images"
title: "Google image SEO best practices"
last_updated: "2026-03-02 UTC"
fetched_at: "2026-06-19"
---

# Google image SEO best practices

> Source: https://developers.google.com/search/docs/appearance/google-images
> Last updated: 2026-03-02 UTC
> Fetched: 2026-06-19

<p>
  Google provides several Search features and products that help users visually discover information
  on the web, such as the
  <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result-image">text result images</a>,
  Google Discover,
  and Google Images. While each feature and product looks different, the general recommendations
  for getting images to appear in them is the same.
</p>

<img alt="An illustration that shows images in Google search results, the images tab, and Discover" src="https://developers.google.com/static/search/docs/images/images-on-google.png"/>

<p>
  You can optimize your images to appear in Google's search results by following these best
  practices:
</p>

<ol>
<li><a href="https://developers.google.com#discover-images">Help us discover and index your images</a></li>
<li><a href="https://developers.google.com#optimize-landing-page">Optimize the image landing pages</a></li>
</ol>

<h2 id="discover-images">Help us discover and index your images</h2>

<p>
  The <a href="https://developers.google.com/search/docs/essentials/technical">technical requirements</a> for getting your
  content in Google's search results applies to images too. Since images are a substantially
  different format compared to HTML, it means there are additional requirements for getting images
  indexed; for example, finding the images on your site is different, and the presentation of the
  images also influences whether an image is indexed at all, and for the right keywords.
</p>

<h3 id="semantic-html">Use HTML image elements to embed images</h3>

<p>
  Using standard HTML image elements helps crawlers find and process images. Google can find images
  in <code>src</code> attribute of <code>&lt;img&gt;</code> element (even when it's a child of other elements,
  such as the <code>&lt;picture&gt;</code> element). Google doesn't index CSS images.
</p>

<p>
<b>Good:</b>
</p>

<blockquote>
&lt;img src="puppy.jpg" alt="A golden retriever puppy" /&gt;
</blockquote>

<p>
<b>Bad:</b>
</p>

<blockquote>
&lt;div style="background-image:url(puppy.jpg)"&gt;A golden retriever puppy&lt;/div&gt;
</blockquote>

<h3 id="use-an-image-sitemap">Use an image sitemap</h3>

<p>
  You can provide the URL of images we might not have otherwise discovered by
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">submitting an image sitemap</a>.
</p>

<p>
  Unlike regular sitemaps, you can include URLs from other domains in the
  <code>&lt;image:loc&gt;</code> elements of the image sitemaps. This lets you use CDNs (content
  delivery networks) to host images. If you're using a CDN, we encourage you to
  <a href="https://support.google.com/webmasters/answer/9008080">verify ownership</a>
  of the CDN's domain name in Search Console so that we can inform you of any crawl errors that we
  may find.
</p>

<h3 id="responsive-images">Responsive images</h3>

<p>
  Designing responsive web pages leads to better user experience, since people can access them
  across a plethora of device types. Refer to our
  <a href="https://web.dev/articles/responsive-images">guide to responsive images</a>
  to learn about the best practices for handling images on your website.
</p>

<p>
  Web pages use the <code>&lt;picture&gt;</code> element or the <code>srcset</code> attribute of an
  <code>img</code> element to specify responsive images. However, some browsers and crawlers don't
  understand these attributes. We recommend that you always specify a fallback URL using the
  <code>src</code> attribute.
</p>

<p>
  The <code>srcset</code> attribute allows specifying different versions of the same image,
  specifically for different screen sizes. For example:
</p>

<devsite-code><pre>&lt;img
  srcset="maine-coon-nap-320w.jpg 320w, maine-coon-nap-480w.jpg 480w, maine-coon-nap-800w.jpg 800w"
  sizes="(max-width: 320px) 280px, (max-width: 480px) 440px, 800px"
  src="maine-coon-nap-800w.jpg"
  alt="A watercolor illustration of a maine coon napping leisurely in front of a fireplace"&gt;</pre></devsite-code>

<p>
  The <code>&lt;picture&gt;</code> element is a container that is used to group different
  <code>&lt;source&gt;</code> versions of the same image. It offers a fallback approach so the
  browser can choose the right image depending on device capabilities, like pixel density and screen
  size. The <code>picture</code> element also comes in handy for using new image formats with
  built-in graceful degradation for clients that may not yet support the new formats.
</p>

<p>
  Per
  <a href="https://html.spec.whatwg.org/multipage/embedded-content.html#the-picture-element">section 4.8.1 of the HTML Standard</a>,
  make sure that you provide an <code>img</code> element as a fallback with a <code>src</code>
  attribute when using the <code>picture</code> element using the following format:
</p>

<devsite-code><pre>&lt;picture&gt;
  &lt;source type="image/svg+xml" srcset="pyramid.svg"&gt;
  &lt;source type="image/webp" srcset="pyramid.webp"&gt;
  &lt;img src="pyramid.png" alt="An 1800s oil painting of The Great Pyramid"&gt;
&lt;/picture&gt;</pre></devsite-code>

<h3 id="supported-image-formats">Use supported image formats</h3>

<p>
  Google Search supports images referenced in the <code>src</code> attribute of <code>img</code> in
  the following file formats:
  BMP, GIF, JPEG, PNG, WebP, SVG, and AVIF. It's also a good idea to have the
  extension of your filename match with the file type.
</p>

<p>
  You can also inline images as Data URIs. Data URIs provide a way to include a file, such as an
  image, inline by setting the <code>src</code> attribute of an <code>img</code> element as a
  Base64-encoded string using the following format:
</p>

<devsite-code><pre>&lt;img src="data:image/svg+xml;base64,[<i>data</i>]"&gt;</pre></devsite-code>

<p>
  While inlining images can reduce HTTP requests, carefully judge when to use them since it can
  considerably increase the size of the page. For more on this, refer to the
  <a href="https://web.dev/articles/responsive-images#inlining_pros_cons">section on the advantage and disadvantages of inlining images on our web.dev page</a>.
</p>

<h3 id="good-quality-photos optimize-for-speed">Optimize for speed and quality</h3>

<p>
  High-quality photos appeal to users more than blurry, unclear images. Also, sharp images are more
  appealing to users in the result thumbnail and can increase the likelihood of getting traffic from
  users. That said, images are often the largest contributor to overall page size, which can make
  pages slow and expensive to load. Make sure to apply the
  <a href="https://web.dev/fast#optimize-your-images">latest image optimization</a>
  and <a href="https://web.dev/learn/design">responsive image techniques</a>
  to provide a high quality and fast user experience.
</p>

<p>
  Analyze your site speed with
  <a href="https://pagespeed.web.dev/">PageSpeed Insights</a>
  and visit our
  <a href="https://web.dev/learn/performance/why-speed-matters">Why does speed matter?</a>
  to learn about best practices and techniques to improve website performance.
</p>

<h2 id="optimize-landing-page">Optimize the image landing pages</h2>

<p>
  While not immediately obvious, the content and metadata of the pages where an image is embedded
  can have a great influence on how and where the image may appear in Google's search results.
</p>

<h3 id="specify-preferred-image">Specify a preferred image with metadata</h3>

<p>
  Google's selection of an image preview is completely automated and takes into account a number
  of different sources to select which image on a given page is shown on Google (for example, a
  <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result-image">text result image</a>
  or the preview image in Discover).
</p>

<p>
  You can influence which image gets selected by providing your preferred image through one of the
  following metadata sources:
</p>

<ul>
<li>Specify the schema.org <a href="https://schema.org/primaryImageOfPage"><code>primaryImageOfPage</code></a>
     property with a <code>URL</code> or <code>ImageObject</code>.
    <devsite-code><pre>&lt;script type="application/ld+json"&gt;{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "url": "https://example.com/url",
  "primaryImageOfPage": "https://example.com/images/cat.png"
}&lt;/script&gt;</pre></devsite-code>
<p>Or specify an image <code>URL</code> or <code>ImageObject</code> property and attach it to the main entity (using the
    schema.org <a href="https://schema.org/mainEntity"><code>mainEntity</code></a>
    or <a href="https://schema.org/mainEntityOfPage"><code>mainEntityOfPage</code></a> properties):
  </p>
<devsite-code><pre>&lt;script type="application/ld+json"&gt;{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "mainEntityOfPage": "https://example.com/url",
  "image": "https://example.com/images/cat.png"
}&lt;/script&gt;</pre></devsite-code>
</li>
<li>Specify the <a href="https://ogp.me/"><code>og:image</code></a> <code>meta</code> tag.
    <devsite-code><pre>&lt;meta property="og:image" content="https://example.com/images/cat.png"&gt;</pre></devsite-code>
</li>
</ul>

<p>
  When choosing your preferred image for use in schema.org markup or the
  <code>og:image</code> <code>meta</code> tag, follow these best practices:
</p>

<ul>
<li>Choose an image that's relevant and representative of the page.</li>
<li>Avoid using a generic image (for example, your site logo) or an image with text in the
    schema.org markup or <code>og:image</code> <code>meta</code> tag.</li>
<li>Avoid using an image with an extreme aspect ratio (such as images that are too narrow or overly wide).</li>
<li>Use a high resolution, if possible.</li>
</ul>

<h3 id="check-your-page-title-and-description">Check your page title and description</h3>

<p>
  Google Search automatically generates a title link and snippet to best explain each result and
  how it relates to the user query. This helps users decide whether or not to click a result.
  Here are two examples how the title links and snippet might look like on a Google Search results
  page:
</p>

<img alt="An illustration that shows titles and descriptions in image search results" src="https://developers.google.com/static/search/docs/images/titles-descriptions-in-image-results.png"/>

<p>
  We use a number of different sources for this information, including information in the
  <code>title</code> and <code>meta</code> tags for each page.
</p>

<p>
  You can help us improve the quality of the title link and snippet displayed for your pages by
  following Google's <a href="https://developers.google.com/search/docs/appearance/title-link">title</a> and
  <a href="https://developers.google.com/search/docs/appearance/snippet">snippet</a> guidelines.
</p>

<h3 id="structured_data">Add structured data</h3>

<p>
  If you include structured data, Google can display your images in certain
  <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">rich results</a>, including a
  <a href="https://developers.google.com/search/blog/2017/08/badges-on-image-search-help-users-find">prominent badge</a> in
  Google Images, which give users relevant information about your page and can drive better targeted
  traffic to your site.
</p>

<p>
  Follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a>
  as well as any guidelines specific to your structured data type; otherwise your structured data
  might be ineligible for rich result display in Google Images. In each of these structured data
  types, the image attribute is a required field to be eligible for a badge and rich result in Google
  Images. Here are two examples how rich results might look like on Google Images:
</p>

<img alt="An illustration that shows how rich results can appear in Google Images" src="https://developers.google.com/static/search/docs/images/structured-data-in-image-results.png"/>

<h3 id="descriptive-alt-text descriptive-titles-captions-filenames">Use descriptive filenames, titles, and alt text</h3>

<p>
  Google extracts information about the subject matter of the image from the content of the
  page, including captions and image titles. Wherever possible, make sure images are placed near
  relevant text and on pages that are relevant to the image subject matter.
</p>

<p>
  Likewise, the filename can give Google very light clues about the subject matter of the image.
  When possible, use filenames that are short, but descriptive. For example,
  <code>my-new-black-kitten.jpg</code> is better than <code>IMG00023.JPG</code>. Avoid using generic
  filenames like <code>image1.jpg</code>, <code>pic.gif</code>, <code>1.jpg</code> when possible.
  If your site has thousands of images, you might want to consider automating the naming of the
  images. If you localize your images, remember to also translate the filenames, keeping in mind the
  <a href="https://developers.google.com/search/docs/crawling-indexing/url-structure">URL encoding guidelines</a> if you're using
  non-latin or special characters.
</p>

<p>
  The most important attribute when it comes to providing more metadata for an image is the alt text
  (text that describes an image), which also improves accessibility for people who can't see images
  on web pages, including users who use screen readers or have low-bandwidth connections.
</p>

<p>
  Google uses alt text along with computer vision algorithms and the contents of the page to
  understand the subject matter of the image. Also, alt text in images is useful as anchor text if
  you decide to use an image as a link.
</p>

<p>
  When writing alt text, focus on creating useful, information-rich content that uses keywords
  appropriately and is in context of the content of the page. Avoid filling <code>alt</code>
  attributes with keywords (also known as
  <a href="https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing">keyword stuffing</a>)
  as it results in a negative user experience and may cause your site to be seen as spam.
</p>

<p>
<b>Bad (missing alt text)</b>:
</p>

<blockquote>
&lt;img src="puppy.jpg"/&gt;
</blockquote>

<p>
<b>Bad (keyword stuffing)</b>:
</p>

<blockquote>
&lt;img src="puppy.jpg" alt="puppy dog baby dog pup pups puppies
      doggies pups litter puppies dog retriever labrador wolfhound setter pointer puppy jack russell
      terrier puppies dog food cheap dogfood puppy food"/&gt;
</blockquote>

<p>
<b>Better</b>:
</p>

<blockquote>
&lt;img src="puppy.jpg" alt="puppy"/&gt;
</blockquote>

<p>
<b>Best</b>:
</p>

<blockquote>
&lt;img src="puppy.jpg" alt="Dalmatian puppy playing fetch"/&gt;
</blockquote>

<p>
  Also consider the accessibility of your alt text, per
  <a href="https://www.w3.org/WAI/tutorials/images/">W3 guidelines</a>.
  For the <code>&lt;img&gt;</code> element, you can add the <code>alt</code> attribute of the
  element, while for inline <code>&lt;svg&gt;</code> elements, you can use the
  <code>&lt;title&gt;</code> element. For example:
</p>

<devsite-code><pre>&lt;svg aria-labelledby="svgtitle1"&gt;
  &lt;title id="svgtitle1"&gt;Googlebot wearing an apron and chef hat, struggling to make pancakes on the stovetop&lt;/title&gt;
&lt;/svg&gt;</pre></devsite-code>

<p>
  We recommend testing your content by
  <a href="https://developer.chrome.com/docs/devtools/accessibility/reference">auditing for accessibility</a>
  and
  <a href="https://developer.chrome.com/docs/devtools/network/reference#throttling">using a slow network connection emulator</a>.
</p>

<p>
  If an image is referenced on multiple pages within a larger website, consider the
  <a href="https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget">site's overall crawl budget</a>.
  In particular, consistently reference the image with the same URL, so that Google can
  cache and reuse the image without needing to request it multiple times.
</p>

<h2 id="opt-out">Opt out of Google Images inline linking</h2>

<p>
  If you choose, you can prevent the full-sized image from appearing in the Google Images search
  results page by opting out of inline linking in Google Images search results.
  <b>To opt out of inline linking:</b>
</p>

<ol>
<li>
    When your image is requested, examine the
    <a href="https://en.wikipedia.org/wiki/HTTP_referer">HTTP referrer header</a>
    in the request.
  </li>
<li>
    If the request is coming from a Google domain, reply with a <code>200</code> HTTP status code,
    or a <code>204</code> HTTP status code and no content.
  </li>
</ol>

<p>
  Google will still crawl your page and see the image, but will display a thumbnail image generated
  at crawl time in search results. This opt-out is possible at any time, and doesn't require
  re-processing of a website's images. This behavior isn't considered image
  <a href="https://developers.google.com/search/docs/essentials/spam-policies#cloaking">cloaking</a> and won't result in manual
   actions.
</p>

<p>
  Alternatively, you can
  <a href="https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page">prevent the image from appearing in search results entirely.</a>
</p>

<h2 id="safe_search">Optimize for SafeSearch</h2>

<p>
  SafeSearch is a setting in Google user accounts that specifies whether to show, blur, or block
  explicit images, videos, and websites in Google Search results. Make sure Google understands the
  nature of your site so that Google can apply SafeSearch filters to your site if appropriate.
  <a href="https://developers.google.com/search/docs/crawling-indexing/safesearch">Learn more about labeling pages for SafeSearch</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
