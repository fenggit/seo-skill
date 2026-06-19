---
source: "https://developers.google.com/search/docs/appearance/structured-data/employer-rating"
title: "Employer aggregate rating ( EmployerAggregateRating ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Employer aggregate rating ( EmployerAggregateRating ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/employer-rating
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      If your site publishes user-generated ratings about hiring organizations, add
      <code>EmployerAggregateRating</code> structured data to your site.
      <code>EmployerAggregateRating</code> is an evaluation of a hiring organization
      compiled from many users. Adding <code>EmployerAggregateRating</code> can
      provide job seekers with ratings about a hiring organization to help them choose a job. It
      also offers prominent brand placement in the enriched job search experience on Google.
    </p>

<aside>
      During the beta phase, we recommended adding
      <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet">review snippet structured data</a> for your
      page to be eligible for the jobs enriched search results. If you currently have review snippet
      structured data on your site, we recommend that you transition from review snippet structured
      data to <code>EmployerAggregateRating</code> structured data soon.
    </aside>

<aside>
<b>Does your site provide job postings?</b> Consider adding
      <a href="https://developers.google.com/search/docs/appearance/structured-data/job-posting"><code>JobPosting</code> structured data</a>.
    </aside>

<img alt="Employer rating example in search results" src="https://developers.google.com/static/search/docs/images/employer-aggregate-rating01.png"/>

<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>

<h2 id="example">Example</h2>

<p>Here's an example for <code>EmployerAggregateRating</code> using JSON-LD code.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;World's Best Coffee Shop&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type": "EmployerAggregateRating",
      "itemReviewed": {
        "@type": "Organization",
        "name" : "World's Best Coffee Shop",
        "sameAs" : "https://example.com"
      },
      "ratingValue": 91,
      "bestRating": 100,
      "worstRating": 1,
      "ratingCount" : "10561"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;World's Best Coffee Shop&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type": "EmployerAggregateRating",
      "itemReviewed": {
        "@type": "Organization",
        "name" : "World's Best Coffee Shop",
        "sameAs" : "https://example.com"
      },
      "ratingValue": 91,
      "bestRating": 100,
      "worstRating": 1,
      "ratingCount" : "10561"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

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

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines to be eligible to appear in the Google job search experience.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines, then Google may take <a href="https://support.google.com/webmasters/answer/2604824">manual action</a> against it. Once you have remedied the problem, you can submit your site for <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/enriched-search-results">Enriched search quality guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Make sure that the ratings are available to users from the page where you add <code>EmployerAggregateRating</code> structured data. It must be immediately obvious to users that the page has rating content.</li>
<li>Provide rating information about a specific hiring organization, not about a category or a list of items. For example, "top 10 best places to work" and "tech companies" aren't specific hiring organizations. </li>
<li>By default, Google assumes that your site uses a 5-point scale, where 5 is the best possible rating and 1 is the worst, but you can use any other scale. If you use a different scale, you can specify the best and worst ratings, and Google scales that to the 5-star system.</li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<ul>
<li>Users must be able to post their own ratings on your site and your site must host those user ratings.</li>
<li>The number of ratings must reflect actual ratings that users provide.</li>
<li>The aggregate score must be accurately derived from the provided ratings.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>This section describes the structured data types related to employer aggregate ratings. You must
  include the required properties for your content to be eligible for display in enhanced search results.</p>

<h3 id="employer-aggregate-rating-definition"><code>EmployerAggregateRating</code></h3>

<p>The full definition of <code>EmployerAggregateRating</code> is avalailable at
      <a href="https://schema.org/EmployerAggregateRating">schema.org/EmployerAggregateRating</a>.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>itemReviewed</code></td>
<td><p><code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The organization that is being rated. The <code>itemReviewed</code> property must point to a <a href="https://schema.org/Organization">schema.org/Organization</a> that represents the company being rated.
          For example:</p>
<devsite-code><pre>{
  "@context" : "https://schema.org/",
  "@type": "EmployerAggregateRating",
  "itemReviewed": {
    "@type": "Organization",
    "name" : "World's Best Coffee Shop",
    "sameAs" : "https://www.worlds-best-coffee-shop.example.com"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>ratingCount</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The total number of ratings of the organization on your site. At least one of <code>ratingCount</code> or <code>reviewCount</code> is required.</p></td>
</tr>
<tr>
<td><code>ratingValue</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code> or
             <code><a href="https://schema.org/Text">Text</a></code></p>
<p>A numerical quality rating for the item, either a number, fraction, or percentage (for example, "4", "60%", or "6 / 10").
            Google understands the scale for fractions and percentages, since the scale is
            implied in the fraction itself or the percentage. The default scale for numbers is a
            5-point scale, where 1 is the lowest value and 5 is the highest value.  If another scale is
            intended, use <code>bestRating</code>
            and <code>worstRating</code>.</p>
</td>
</tr>
<tr>
<td>
<code>reviewCount</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>Specifies the number of people who provided a review with or without an accompanying
          rating. At least one of <code>ratingCount</code> or <code>reviewCount</code> is required.
        </p>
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
<td><code>bestRating</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The highest value allowed in this rating system. If <code>bestRating</code>
          is omitted, 5 is assumed.
        </p></td>
</tr>
<tr>
<td><code>worstRating</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The lowest value allowed in this rating system. If <code>worstRating</code>
          is omitted, 1 is assumed. </p></td>
</tr>
</tbody>
</table>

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
