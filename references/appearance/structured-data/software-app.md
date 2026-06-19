---
source: "https://developers.google.com/search/docs/appearance/structured-data/software-app"
title: "Software app ( SoftwareApplication ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Software app ( SoftwareApplication ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/software-app
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Mark up software application information in the body of a web page to better display your app
      details in Google Search results.</p>

<img alt="Software application rich result in Google Search results" src="https://developers.google.com/static/search/docs/images/software-apps.png"/>

<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>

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

<h2 id="examples">Examples</h2>

<section>
<article>
<header>JSON-LD</header>
<p>Here's an example of a software app in JSON-LD:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angry Birds&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": "Angry Birds",
      "operatingSystem": "ANDROID",
      "applicationCategory": "GameApplication",
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 4.6,
        "ratingCount": 8864
      },
      "offers": {
        "@type": "Offer",
        "price": 1.00,
        "priceCurrency": "USD"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angry Birds&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": "Angry Birds",
      "operatingSystem": "ANDROID",
      "applicationCategory": "GameApplication",
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 4.6,
        "ratingCount": 8864
      },
      "offers": {
        "@type": "Offer",
        "price": 1.00,
        "priceCurrency": "USD"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>RDFa</header>
<p>Here's an example of a software app in RDFa:</p>
<form><input/><textarea>&lt;div vocab="https://schema.org/" typeof="SoftwareApplication"&gt;
  &lt;span property="name"&gt;Angry Birds&lt;/span&gt; -

  REQUIRES &lt;span property="operatingSystem"&gt;ANDROID&lt;/span&gt;
  TYPE: &lt;span property="applicationCategory" content="GameApplication"&gt;Game&lt;/span&gt;

  RATING:
  &lt;div property="aggregateRating" typeof="AggregateRating"&gt;
    &lt;span property="ratingValue"&gt;4.6&lt;/span&gt; (
    &lt;span property="ratingCount"&gt;8864&lt;/span&gt; ratings )
  &lt;/div&gt;

  &lt;div property="offers" typeof="Offer"&gt;
    Price: $&lt;span property="price"&gt;1.00&lt;/span&gt;
    &lt;meta property="priceCurrency" content="USD" /&gt;
  &lt;/div&gt;
&lt;/div&gt;
  </textarea></form>
<br/>
<devsite-code><pre>&lt;div vocab="https://schema.org/" typeof="SoftwareApplication"&gt;
  &lt;span property="name"&gt;Angry Birds&lt;/span&gt; -

  REQUIRES &lt;span property="operatingSystem"&gt;ANDROID&lt;/span&gt;
  TYPE: &lt;span property="applicationCategory" content="GameApplication"&gt;Game&lt;/span&gt;

  RATING:
  &lt;div property="aggregateRating" typeof="AggregateRating"&gt;
    &lt;span property="ratingValue"&gt;4.6&lt;/span&gt; (
    &lt;span property="ratingCount"&gt;8864&lt;/span&gt; ratings )
  &lt;/div&gt;

  &lt;div property="offers" typeof="Offer"&gt;
    Price: $&lt;span property="price"&gt;1.00&lt;/span&gt;
    &lt;meta property="priceCurrency" content="USD" /&gt;
  &lt;/div&gt;
&lt;/div&gt;
  </pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<p>Here's an example of a software app in Microdata:</p>
<form><input/><textarea>&lt;div itemscope itemtype="https://schema.org/SoftwareApplication"&gt;
  &lt;span itemprop="name"&gt;Angry Birds&lt;/span&gt; -

  REQUIRES &lt;span itemprop="operatingSystem"&gt;ANDROID&lt;/span&gt;
  TYPE: &lt;span itemprop="applicationCategory" content="GameApplication"&gt;Game&lt;/span&gt;

  RATING:
  &lt;div itemprop="aggregateRating" itemscope itemtype="https://schema.org/AggregateRating"&gt;
    &lt;span itemprop="ratingValue"&gt;4.6&lt;/span&gt; (
    &lt;span itemprop="ratingCount"&gt;8864&lt;/span&gt; ratings )
  &lt;/div&gt;

  &lt;div itemprop="offers" itemscope itemtype="https://schema.org/Offer"&gt;
    Price: $&lt;span itemprop="price"&gt;1.00&lt;/span&gt;
    &lt;meta itemprop="priceCurrency" content="USD" /&gt;
  &lt;/div&gt;
&lt;/div&gt;
  </textarea></form>
<br/>
<devsite-code><pre>&lt;div itemscope itemtype="https://schema.org/SoftwareApplication"&gt;
  &lt;span itemprop="name"&gt;Angry Birds&lt;/span&gt; -

  REQUIRES &lt;span itemprop="operatingSystem"&gt;ANDROID&lt;/span&gt;
  TYPE: &lt;span itemprop="applicationCategory" content="GameApplication"&gt;Game&lt;/span&gt;

  RATING:
  &lt;div itemprop="aggregateRating" itemscope itemtype="https://schema.org/AggregateRating"&gt;
    &lt;span itemprop="ratingValue"&gt;4.6&lt;/span&gt; (
    &lt;span itemprop="ratingCount"&gt;8864&lt;/span&gt; ratings )
  &lt;/div&gt;

  &lt;div itemprop="offers" itemscope itemtype="https://schema.org/Offer"&gt;
    Price: $&lt;span itemprop="price"&gt;1.00&lt;/span&gt;
    &lt;meta itemprop="priceCurrency" content="USD" /&gt;
  &lt;/div&gt;
&lt;/div&gt;
  </pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines for your app to be eligible to appear as a rich result.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines,
      then Google may take <a href="https://support.google.com/webmasters/answer/2604824">manual action</a> against it. Once you have remedied the problem, you can submit your site for
      <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a rich result.
    You can also include the recommended properties to add more information about your content,
    which could provide a better user experience.</p>

<h3 id="softwareapplication"><code>SoftwareApplication</code></h3>

<p>The full definition of <code>SoftwareApplication</code> is available at
      <a href="https://schema.org/SoftwareApplication">schema.org/SoftwareApplication</a>.
    </p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>name</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the app.</p>
</td>
</tr>
<tr>
<td>
<code>offers.price</code>
</td>
<td>
<p><code><a href="https://schema.org/Offer">Offer</a></code></p>
<p>An offer to sell the app. For developers, <code>offers</code> can indicate the
              marketplaces that carry the application. For marketplaces, use <code>offers</code> to
              indicate the price of the app for a specific app instance.</p>
<p>
              If the app is available without payment, set <code>offers.price</code> to <code>0</code>. For example:
            </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  "price": 0
}</pre></devsite-code>
<p>
              If the app has a price greater than 0, we recommend also including the <code>offers.priceCurrency</code> property (or Google will try to find the right currency).
              For example:
            </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  "price": 1.00,
  "priceCurrency": "USD"
}</pre></devsite-code>
</td>
</tr>
<tr>
<td>
            Rating or review
          </td>
<td>
<p>
              A rating or review of the app. You must include one of the following properties:
            </p>
<table>
<tr>
<td>
<code>aggregateRating</code>
</td>
<td><p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code></p>
<p>The average review score of the app. Follow the
              <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
                guidelines</a> and list of required and recommended
              <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregate_rating_type_definitions">AggregateRating properties</a>.</p>
</td>
</tr>
<tr>
<td>
<code>review</code>
</td>
<td><p><code><a href="https://schema.org/Review">Review</a></code></p>
<p>A single review of the app. Follow the
              <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
                guidelines</a> and list of required and recommended
              <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">Review properties</a>.</p>
</td>
</tr>
</table>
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
<code>applicationCategory</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The type of app (for example, <code>BusinessApplication</code> or
              <code>GameApplication</code>). The value must be a supported app type.</p>
<p><b>List of supported app types</b></p>
<ul>
<li><code>GameApplication</code></li>
<li><code>SocialNetworkingApplication</code></li>
<li><code>TravelApplication</code></li>
<li><code>ShoppingApplication</code></li>
<li><code>SportsApplication</code></li>
<li><code>LifestyleApplication</code></li>
<li><code>BusinessApplication</code></li>
<li><code>DesignApplication</code></li>
<li><code>DeveloperApplication</code></li>
<li><code>DriverApplication</code></li>
<li><code>EducationalApplication</code></li>
<li><code>HealthApplication</code></li>
<li><code>FinanceApplication</code></li>
<li><code>SecurityApplication</code></li>
<li><code>BrowserApplication</code></li>
<li><code>CommunicationApplication</code></li>
<li><code>DesktopEnhancementApplication</code></li>
<li><code>EntertainmentApplication</code></li>
<li><code>MultimediaApplication</code></li>
<li><code>HomeApplication</code></li>
<li><code>UtilitiesApplication</code></li>
<li><code>ReferenceApplication</code></li>
</ul>
</td>
</tr>
<tr>
<td>
<code>operatingSystem</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The operating system(s) required to use the app (for example, <code>Windows 7</code>,
              <code>OSX 10.6</code>, <code>Android 1.6</code>)</p>
</td>
</tr>
</tbody>
</table>

<h3 id="extended-properties-for-app-subtypes">Extended properties for app subtypes</h3>

<p>For mobile applications and web applications, Google also supports
      <a href="https://schema.org/MobileApplication"><code>MobileApplication</code>
</a> and <a href="https://schema.org/WebApplication"><code>WebApplication
      </code></a>.</p>

<p>Google doesn't show a rich result for Software Apps that only have the <a href="https://schema.org/VideoGame"><code>VideoGame</code></a> type.
      To make sure that your Software App is eligible for display as a rich result, co-type the
      <a href="https://schema.org/VideoGame"><code>VideoGame</code></a>
      type with another type. For example:
    </p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": ["VideoGame", "MobileApplication"],
  ....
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
