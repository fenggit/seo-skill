---
source: "https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata"
title: "Image metadata in Google Images"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Image metadata in Google Images

> Source: https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  When you specify image metadata, Google Images can show more details about the image,
  such as who the creator is, how people can use an image, and credit information. For example, providing licensing
  information can make the image eligible for the Licensable badge, which provides a link to the
  license and more detail on how someone can use the image.
</p>

<img alt="Image metadata in Google Images" src="https://developers.google.com/static/search/docs/images/image-metadata.png"/>

<h2 id="feature-availability">
  Feature availability
</h2>

<p>
  This feature is available on mobile and desktop, and in all regions and languages that Google
  Search is available.
</p>

<h2 id="prepare">
  Prepare your web pages and images
</h2>

<p>
  To make sure Google can discover and index your images:
</p>

<ul>
<li>Make sure people can access and view your pages that contain images without needing an account
    or logging in.</li>
<li>Make sure Googlebot can access your pages that contain images (meaning, your pages aren't
    disallowed by a robots.txt file or robots <code>meta</code> tag).
    You can see all pages blocked on your site in the
    <a href="https://support.google.com/webmasters/answer/7440203">Page Indexing report</a>,
    or test a specific page using the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.
  </li>
<li>Follow the <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>
    to make sure Google can discover your content.</li>
<li>Follow the <a href="https://developers.google.com/search/docs/appearance/google-images">image SEO best practices</a>.</li>
<li>To keep Google informed of changes, we recommend that you
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>.
    You can automate this with the
    <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps">Search Console Sitemap API</a>.</li>
</ul>

<h2 id="add-metadata">
  Add structured data or IPTC photo metadata
</h2>

<p>
  To tell Google about your image metadata, add structured data or IPTC photo metadata to each
  image on your site. If you have the same image on multiple pages, add structured data
  or IPTC photo metadata to each image on each page that it appears.
</p>

<p>
  There are two ways that you can add photo metadata to your image. You only need to provide
  Google with one form of information to be eligible for enhancements like the Licensable badge, and any of the
  following methods is sufficient:
</p>

<ul>
<li><a href="https://developers.google.com#structured-data">Structured data</a>: Structured data is an association between
    the image and the page where it appears with the mark up. You need to add structured data for
    every instance an image is used, even if it's the same image.</li>
<li><a href="https://developers.google.com#iptc-photo-metadata">IPTC photo metadata</a>: IPTC photo metadata is embedded
    into the image itself, and the image and metadata can move from page to page while still
    staying intact. You only need to embed IPTC photo metadata once per image.</li>
</ul>

<aside>If you choose to use both IPTC photo metadata and structured
  data, and if any information conflicts between the two, Google will use the structured data
  information.</aside>

<p>
  The following diagram shows how license information may show up in Google Images:
</p>

<img alt="Callouts showing what parts of the license metadata may be shown in Google Images" src="https://developers.google.com/static/search/docs/images/licensable-images-callouts.png"/>

<ol>
<li>A URL to a page that describes the license governing an image's use. Specify this
    information with the Schema.org <code>license</code> property or the IPTC Web Statement of
    Rights field.</li>
<li>A URL to a page that describes where the user can find information on how to license that
    image. Specify this information with the Schema.org <code>acquireLicensePage</code> property
    or the IPTC Licensor URL (of a <a href="https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#licensor">Licensor</a>) field.</li>
</ol>

<h3 id="structured-data">
  Structured data
</h3>

<p>
  One way to tell Google about your image metadata is to add structured data fields. Structured
  data is a standardized format for providing information about a page and classifying the page
  content. If you're new to structured data, you can learn more about
  <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
</p>

<p>
  Here's an overview of how to build, test, and release structured data.</p>

<ol>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required properties</a>. Based on the
    format you're using, learn where to <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert
    structured data on the page</a>.
  <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
    <br/>
<b>Using JavaScript?</b> Learn how to
    <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured
      data with JavaScript</a>.</aside>
</li>
<li>Follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a>.</li>
<li>Validate your code using the
    <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.</li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
    accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
    login requirements. If the page looks okay, you can
    <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
  <aside>Allow time for re-crawling and re-indexing. Remember that it
    may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>.
    You can automate this with the
    <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h4 id="examples">
  Examples
</h4>

<h5 id="single-image">
  Single image
</h5>

<p>
  Here's an example of a page with a single image.
</p>

<div>
<section>
<h3 id="json-ld">
      JSON-LD
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/black-labrador-puppy.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;img alt="Black labrador puppy" src="https://example.com/photos/1x1/black-labrador-puppy.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/black-labrador-puppy.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;img alt="Black labrador puppy" src="https://example.com/photos/1x1/black-labrador-puppy.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa">
    RDFa
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
    &lt;img alt="Black labrador puppy" property="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;&lt;br&gt;
    &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;&lt;br&gt;
    &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
    &lt;span rel="schema:creator"&gt;
      &lt;span typeof="schema:Person"&gt;
        &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
      &lt;/span&gt;
    &lt;/span&gt;
    &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;&lt;br&gt;
    &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;&lt;br&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
    &lt;img alt="Black labrador puppy" property="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;&lt;br&gt;
    &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;&lt;br&gt;
    &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
    &lt;span rel="schema:creator"&gt;
      &lt;span typeof="schema:Person"&gt;
        &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
      &lt;/span&gt;
    &lt;/span&gt;
    &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;&lt;br&gt;
    &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;&lt;br&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata">
      Microdata
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img alt="Black labrador puppy" itemprop="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;&lt;br&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img alt="Black labrador puppy" itemprop="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;&lt;br&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h5 id="single-image-src-tag">
  Single image in a <code>srcset</code> tag
</h5>

<p>
  Here's an example of a page with a single image in a <code>srcset</code> tag.
</p>

<div>
<section>
<h3 id="json-ld_1">
      JSON-LD
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/320/black-labrador-puppy-800w.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;img srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;&lt;br&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/320/black-labrador-puppy-800w.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;img srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;&lt;br&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_1">
      RDFa
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;img property="contentUrl"
           srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;
      &lt;span property="license"&gt;https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
   &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;img property="contentUrl"
           srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;
      &lt;span property="license"&gt;https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
   &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_1">
      Microdata
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img itemprop="contentUrl"
           srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;
      &lt;span itemprop="license"&gt;https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
   &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Black labrador puppy&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img itemprop="contentUrl"
           srcset="https://example.com/photos/320/black-labrador-puppy-320w.jpg 320w,
                   https://example.com/photos/480/black-labrador-puppy-480w.jpg 480w,
                   https://example.com/photos/800/black-labrador-puppy-800w.jpg 800w"
           sizes="(max-width: 320px) 280px,
                  (max-width: 480px) 440px,
                  800px"
           src="https://example.com/photos/320/black-labrador-puppy-800w.jpg"
           alt="Black labrador puppy"&gt;
      &lt;span itemprop="license"&gt;https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
   &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h5 id="multiple-images">
  Multiple image on a page
</h5>

<p>
  Here's an example of a page with multiple images.
</p>

<div>
<section>
<h3 id="json-ld_2">
      JSON-LD
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [{
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/black-labrador-puppy.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    },
   {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/adult-black-labrador.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;h2&gt;Black labrador puppy&lt;/h2&gt;
    &lt;img alt="Black labrador puppy" src="https://example.com/photos/1x1/black-labrador-puppy.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
    &lt;h2&gt;Adult black labrador&lt;/h2&gt;
    &lt;img alt="Adult black labrador" src="https://example.com/photos/1x1/adult-black-labrador.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [{
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/black-labrador-puppy.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    },
   {
      "@context": "https://schema.org/",
      "@type": "ImageObject",
      "contentUrl": "https://example.com/photos/1x1/adult-black-labrador.jpg",
      "license": "https://example.com/license",
      "acquireLicensePage": "https://example.com/how-to-use-my-images",
      "creditText": "Labrador PhotoLab",
      "creator": {
        "@type": "Person",
        "name": "Brixton Brownstone"
       },
      "copyrightNotice": "Clara Kent"
    }]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;h2&gt;Black labrador puppy&lt;/h2&gt;
    &lt;img alt="Black labrador puppy" src="https://example.com/photos/1x1/black-labrador-puppy.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
    &lt;h2&gt;Adult black labrador&lt;/h2&gt;
    &lt;img alt="Adult black labrador" src="https://example.com/photos/1x1/adult-black-labrador.jpg"&gt;
    &lt;p&gt;&lt;a href="https://example.com/license"&gt;License&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;a href="https://example.com/how-to-use-my-images"&gt;How to use my images&lt;/a&gt;&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Photographer&lt;/b&gt;: Brixton Brownstone&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Copyright&lt;/b&gt;: Clara Kent&lt;/p&gt;
    &lt;p&gt;&lt;b&gt;Credit&lt;/b&gt;: Labrador PhotoLab&lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_2">
      RDFa
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;h2 property="name"&gt;Black labrador puppy&lt;/h2&gt;
      &lt;img alt="Black labrador puppy" property="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;&lt;br&gt;
      &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
    &lt;br&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;h2 property="name"&gt;Adult black labrador&lt;/h2&gt;
      &lt;img alt="Adult black labrador" property="contentUrl" src="https://example.com/photos/1x1/adult-black-labrador.jpg" /&gt;
      &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;h2 property="name"&gt;Black labrador puppy&lt;/h2&gt;
      &lt;img alt="Black labrador puppy" property="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;&lt;br&gt;
      &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
    &lt;br&gt;
    &lt;div vocab="https://schema.org/" typeof="ImageObject"&gt;
      &lt;h2 property="name"&gt;Adult black labrador&lt;/h2&gt;
      &lt;img alt="Adult black labrador" property="contentUrl" src="https://example.com/photos/1x1/adult-black-labrador.jpg" /&gt;
      &lt;span property="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span property="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span rel="schema:creator"&gt;
        &lt;span typeof="schema:Person"&gt;
          &lt;span property="schema:name" content="Brixton Brownstone"&gt;&lt;/span&gt;
        &lt;/span&gt;
      &lt;/span&gt;
      &lt;span property="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span property="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_2">
      Microdata
    </h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;h2 itemprop="name"&gt;Black labrador puppy&lt;/h2&gt;
      &lt;img alt="Black labrador puppy" itemprop="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;&lt;br&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;&lt;br&gt;
    &lt;/div&gt;
    &lt;br&gt;
      &lt;h2 itemprop="name"&gt;Adult black labrador&lt;/h2&gt;
      &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img alt="Adult black labrador" itemprop="contentUrl" src="https://example.com/photos/1x1/adult-black-labrador.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Photos of black labradors&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;h2 itemprop="name"&gt;Black labrador puppy&lt;/h2&gt;
      &lt;img alt="Black labrador puppy" itemprop="contentUrl" src="https://example.com/photos/1x1/black-labrador-puppy.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;&lt;br&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;&lt;br&gt;
    &lt;/div&gt;
    &lt;br&gt;
      &lt;h2 itemprop="name"&gt;Adult black labrador&lt;/h2&gt;
      &lt;div itemscope itemtype="https://schema.org/ImageObject"&gt;
      &lt;img alt="Adult black labrador" itemprop="contentUrl" src="https://example.com/photos/1x1/adult-black-labrador.jpg" /&gt;
      &lt;span itemprop="license"&gt; https://example.com/license&lt;/span&gt;
      &lt;span itemprop="acquireLicensePage"&gt;https://example.com/how-to-use-my-images&lt;/span&gt;
      &lt;span itemprop="creator" itemtype="https://schema.org/Person" itemscope&gt;
        &lt;meta itemprop="name" content="Brixton Brownstone" /&gt;
      &lt;/span&gt;
      &lt;span itemprop="copyrightNotice"&gt;Clara Kent&lt;/span&gt;
      &lt;span itemprop="creditText"&gt;Labrador PhotoLab&lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h4 id="structured-data-type-definitions">
  Structured data type definitions
</h4>

<p>
  The full definition of <code>ImageObject</code> is provided on
  <a href="https://schema.org/ImageObject">schema.org/ImageObject</a>.
  The Google-supported properties are the following:
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>contentUrl</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>
          A URL to the actual image content. Google uses <code>contentUrl</code> to determine
          which image the photo metadata applies to.
        </p>
<aside>
          Google also supports the <code>url</code> property to specify the image URL if you don't
          include <code>contentUrl</code>. While the <code>url</code> property is not as precise
          and we recommend you use <code>contentUrl</code> instead, existing markup may still use
          <code>url</code>.
        </aside>
</td>
</tr>
<tr>
<td>Either <code>creator</code> or <code>creditText</code> or <code>copyrightNotice</code> or <code>license</code></td>
<td><p>In addition to <code>contentUrl</code>, you must include one of the following properties:</p>
<ul>
<li><a href="https://developers.google.com#creator-sd"><code>creator</code></a></li>
<li><a href="https://developers.google.com#credit-sd"><code>creditText</code></a></li>
<li><a href="https://developers.google.com#copyright-sd"><code>copyrightNotice</code></a></li>
<li><a href="https://developers.google.com#license-sd"><code>license</code></a></li>
</ul>
<aside>Once you include one of these properties, the other three properties
          become recommended in the Rich Results Test.</aside>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>acquireLicensePage</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>
          A URL to a page where the user can find information on how to license that image. Here
          are some examples:
        </p>
<ul>
<li>
            A check-out page for that image where the user can select specific resolutions or
            usage rights
          </li>
<li>A general page that explains how to contact you</li>
</ul>
</td>
</tr>
<tr>
<td><code>creator</code></td>
<td>
<p><code><a href="https://schema.org/Organization">Organization</a></code>
          or <code><a href="https://schema.org/Person">Person</a></code></p>
<p>
          The creator of the image. This is usually the photographer, but it may be a company or organization (if appropriate).
        </p>
</td>
</tr>
<tr>
<td><code>creator.name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>
          The name of the creator.
        </p>
</td>
</tr>
<tr>
<td><code>creditText</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>
          The name of the person and/or organization that is credited for the image when it's published.
        </p>
</td>
</tr>
<tr>
<td><code>copyrightNotice</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>
          The copyright notice for claiming the intellectual property for this photograph. This
          identifies the current owner of the copyright for the photograph.
        </p>
</td>
</tr>
<tr>
<td><code>license</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>
          A URL to a page that describes the license governing an image's use. For example, it
          could be the terms and conditions that you have on your website. Where applicable, it
          could also be a Creative Commons License (for example,
          <a href="https://creativecommons.org/licenses/by-nc/4.0/">BY-NC 4.0</a>).
        </p>
<p>
            If you're using structured data to specify an image, you must include the <code>license</code>
            property for your image to be eligible to be shown with the Licensable badge. We recommend that
            you also add the <code>acquireLicensePage</code> property if you have that information.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="iptc-photo-metadata">IPTC photo metadata</h3>

<p>
  Alternatively, you can embed
  <a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC photo metadata</a>
  directly inside an image. We recommend using
  <a href="https://iptc.org/standards/photo-metadata/software-support/">metadata management software to manage your image metadata</a>.
  The following table contains the properties that Google extracts:
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#copyright-notice">Copyright Notice</a>
</td>
<td>
<p>
          The copyright notice for claiming the intellectual property for this photograph. This identifies
          the current owner of the copyright for the photograph.
        </p>
</td>
</tr>
<tr>
<td>
<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#creator">Creator</a>
</td>
<td>
<p>
          The creator of the image. This is usually the name of the photographer, but it may be the
          name of a company or organization (if appropriate).
        </p>
</td>
</tr>
<tr>
<td>
<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#credit-line">Credit Line</a>
</td>
<td>
<p>
            The name of the person and/or organization that is credited for the image when it's published.
          </p>
</td>
</tr>
<tr>
<td>
<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#digital-source-type">Digital Source Type</a>
</td>
<td>
<p>
            The type of digital source that was used to create the image. Google supports the
            following IPTC <code>NewsCodes</code>:
          </p>
<ul>
<li><a href="https://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"><code>trainedAlgorithmicMedia</code></a>:
              The image was created algorithmically using a model derived from sampled content.</li>
<li><a href="https://cv.iptc.org/newscodes/digitalsourcetype/compositeSynthetic"><code>compositeSynthetic</code></a>:
              The image is a mix or composite that includes at least one synthetic element.</li>
<li><a href="https://cv.iptc.org/newscodes/digitalsourcetype/algorithmicMedia"><code>algorithmicMedia</code></a>:
              The image was created purely by an algorithm not based on any sampled training data
              (for example, an image created by software using a mathematical formula).</li>
<li><a href="https://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia"><code>compositeWithTrainedAlgorithmicMedia</code></a>:
              The image is a composite of trained algorithmic media with some other media, such as
              with inpainting or outpainting operations.</li>
</ul>
</td>
</tr>
<tr>
<td>
<a href="http://ns.useplus.org/LDF/ldf-XMPSpecification#LicensorURL">Licensor URL</a>
</td>
<td>
<p>
          A URL to a page where the user can find information on how to license that image. The
          <a href="http://ns.useplus.org/LDF/ldf-XMPSpecification#LicensorURL">Licensor URL</a>
          must be a property of a
          <a href="https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#licensor">Licensor object</a>,
          not a property of the image object. Here are some examples:
        </p>
<ul>
<li>A check-out page for that image where the user can select specific resolutions</li>
<li>A general page that explains how to contact you</li>
</ul>
</td>
</tr>
<tr>
<td>
<a href="https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#web-statement-of-rights">Web Statement of Rights</a>
</td>
<td>
<p>
          A URL to a page that describes the license governing an image's use, and optionally
          other rights information. For example, it could be the terms and conditions that you
          have on your website. Where applicable, it could also be a Creative Commons License (for
          example,
          <a href="https://creativecommons.org/licenses/by-nc/4.0/">BY-NC 4.0</a>).
        </p>
<p>
          You must include the Web Statement of Rights field for your image to be eligible to be
          shown with the licensable badge. We recommend that you also add the
          Licensor URL field if you have that information.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="c2pa-metadata">How C2PA metadata can appear in Google Search results</h3>

<p>
  If an image contains
  <a href="https://c2pa.org/specifications/">C2PA</a>
  metadata, Google can extract those details and may show information in the
  "<a href="https://support.google.com/websearch/answer/14177408">About
    this image</a>" feature, such as how the image was created or if it was edited with AI tools.
  This metadata comes from a
  <a href="https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html#signer-definition">signer</a>,
  which is usually an app, device, or service (for example, photo editing software, the camera
  itself, or other services that modify or create images) that meets the following conditions:
</p>

<ul>
<li>The app, device, or service has adopted C2PA version 2.1 or later.</li>
<li>The image's manifest must be signed by a certificate from a Certification Authority on the
    <a href="https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html#_c2pa_trust_list">C2PA
      Trust List</a>.
  </li>
</ul>

<h2 id="troubleshooting">Troubleshooting</h2>

<aside><b>Important</b>: Google does not guarantee that structured data or IPTC
  photo metadata will show up in search results. For a list of common reasons why Google may not
  show structured data in search results, see the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General Structured Data Guidelines</a>.</aside>

<p>
  If you're having trouble implementing image metadata for Google Images, here are some resources
  that may help you.
</p>

<aside>If you're using a content management system (CMS) or someone else is taking care of your site,
    ask them to help you. Make sure to forward any Search Console message that details the issue to them.</aside>

<ul>
<li>For questions about the feature, review the
    <a href="https://support.google.com/webmasters/thread/31516792">FAQ for Image License in Google Images</a>.</li>
<li>You might have an error in your structured data. Check the
    <a href="https://support.google.com/webmasters/answer/13300873">list of structured data errors</a>.</li>
<li>If you received a structured data manual action against your page, the structured data on
    the page will be ignored (although the page can still appear in Google Search results). To fix
    <a href="https://support.google.com/webmasters/answer/9044175#zippy=%2Cstructured-data-issue">structured data issues</a>,
    use the <a href="https://support.google.com/webmasters/answer/9044175">Manual Actions report</a>.
  </li>
<li>Review the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">guidelines</a> again
    to identify if your content isn't compliant with the guidelines.
    <aside>The problem can be caused by either spammy content or spammy markup usage.
      However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to
      identify these issues.</aside>
</li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Troubleshoot missing rich results / drop in total rich results</a>.</li>
<li>For general questions about crawling and indexing, check the
    <a href="https://developers.google.com/search/help/crawling-index-faq">Google Search crawling and indexing FAQ</a>.
    <aside>Allow time for re-crawling and re-indexing. Remember that it
    may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>Ask a question in the <a href="https://developers.google.com/search/help/office-hours">Google Search Central office hours</a>.</li>
<li>Post a question in the <a href="https://support.google.com/webmasters/community">Google Search Central forum</a>.
    For help with IPTC photo metadata, you can
    <a href="https://groups.io/g/iptc-photometadata/">post in their forum</a>.</li>
</ul>

<h2 id="is-it-okay-to-remove-image-metadata">Is it okay to remove image metadata?</h2>

<p>Removing image metadata can reduce image file size, which helps web pages load faster. However,
    be careful, since removing metadata may be illegal in certain jurisdictions. Image
    metadata provide image copyright and licensing information online. Google recommends that, at
    the very least, you retain critical metadata related to image rights information and
    identification. For example, whenever possible try to keep the IPTC fields
    <a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#creator">creator</a>,
    <a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#credit-line">credit line</a>,
    and <a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata#copyright-notice">copyright notice</a>
    to provide proper attribution.</p>

<devsite-hats-survey></devsite-hats-survey>
