---
source: "https://developers.google.com/search/docs/appearance/structured-data/article"
title: "Article ( Article , NewsArticle , BlogPosting ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Article ( Article , NewsArticle , BlogPosting ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/article
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Adding <code>Article</code> structured data to your news, blog, and sports
  article pages can help Google understand more about the web page and show better <a href="https://developers.google.com/search/docs/appearance/title-link">title text</a>,
  images, and <a href="https://developers.google.com/search/docs/appearance/publication-dates">date information</a>
  for the article in search results on Google Search and other properties
  (for example, Google News and the <a href="https://developers.google.com/assistant/content/overview">Google Assistant</a>).
  While there's no markup requirement to be eligible for Google News
  features like <a href="https://support.google.com/news/publisher-center/answer/9607026">Top stories</a>,
  you can add <code>Article</code> to more explicitly tell Google what your content is
  about (for example, that it's a news article, who the author is, or what the title of the article is).
</p>

<img alt="Article rich result" src="https://developers.google.com/static/search/docs/images/article-rich-result.png"/>

<h2 id="examples">Example</h2>

<p>
  Here's an example of a page with <code>Article</code> structured data.
</p>

<div>
<section>
<h4 id="json-ld">JSON-LD</h4>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Title of a News Article&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "NewsArticle",
      "headline": "Title of a News Article",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "datePublished": "2024-01-05T08:00:00+08:00",
      "dateModified": "2024-02-05T09:20:00+08:00",
      "author": [{
          "@type": "Person",
          "name": "Jane Doe",
          "url": "https://example.com/profile/janedoe123"
        },{
          "@type": "Person",
          "name": "John Doe",
          "url": "https://example.com/profile/johndoe123"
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
    &lt;title&gt;Title of a News Article&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "NewsArticle",
      "headline": "Title of a News Article",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "datePublished": "2024-01-05T08:00:00+08:00",
      "dateModified": "2024-02-05T09:20:00+08:00",
      "author": [{
          "@type": "Person",
          "name": "Jane Doe",
          "url": "https://example.com/profile/janedoe123"
        },{
          "@type": "Person",
          "name": "John Doe",
          "url": "https://example.com/profile/johndoe123"
      }]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata">Microdata</h4>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Title of a News Article&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/NewsArticle"&gt;
      &lt;div itemprop="headline"&gt;Title of News Article&lt;/div&gt;
      &lt;meta itemprop="image" content="https://example.com/photos/1x1/photo.jpg" /&gt;
      &lt;meta itemprop="image" content="https://example.com/photos/4x3/photo.jpg" /&gt;
      &lt;img itemprop="image" src="https://example.com/photos/16x9/photo.jpg" /&gt;
      &lt;div&gt;
        &lt;span itemprop="datePublished" content="2024-01-05T08:00:00+08:00"&gt;
          January 5, 2024 at 8:00am
        &lt;/span&gt;
        (last modified
        &lt;span itemprop="dateModified" content="2024-02-05T09:20:00+08:00"&gt;
          February 5, 2024 at 9:20am
        &lt;/span&gt;
        )
      &lt;/div&gt;
      &lt;div&gt;
        by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;a itemprop="url" href="https://example.com/profile/janedoe123"&gt;
            &lt;span itemprop="name"&gt;Jane Doe&lt;/span&gt;
          &lt;/a&gt;
        &lt;/span&gt;
        and
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;a itemprop="url" href="https://example.com/profile/johndoe123"&gt;
            &lt;span itemprop="name"&gt;John Doe&lt;/span&gt;
          &lt;/a&gt;
        &lt;/span&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Title of a News Article&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/NewsArticle"&gt;
      &lt;div itemprop="headline"&gt;Title of News Article&lt;/div&gt;
      &lt;meta itemprop="image" content="https://example.com/photos/1x1/photo.jpg" /&gt;
      &lt;meta itemprop="image" content="https://example.com/photos/4x3/photo.jpg" /&gt;
      &lt;img itemprop="image" src="https://example.com/photos/16x9/photo.jpg" /&gt;
      &lt;div&gt;
        &lt;span itemprop="datePublished" content="2024-01-05T08:00:00+08:00"&gt;
          January 5, 2024 at 8:00am
        &lt;/span&gt;
        (last modified
        &lt;span itemprop="dateModified" content="2024-02-05T09:20:00+08:00"&gt;
          February 5, 2024 at 9:20am
        &lt;/span&gt;
        )
      &lt;/div&gt;
      &lt;div&gt;
        by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;a itemprop="url" href="https://example.com/profile/janedoe123"&gt;
            &lt;span itemprop="name"&gt;Jane Doe&lt;/span&gt;
          &lt;/a&gt;
        &lt;/span&gt;
        and
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;a itemprop="url" href="https://example.com/profile/johndoe123"&gt;
            &lt;span itemprop="name"&gt;John Doe&lt;/span&gt;
          &lt;/a&gt;
        &lt;/span&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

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
<li>Add as many <a href="https://developers.google.com#structured-data-type-definitions">recommended properties</a> that apply
      to your web page. There are no required properties; instead, add the properties that apply to
      your content. Based on the format you're using, learn where to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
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

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines to enable structured data to be eligible for inclusion in Google Search results.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines,
  then Google may take
  <a href="https://support.google.com/webmasters/answer/2604824">manual action</a> against it.
  Once you have remedied the problem, you can submit your site for
  <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>For multi-part articles, make sure that the <code>rel=canonical</code> points at either
    each individual page or a "view-all" page (and not to page 1 of a multi-part series). Learn
    more about <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonicalization</a>.</li>
<li>If you offer subscription-based access to your website content, or if users must register
    for access, consider adding structured data for
    <a href="https://developers.google.com/search/docs/appearance/structured-data/paywalled-content">subscription and paywalled content</a>.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>To help Google better understand your page, include as many recommended properties that apply
    to your web page. There are no required properties; instead, add the properties that apply to
    your content.
  </p>

<h3 id="article-types"><code>Article</code> objects</h3>

<p>Article objects must be based on one of the following
schema.org types: <a href="https://schema.org/Article"><code>Article</code></a>,
  <a href="https://schema.org/NewsArticle"><code>NewsArticle</code></a>, <a href="https://schema.org/BlogPosting"><code>BlogPosting</code></a>.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>author</code></td>
<td><p><code><a href="https://schema.org/Person">Person</a></code> or <code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The author of the article. To help Google best understand authors across various features,
      we recommend following the <a href="https://developers.google.com#author-bp">author markup best practices</a>.
      </p>
</td>
</tr>
<tr>
<td><code>author.name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the author.</p></td>
</tr>
<tr>
<td><code>author.url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the article. For example, the
      author's social media page, an "about me" page, or a bio page.</p>
<p>If the URL is an internal profile page, we recommend marking up that author using
      <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
<aside>You can use the <code>sameAs</code> property as an alternative. Google can
       understand both <code>sameAs</code> and <code>url</code> when disambiguating authors.</aside></td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the article was most recently modified, in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
      We recommend that you provide timezone information; otherwise, we will default to <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot#timezone">the timezone used by Googlebot</a>.</p>
<p>Add the <code>dateModified</code> property if you want to provide more accurate date information to Google.
    The <a href="https://search.google.com/test/rich-results">Rich Results Test</a> doesn't show a warning for this property,
    as it's only recommended if you decide that it's applicable to your site.</p></td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the article was first published, in
      <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
      We recommend that you provide timezone information; otherwise, we will default to <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot#timezone">the timezone used by Googlebot</a>.</p>
<p>Add the <code>datePublished</code> property if you want to provide more
      accurate date information to Google. The
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a> doesn't show a
      warning for this property, as it's only recommended if you decide that it's applicable to your site.</p></td>
</tr>
<tr>
<td><code>headline</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The title of the article. Consider using a concise title, as long titles may be truncated on some devices.</p></td>
</tr>
<tr>
<td><code>image</code></td>
<td><p>Repeated <code><a href="https://schema.org/ImageObject">ImageObject</a></code> or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>The URL to an image that is representative of the article. Use images that are relevant
        to the article, rather than logos or captions.</p>
<p>Additional image guidelines:
  <ul>
<li>Image URLs must be crawlable and indexable. To check if Google can access your URLs, use
      the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.</li>
<li>Images must represent the marked up content.</li>
<li>Images must be in a file format that's <a href="https://developers.google.com/search/docs/appearance/google-images#supported-image-formats">supported by Google Images</a>.</li>
<li>For best results, we recommend providing multiple high-resolution images (minimum of 50K pixels when
      multiplying width and height) with the following aspect ratios: 16x9, 4x3, and 1x1.</li>
</ul>
<p>For example:</p>
<devsite-code><pre>"image": [
  "https://example.com/photos/1x1/photo.jpg",
  "https://example.com/photos/4x3/photo.jpg",
  "https://example.com/photos/16x9/photo.jpg"
]</pre></devsite-code>
</p></td>
</tr>
</tbody>
</table>

<h2 id="author-bp">Author markup best practices</h2>

<p>
  To help Google best understand and represent the author of the content, we recommend following
  these best practices when specifying authors in markup:
</p>

<table>
<thead>
<tr>
<th>Best practices for author markup</th>
</tr>
</thead>
<tbody>
<tr>
<td><h3 id="include-all-authors-in-the-markup">
        Include all authors in the markup
        </h3></td>
<td>
<p>
          Make sure that all the authors that are presented as authors on the web page are also included in markup.
        </p>
</td>
</tr>
<tr>
<td><h3 id="specifying-multiple-authors">
        Specifying multiple authors
        </h3></td>
<td>
<p>
          When specifying multiple authors, list each author in their own <code>author</code> field:
        </p>
<devsite-code><pre>"author": [
  {"name": "Willow Lane"},
  {"name": "Regula Felix"}
]</pre></devsite-code>
<p>
Don't merge multiple authors in the same <code>author</code> field:
        </p>
<devsite-code><pre>"author": {
  "name": "Willow Lane, Regula Felix"
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><h3 id="use-additional-fields">
        Use additional fields
        </h3></td>
<td>
<p>
          To help Google better understand who the author is, we strongly recommend using the
          <code>type</code> and <code>url</code> (or <code>sameAs</code>)
          properties. Use valid URLs for the <code>url</code> or <code>sameAs</code> properties.
        </p>
<p>
          For example, if the author is a person, you could link to an author's page that
          provides more information about the author:
        </p>
<devsite-code><pre>"author": [
  {
    "@type": "Person",
    "name": "Willow Lane",
    "url": "https://www.example.com/staff/willow_lane"
  }
]</pre></devsite-code>
<p>
          If the author is an organization, you could link to the organization's home page.
        </p>
<devsite-code><pre>"author":
  [
    {
      "@type":"Organization",
      "name": "Some News Agency",
      "url": "https://www.example.com/"
  }
]</pre></devsite-code>
</td>
</tr>
<tr>
<td><h3 id="only-specify-the-authors-name-in-the-author.name-property">
        Only specify the author's name in the <code>author.name</code> property
        </h3></td>
<td>
<p>
          In the <code>author.name</code> property, only specify the name of the author. Don't add
          any other piece of information. More specifically, don't add the following information:
        </p>
<ul>
<li>The name of the publisher. Instead, use the <code>publisher</code> property.</li>
<li>The author's job title. Instead, use the appropriate property if you want to specify
            that information (<a href="https://schema.org/jobTitle"><code>jobTitle</code></a>).</li>
<li>Honorific prefix or suffix. Instead, use the appropriate property if you want to
            specify that information (<a href="https://schema.org/honorificPrefix"><code>honorificPrefix</code></a>
            or <a href="https://schema.org/honorificSuffix"><code>honorificSuffix</code></a>).</li>
<li>Introductory words (for example, don't include words like "posted by").</li>
</ul>
<devsite-code><pre>"author":
  [
    {
      "@type": "Person",
      "name": "Echidna Jones",
      "honorificPrefix": "Dr",
      "jobTitle": "Editor in Chief"
    }
  ],
"publisher":
  [
    {
      "@type": "Organization",
      "name": "Bugs Daily"
    }
  ]
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><h3 id="use-the-appropriate-type">
        Use the appropriate <code>Type</code>
</h3></td>
<td>
<p>
          Use the <code>Person</code> type for people, and the <code>Organization</code> type
          for organizations. Don't use the <code>Thing</code> type, and don't use the wrong type
          (for example, using the <code>Organization</code> type for a person).</p>
</td>
</tr>
</tbody>
</table>

<p>
  Here's an example that applies the author markup best practices:
</p>

<devsite-code><pre>"author":
  [
    {
      "@type": "Person",
      "name": "Willow Lane",
      "jobTitle": "Journalist",
      "url": "https://www.example.com/staff/willow-lane"
    },
    {
      "@type": "Person",
      "name": "Echidna Jones",
      "jobTitle": "Editor in Chief",
      "url": "https://www.example.com/staff/echidna-jones"
    }
  ],
"publisher":
  {
    "@type": "Organization",
    "name": "The Daily Bug",
    "url": "https://www.example.com"
  },
  // + Other fields related to the article...
}</pre></devsite-code>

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
