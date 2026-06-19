---
source: "https://developers.google.com/search/docs/appearance/structured-data/factcheck"
title: "Fact check ( ClaimReview ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Fact check ( ClaimReview ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/factcheck
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<aside>
  We're phasing out support for <code>ClaimReview</code> markup in Google Search. However, this
  markup remains supported by the Factcheck Explorer Tool.
</aside>

<p>If you have a web page that reviews a claim made by others, you can include
  <code>ClaimReview</code> structured data on your web page. <code>ClaimReview</code> structured
  data can enable a summarized version of your fact check to display in Google Search results
  when your page appears in search results for that claim.</p>

<p>This guide describes the details on how to implement <code>ClaimReview</code> structured data.
  If you don't want to add structured data manually, you can check out the
  <a href="https://toolbox.google.com/factcheck/markuptool">Fact Check
  Markup Tool</a>. To learn more, visit
  <a href="https://toolbox.google.com/factcheck/about#fcmt">About the Fact Check
    Markup Tool</a>.</p>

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

<h2 id="example">Example</h2>

<p>Imagine a page that evaluates the claim that the earth is flat. Here is what a
  search for "the world is flat" might look like in Google Search results if the page
  provides a <code>ClaimReview</code> element (note that the actual visual design may change):</p>

<p><img alt="Single claim review associated with a page" src="https://developers.google.com/static/search/docs/images/factcheck-example-result.png"/></p>

<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>

<p>Here's an example of structured data on the page that hosts this fact check:</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The world is flat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ClaimReview",
      "url": "https://example.com/news/science/worldisflat.html",
      "claimReviewed": "The world is flat",
      "itemReviewed": {
        "@type": "Claim",
        "author": {
          "@type": "Organization",
          "name": "Square World Society",
          "sameAs": "https://example.flatworlders.com/we-know-that-the-world-is-flat"
        },
        "datePublished": "2024-06-20",
        "appearance": {
          "@type": "OpinionNewsArticle",
          "url": "https://example.com/news/a122121",
          "headline": "Square Earth - Flat earthers for the Internet age",
          "datePublished": "2024-06-22",
          "author": {
            "@type": "Person",
            "name": "T. Tellar"
          },
          "image": "https://example.com/photos/1x1/photo.jpg",
          "publisher": {
            "@type": "Organization",
            "name": "Skeptical News",
            "logo": {
              "@type": "ImageObject",
              "url": "https://example.com/logo.jpg"
            }
          }
        }
      },
      "author": {
        "@type": "Organization",
        "name": "Example.com science watch"
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": 1,
        "bestRating": 5,
        "worstRating": 1,
        "alternateName": "False"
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
    &lt;title&gt;The world is flat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ClaimReview",
      "url": "https://example.com/news/science/worldisflat.html",
      "claimReviewed": "The world is flat",
      "itemReviewed": {
        "@type": "Claim",
        "author": {
          "@type": "Organization",
          "name": "Square World Society",
          "sameAs": "https://example.flatworlders.com/we-know-that-the-world-is-flat"
        },
        "datePublished": "2024-06-20",
        "appearance": {
          "@type": "OpinionNewsArticle",
          "url": "https://example.com/news/a122121",
          "headline": "Square Earth - Flat earthers for the Internet age",
          "datePublished": "2024-06-22",
          "author": {
            "@type": "Person",
            "name": "T. Tellar"
          },
          "image": "https://example.com/photos/1x1/photo.jpg",
          "publisher": {
            "@type": "Organization",
            "name": "Skeptical News",
            "logo": {
              "@type": "ImageObject",
              "url": "https://example.com/logo.jpg"
            }
          }
        }
      },
      "author": {
        "@type": "Organization",
        "name": "Example.com science watch"
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": 1,
        "bestRating": 5,
        "worstRating": 1,
        "alternateName": "False"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Eligibility guidelines</h2>

<p>Google doesn't guarantee that fact checks will be shown in search results, even if your page is
marked up correctly according to the <a href="https://search.google.com/test/rich-results">Rich Result Test</a>. Using structured data <i>enables</i> a feature to be present,
it does not <i>guarantee</i> that it will be present. The Google algorithm programmatically
determines the eligibility for fact check rich results, depending on many variables, including
the following guidelines.</p>

<p>
For your fact check content to be eligible to display as a fact check rich result on Google
Search, you must meet the following guidelines:
</p>

<ul>
<li>Your site must have several pages marked with <code>ClaimReview</code>
    structured data.</li>
<li>You must follow all the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">structured data
    guidelines</a> and <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>.</li>
<li>There must not be any mismatch between the structured data and page content (for example, if the
    structured data indicated that the claim is true, but the content on the page said the
    claim was false). Instead, make sure that both the content and structured data match (for
    example, both indicate that the claim is true).</li>
<li>You must meet the standards for accountability, transparency, readability, and site
    misrepresentation, as articulated in our
    <a href="https://support.google.com/news/publisher-center/answer/6204050">Google
      News General Guidelines</a>.
  </li>
<li>You must have a corrections policy or have a mechanism for users to report errors.</li>
<li>Websites for political entities (such as campaigns, parties, or elected officials) aren't
    eligible for this feature.</li>
<li>Your readers can easily identify the claims and checks in the body of the article. Your
    readers are able to understand what was checked and what conclusions were reached.
  </li>
<li>You must clearly attribute the specific claim that you're assessing to a distinct
    origin (separate from your website), whether it's another website, public statement, social media, or other
    traceable source.</li>
<li>Your fact check analysis must be traceable and transparent about sources and methods, with
    citations and references to primary sources.</li>
</ul>

<h3 id="technical-guidelines">
  Technical guidelines
</h3>

<ul>
<li>To be eligible for the single fact check rich result, a page must only have one
    <code>ClaimReview</code> element. If you add multiple <code>ClaimReview</code>
    elements per page, the page won't be eligible for the single fact check rich result.
  </li>
<li>The page hosting the <code>ClaimReview</code> element must have at least a brief summary
    of the fact check and the evaluation, if not the full text.</li>
<li>A specific <code>ClaimReview</code> must only be on one page on your site. Do
    not repeat the same fact check on multiple pages, unless they are variations of the same
    page (for example, you can post the same <code>ClaimReview</code> on the mobile and desktop
    versions of a page).</li>
<li>If your website aggregates fact-check articles, ensure that all articles match the
    <a href="https://developers.google.com#guidelines">criteria</a> and that you provide an open and publicly available list of all fact-check websites
    you aggregate.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>The following structured data types are required to implement fact checks:</p>

<ul>
<li><code><a href="https://developers.google.com#claimreview">ClaimReview</a></code></li>
<li><code><a href="https://developers.google.com#claim">Claim</a></code></li>
<li><code><a href="https://developers.google.com#rating">Rating</a></code></li>
</ul>

<p>You must include the required properties for your content to be eligible for display as a rich result.
  You can also include the recommended properties to add more information about your content,
  which could provide a better user experience.</p>

<h3 id="claimreview"><code>ClaimReview</code></h3>

<p>The full definition of <code>ClaimReview</code> is available at
  <a href="https://schema.org/ClaimReview">schema.org/ClaimReview</a>.
  The Google-supported properties are the following:
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>claimReviewed</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A short summary of the claim being evaluated. Try to keep this less than 75 characters
          to minimize wrapping when displayed on a mobile device.</p>
<aside>Don't include the rating in the <code>claimReviewed</code> field.
          Instead, specify the rating in the <code>reviewRating</code> field.</aside>
</td>
</tr>
<tr>
<td><code>reviewRating</code></td>
<td><p><code><a href="https://schema.org/Rating">Rating</a></code></p>
<p>The assessment of the claim. This object supports both a numeric and a textual assessment.
         The textual value is currently the only value shown in search results.</p>
<p>Different fact-checking projects have a variety of rating schemes which can have subtle differences,
          particularly for intermediate values. It is important to document such rating schemes to clarify
          the meaning of the numeric ratings. Minimally, there must be a number to text rating system
          for all your fact checks that carry numeric scores.</p>
<ul>
<li>1 = "False"</li>
<li>2 = "Mostly false"</li>
<li>3 = "Half true"</li>
<li>4 = "Mostly true"</li>
<li>5 = "True"</li>
</ul>
<p>For more information, see <a href="https://developers.google.com#rating">Rating</a>.</p></td>
</tr>
<tr>
<td><code>url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>Link to the page hosting the full article of the fact check.</p>
<p>The domain of this URL value must be the same domain as, or a subdomain of, the
        page hosting this <code>ClaimReview</code> element. Redirects or shortened URLs (such
        as g.co/searchconsole) are not resolved, and so will not work here.</p></td>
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
<td><code>author</code></td>
<td>
<p><code><a href="https://schema.org/Organization">Organization</a></code> or <code><a href="https://schema.org/Person">Person</a></code></p>
<p>The publisher of the fact check article, not the publisher of the
           claim. The <code>author</code> must be an organization or a person. The
           <code>author</code> have at least one of the following properties:</p>
<table>
<colgroup>
<col/>
</colgroup>
<tbody>
<tr>
<td>
<code>name</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Name of the organization that is publishing the fact check.</p>
</td>
</tr>
<tr>
<td><code>url</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The URL of the publisher of the fact check. This can be a home page, contact page,
                 or other appropriate page.</p>
</td>
</tr>
</tbody>
</table>
<p>
           To help Google best
            understand authors across various features, consider following the
            <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.
         </p>
</td>
</tr>
<tr>
<td><code>itemReviewed</code></td>
<td><p><code><a href="https://schema.org/Claim">Claim</a></code></p>
<p>An object describing the claim being made. For more information, see
          <a href="https://developers.google.com#claim"><code>Claim</code>.</a></p>
<aside><b>Backwards compatibility</b>: Upon the initial launch
            of fact check, Google Search recommended <code>CreativeWork</code> as the
            <code>itemReviewed</code>. Google Search continues to support earlier markup patterns.
            Here's an example that shows the original markup style:
            <br/>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The world is flat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ClaimReview",
      "datePublished": "2024-06-22",
      "url": "https://example.com/news/science/worldisflat.html",
      "itemReviewed":
      {
        "@type": "CreativeWork",
        "author":
        {
          "@type": "Organization",
          "name": "Square World Society",
          "sameAs": "https://example.flatworlders.com/we-know-that-the-world-is-flat"
        },
        "datePublished": "2024-06-20"
      },
      "claimReviewed": "The world is flat",
      "author":
      {
        "@type": "Organization",
        "name": "Example.com science watch"
      },
      "reviewRating":
      {
        "@type": "Rating",
        "ratingValue": 1,
        "bestRating": 5,
        "worstRating": 1,
        "alternateName" : "False"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form></aside>
</td>
</tr>
</tbody>
</table>

<h3 id="claim"><code>Claim</code></h3>

<p>The full definition of <code>Claim</code> is available at
    <a href="https://schema.org/Claim">schema.org/Claim</a>.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>appearance</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code> or
            <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code></p>
<p>A link to, or inline description of, a <code>CreativeWork</code> in which this claim
            appears.</p>
<p>We recommend that you add either <code>appearance</code> or <code>firstAppearance</code>.
            You don't need to add both.</p>
</td>
</tr>
<tr>
<td><code>author</code></td>
<td><p>
<code><a href="https://schema.org/Organization">Organization</a></code> or
          <code><a href="https://schema.org/Person">Person</a></code></p>
<p>The author of the claim, not the author of the fact check. Don't include
            the <code>author</code> property if the claim doesn't have an author. If you add
            <code>author</code>, define the following properties:</p>
<table>
<colgroup>
<col/>
</colgroup>
<tbody>
<tr>
<td><code>name</code></td><td><code><a href="https://schema.org/Text">Text</a></code>, required
                <p>The publisher of the claim. The publisher can be a person or organization.</p></td></tr>
<tr><td><code>sameAs</code></td>
<td><code><a href="https://schema.org/URL">URL</a></code>, recommended
                  <p>Indicates the party that is making the claim, regardless of whether the party
                    is a <code><a href="https://schema.org/Person">Person</a></code> or
                    <code><a href="https://schema.org/Organization">Organization</a></code>. When multiple publishers
                    report on the same claim, the <code>appearance</code> property can be repeated. When
                    multiple parties are making essentially the same claim, the <code>author</code>
                    property can be repeated.</p>
<p>The URL can be:</p>
<ul>
<li>The home page of the organization that is making the claim. </li>
<li>Another definitive URL that provides information about the party that is making
                      the claim, such as a person or organization's Wikipedia or Wikidata entry.</li>
</ul>
</td>
</tr>
</tbody>
</table>
</td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code>
          or <code><a href="https://schema.org/Date">Date</a></code></p>
<p>The date when the claim was made or entered public discourse (for example, when it became
          popular in social networks).</p>
</td>
</tr>
<tr>
<td><code>firstAppearance</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code> or
          <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code></p>
<p>A link to, or inline description of, a <code>CreativeWork</code> in which this specific
          claim first appears.</p>
<p>We recommend that you add either <code>appearance</code> or <code>firstAppearance</code>.
            You don't need to add both.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="rating"><code>Rating</code></h3>

<p>The full definition of <code>Rating</code> is available at <a href="https://schema.org/Rating">schema.org/Rating</a>.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>alternateName</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The truthfulness rating assigned to <code>ClaimReview.reviewRating</code>, as a human-readible
        short word or phrase. This value is displayed
        in the fact check in search results. <b>Examples:</b> "True" or
        "Mostly true".</p>
<p>If using a longer sentence, be sure that the beginning of the sentence
        expresses the meaning, in case the sentence is truncated to fit the display. For example:
        "Mostly true in the specifics, although the overall claim is somewhat misleading"</p></td>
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
<td>
<p>
<code><a href="https://schema.org/Number">Number</a></code>
</p>
<p>For numeric ratings, the best value possible in the scale from worst to best. Must be greater than
      <code>worstRating</code>. Must be able to be evaluated as a number. <b>Example</b>:  4</p>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Same as <code>alternateName</code>, and used when <code>alternateName</code> is not
        provided, but we recommend that you specify <code>alternateName</code> instead of <code>name</code>.
      </p>
</td>
</tr>
<tr>
<td><code>ratingValue</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>A numeric rating of this claim, in the range <code>worstRating</code> —
        <code>bestRating</code> inclusive. Integer values are recommended but not required. The closer the numeric
        rating is to <code>bestRating</code>, the more true it is; the closer this value is to
        <code>worstRating</code>, the more false it is. The numeric rating must be able to
        be evaluated as a number. <b>Example</b>: 4 </p>
</td>
</tr>
<tr>
<td><code>worstRating</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>For numeric ratings, the worst value possible in a scale from worst to best. Must be less than
         <code>bestRating</code>. Must be able to be evaluated as a number. Must have a minimum value
           of 1. <b>Example</b>: 1</p>
</td>
</tr>
</tbody>
</table>

<h2 id="monitor">Monitor rich results with Search Console</h2>

<p>
   Search Console is a tool that helps you monitor how your pages perform in Google Search.
   You don't have to sign up for Search Console to be included in Google Search results,
   but it can help you understand and improve how Google sees your site. We
   recommend checking Search Console in the following cases:
  <ol>
<li><a href="https://developers.google.com#after-deploying">After deploying structured data for the first time</a></li>
<li><a href="https://developers.google.com#after-releasing">After releasing new templates or updating your code</a></li>
<li><a href="https://developers.google.com#analyzing-periodically">Analyzing traffic periodically</a></li>
</ol>

<h3 id="after-deploying">
    After deploying structured data for the first time
  </h3>
<p>
    After Google has indexed your pages, look for issues using the relevant
    <a href="https://support.google.com/webmasters/answer/7552505">Rich result status report</a>.
    Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues
    in your structured data:</p>
<ol>
<li><a href="https://developers.google.com#troubleshooting">Fix the invalid items</a>.</li>
<li><a href="https://support.google.com/webmasters/answer/9012289#test_live_page">Inspect a live URL</a> to check if the issue persists.</li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Request validation</a> using the status report.</li>
</ol>
<h3 id="after-releasing">
    After releasing new templates or updating your code
  </h3>
     When you make significant changes to your website, monitor for increases in structured data invalid items.
  <ul>
<li>If you see an <b>increase in invalid items</b>, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing
    template in a new and bad way.</li>
<li>If you see a <b>decrease in valid items</b> (not matched by an increase in invalid items), perhaps you are
      no longer embedding structured data in your pages. Use the <a href="https://support.google.com/webmasters/answer/9012289">
      URL Inspection tool</a> to learn what is causing the issue.</li>
</ul>
<h3 id="analyzing-periodically">
    Analyzing traffic periodically
  </h3>
    Analyze your Google Search traffic using the <a href="https://support.google.com/webmasters/answer/7576553">Performance Report</a>.
      The data will show you how often your page appears as a rich result in Search, how often users click on it and what is
      the average position you appear on search results. You can also automatically pull these
      results with the <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/how-tos/search_analytics">Search Console API</a>.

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
</p>
