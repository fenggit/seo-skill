---
source: "https://developers.google.com/search/docs/appearance/structured-data/paywalled-content"
title: "Structured data for subscription and paywalled content ( CreativeWork )"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Structured data for subscription and paywalled content ( CreativeWork )

> Source: https://developers.google.com/search/docs/appearance/structured-data/paywalled-content
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  This page describes how to use schema.org JSON-LD to indicate paywalled content on your site
  with
  <a href="https://schema.org/CreativeWork"><code>CreativeWork</code></a>
  properties. This structured data helps Google differentiate paywalled content from the
  practice of <a href="https://developers.google.com/search/docs/essentials/spam-policies#cloaking">cloaking</a>, which
  violates <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies</a>.
  Learn more about
  <a href="https://developers.google.com/search/docs/appearance/flexible-sampling">subscription and paywalled content</a>.
</p>

<aside>
  This guide only applies to content that you want crawled and indexed. If you don't want to
  have your paywalled content indexed, you can stop reading now.
</aside>

<h2 id="example">Example</h2>

<p>Here's an example of
  <code><a href="https://schema.org/NewsArticle">NewsArticle</a></code>
  structured data with paywalled content.
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Article headline&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "NewsArticle",
      "headline": "Article headline",
      "image": "https://example.org/thumbnail1.jpg",
      "datePublished": "2025-02-05T08:00:00+08:00",
      "dateModified": "2025-02-05T09:20:00+08:00",
      "author": {
        "@type": "Person",
        "name": "John Doe",
        "url": "https://example.com/profile/johndoe123"
      },
      "description": "A most wonderful article",
      "isAccessibleForFree": false,
      "hasPart":
        {
        "@type": "WebPageElement",
        "isAccessibleForFree": false,
        "cssSelector" : ".paywall"
        }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div class="non-paywall"&gt;
      Non-Paywalled Content
    &lt;/div&gt;
    &lt;div class="paywall"&gt;
      Paywalled Content
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Article headline&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "NewsArticle",
      "headline": "Article headline",
      "image": "https://example.org/thumbnail1.jpg",
      "datePublished": "2025-02-05T08:00:00+08:00",
      "dateModified": "2025-02-05T09:20:00+08:00",
      "author": {
        "@type": "Person",
        "name": "John Doe",
        "url": "https://example.com/profile/johndoe123"
      },
      "description": "A most wonderful article",
      "isAccessibleForFree": false,
      "hasPart":
        {
        "@type": "WebPageElement",
        "isAccessibleForFree": false,
        "cssSelector" : ".paywall"
        }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div class="non-paywall"&gt;
      Non-Paywalled Content
    &lt;/div&gt;
    &lt;div class="paywall"&gt;
      Paywalled Content
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>
  You must follow the
  <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a> and
  <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies#technical-guidelines">technical guidelines</a> for
  your page to be eligible to appear in search results. In addition, the following guidelines
  apply to paywalled content:
</p>

<aside><b>Note</b>: If you violate these policies, your page might not be eligible
  to be displayed in Search results. Read about
  <a href="https://support.google.com/webmasters/answer/3498001">Spammy Structured Markup</a>
  to learn more.
</aside>

<ul>
<li>
    JSON-LD and microdata formats are accepted methods for specifying structured data for
    paywalled content.
  </li>
<li>
    Don't nest content sections.
  </li>
<li>
    Only use <code>.class</code> selectors for the <code>cssSelector</code> property.
  </li>
<li>
    If you don't want the content to be accessible to the browser at the time of serving, choose a
    paywall implementation that doesn't supply the paywalled content to the browser. If you use a
    client-side JavaScript solution, check our <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript#paywall">guidance on using JavaScript to implement paywalled content</a>.</li>
</ul>

<h2 id="add-markup">Add markup to paywalled content</h2>

<p>
  If you offer any
  <a href="https://developers.google.com/search/docs/appearance/flexible-sampling">subscription-based access</a> to
  your website content, or if users must register for access to any content you want to be
  indexed, follow these steps. The following example applies to
  <code>NewsArticle</code> structured data. Make sure to follow these steps for
  all versions of your page (including AMP and non-AMP).
</p>

<ol>
<li>
    Add a class name around each paywalled section of your page. For example:
<devsite-code><pre>&lt;body&gt;
&lt;p&gt;This content is outside a paywall and is visible to all.&lt;/p&gt;
&lt;div class="paywall"&gt;This content is inside a paywall, and requires a subscription or registration.&lt;/div&gt;
&lt;/body&gt;</pre></devsite-code>
</li>
<li>
    Add <a href="https://developers.google.com/search/docs/appearance/structured-data/article"><code>NewsArticle</code></a>
    structured data.
  </li>
<li>
    Add the highlighted JSON-LD structured data to your
    <code>NewsArticle</code> structured data.
    <aside><b>Note</b>: The <code>cssSelector</code> references the
      class name that you added in Step 1.
    </aside>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "NewsArticle",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.org/article"
  },
  (...)
  <strong>"isAccessibleForFree": false,
  "hasPart": {
    "@type": "WebPageElement",
    "isAccessibleForFree": false,
    "cssSelector": ".paywall"
  }
}</strong></pre></devsite-code>
</li>
<li>Validate your code using the <a href="https://search.google.com/test/rich-results">Rich Results Test</a>
    and fix any critical errors.
  </li>
</ol>

<h3 id="multiple-sections">Multiple paywalled sections</h3>

<p>If you have multiple paywalled sections on a page, add the class names as an array.</p>

<p>Here's an example of the paywalled sections on a page:</p>

<devsite-code><pre>&lt;body&gt;
  &lt;div class="section1"&gt;This content is inside a paywall, and requires a subscription or registration.&lt;/div&gt;
  &lt;p&gt;This content is outside a paywall and is visible to all.&lt;/p&gt;
  &lt;div class="section2"&gt;This is another section that's inside a paywall, or requires a subscription or registration.&lt;/div&gt;
&lt;/body&gt;</pre></devsite-code>

<p>
  Here's an example of <a href="https://developers.google.com/search/docs/appearance/structured-data/article"><code>NewsArticle</code></a>
  structured data with multiple paywalled sections.
</p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "NewsArticle",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.org/article"
    },
  (...)
  <strong>"isAccessibleForFree": false,
  "hasPart": [
    {
      "@type": "WebPageElement",
      "isAccessibleForFree": false,
      "cssSelector": ".section1"
    }, {
      "@type": "WebPageElement",
      "isAccessibleForFree": false,
      "cssSelector": ".section2"
    }
  ]
}</strong></pre></devsite-code>

<h3 id="supported-types">Supported types</h3>

<p>
  This markup is supported for the
  <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code>
  type or one of the following more specific types of <code>CreativeWork</code>:
</p>

<ul>
<li>
<code><a href="https://schema.org/Article">Article</a></code>
</li>
<li>
<code><a href="https://schema.org/NewsArticle">NewsArticle</a></code>
</li>
<li>
<code><a href="https://schema.org/Blog">Blog</a></code>
</li>
<li>
<code><a href="https://schema.org/Comment">Comment</a></code>
</li>
<li>
<code><a href="https://schema.org/Course">Course</a></code>
</li>
<li>
<code><a href="https://schema.org/HowTo">HowTo</a></code>
</li>
<li>
<code><a href="https://schema.org/Message">Message</a></code>
</li>
<li>
<code><a href="https://schema.org/Review">Review</a></code>
</li>
<li>
<code><a href="https://schema.org/WebPage">WebPage</a></code>
</li>
</ul>

<p>Multiple schema.org types can be used, such as the following:</p>

<p><code>"@type": ["Article", "LearningResource"]</code></p>

<p>You must include the required properties for Google to understand that your article has paywalled
  content. You can add the recommended properties for more granularity about which sections of a page
  are behind a paywall (or require a subscription or registration).</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>isAccessibleForFree</code>
</td>
<td><p><code><a href="https://schema.org/Boolean">Boolean</a></code></p>
<p>Whether the article is accessible to everyone, or if it's behind a paywall (or requires a
        subscription or registration). Set the <code>isAccessibleForFree</code>
        property to <code>false</code> to specify that this section is behind a paywall.</p>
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
<td>
<code>hasPart.cssSelector</code>
</td>
<td>
<p><code><a href="https://schema.org/CssSelectorType">CssSelectorType</a></code></p>
<p>A CSS selector that references the class name that you <a href="https://developers.google.com#class-name-step">set in the HTML</a>
          to specify the paywalled section.</p>
</td>
</tr>
<tr>
<td>
<code>hasPart.@type</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Set the <code>@type</code> to <code>WebPageElement</code>.</p>
</td>
</tr>
<tr>
<td>
<code>hasPart.isAccessibleForFree</code>
</td>
<td>
<p><code><a href="https://schema.org/Boolean">Boolean</a></code></p>
<p>Whether this section of the article is behind a paywall (or requires a subscription or
          registration). Set the <code>isAccessibleForFree</code> property to <code>False</code> to
          specify that this section is behind a paywall.</p>
</td>
</tr>
</tbody>
</table>

<h2 id="amp-consideration">AMP considerations</h2>

<p>Here's a list of considerations to keep in mind if you use AMP pages:</p>

<ul>
<li>
    If you have an AMP page with paywalled content, use
    <a href="https://www.ampproject.org/docs/reference/components/amp-subscriptions"><code>amp-subscriptions</code></a>
    where appropriate.
  </li>
<li>
    Make sure that your authorization endpoint grants access to content to the appropriate bots
    from Google and others. This is different per publisher.
  </li>
<li>
    Ensure that your bot access policy is the same for AMP and non-AMP pages, otherwise this can
    result in content mismatch errors that appear in Search Console.
  </li>
</ul>

<h2 id="gen-ai">Generative AI in Search considerations</h2>

<p>
  AI Overviews and AI Mode offer a preview of a topic or query based on a variety of sources, including web sources.
  As such, they are subject to Search's
  <a href="https://developers.google.com/search/docs/appearance/snippet#nosnippet">preview controls</a>.
</p>

<h2 id="googlebot">Make sure Google can crawl and index your pages</h2>

<p>
  If you want Google to crawl and index your content, including the paywalled sections, make
  sure <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">Googlebot</a>, and
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googlebot-news"><code>Googlebot-News</code></a> if
  applicable, can access your page.
</p>

<p>
  Use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
  to test how Google crawls and renders a URL on your site.
</p>

<h2 id="control">Control what information is shown in search results</h2>

<p>
  To exclude certain sections of your content from appearing in search result snippets, use the
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#data-nosnippet-attr"><code>data-nosnippet</code> HTML attribute</a>.
  You can also limit how many characters a search result snippet may have by using the
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#max-snippet"><code>max-snippet</code> robots <code>meta</code> tag</a>.
</p>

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
