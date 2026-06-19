---
source: "https://developers.google.com/search/docs/appearance/structured-data/sd-policies"
title: "General structured data guidelines"
last_updated: "2026-01-06 UTC"
fetched_at: "2026-06-19"
---

# General structured data guidelines

> Source: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
> Last updated: 2026-01-06 UTC
> Fetched: 2026-06-19

<p>
    To be eligible for rich result appearance in Google Search results, structured data shouldn't violate the
    <a href="https://support.google.com/websearch/answer/10622781">Content policies for Google Search</a>
    (which include our <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies</a>).
    In addition, this page details the general guidelines that apply to all structured data: they
    must be followed in order to be eligible for appearance as a rich result in Google Search.
  </p>

<p>
    If your page contains a <a href="https://support.google.com/webmasters/answer/9044175#spammy-structured-markup">structured data issue</a>,
    it can result in a manual action. A structured data manual action means that a page loses eligibility
    for appearance as a rich result; it doesn't affect how the page ranks in Google web search.
    To check if you have a manual action, open the
    <a href="https://search.google.com/search-console/manual-actions">Manual Actions report in Search Console</a>.</p>

<aside>
<p><b>Important: Google does not guarantee that your structured data will show up in search results,</b> even
      if your page is marked up correctly according to the <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.
      Here are some common reasons why:</p>
<ul>
<li>Using structured data <i>enables</i> a feature to be present, it does not
        <i>guarantee</i> that it will be present. The Google algorithm tailors
        search results to create what it thinks is the best search experience for
        a user, depending on many variables, including search history, location,
        and device type. In some cases it may determine that one feature is more
        appropriate than another, or even that a <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result">text result</a> is best.</li>
<li>The structured data is not <a href="https://developers.google.com#relevance">representative of the main content of the page</a>,
        or is potentially misleading.</li>
<li>The structured data is incorrect in a way that the Rich Results Test was not able
        to catch.</li>
<li>The content referred to by the structured data is <a href="https://developers.google.com#hidden">hidden from the user</a>.</li>
<li>The page doesn't meet the guidelines for structured data described on this page, the
        guidelines for a specific structured data feature, the <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>,
        or the <a href="https://support.google.com/websearch/answer/10622781">Content policies for Google Search</a>.</li>
</ul>
</aside>

<h2 id="technical-guidelines">Technical guidelines</h2>

<p>You can test compliance with technical guidelines using the
    <a href="https://search.google.com/test/rich-results">Rich Results Test</a> and the <a href="https://support.google.com/webmasters/answer/9012289">
        URL Inspection tool</a>, which catch most technical errors.</p>

<h3 id="format">Format</h3>

<p>In order to be eligible for rich results, mark up your site's pages
    using one of <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#structured-data-format">three supported formats</a>:</p>

<ul>
<li>JSON-LD (recommended)</li>
<li>Microdata</li>
<li>RDFa</li>
</ul>

<h3 id="access">Access</h3>

<p> Don't block your structured data pages to Googlebot using robots.txt, <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code></a>,
    or any other access control methods.</p>

<h2 id="quality-guidelines">Quality guidelines</h2>

<p>These quality guidelines are not easily testable using an automated tool.
    Violating a quality guideline can prevent syntactically correct structured data from being
    displayed as a rich result in Google Search, or possibly cause it
    to be <a href="https://support.google.com/webmasters/answer/3498001">marked as spam</a>.</p>

<h3 id="content">Content</h3>

<ul>
<li>Follow the <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies for Google web search</a>.</li>
<li>Provide up-to-date information. We won't show a rich result for time-sensitive
      content that is no longer relevant.</li>
<li>Provide original content that you or your users have generated.</li>
<li><b>Don't</b> mark up content that is not visible to readers of the page. For example, if the JSON-LD
        markup describes a performer, the HTML body must describe that same performer.</li>
<li><b>Don't</b> mark up irrelevant or misleading content, such as fake reviews or content
        unrelated to the focus of a page.</li>
<li><b>Don't</b> use structured data to deceive or mislead users. Don't impersonate any person or
      organization, or misrepresent your ownership, affiliation, or primary purpose.</li>
<li>Content in structured data must also follow the additional content guidelines or policies, as
      documented in the specific feature guide. For example, content in <code>JobPosting</code>
      structured data must follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/job-posting#content-policies">job posting content policies</a>.</li>
</ul>

<h3 id="relevance">Relevance</h3>

<p>Your structured data must be a true representation of the page content. Here
    are some examples of irrelevant data:</p>

<ul>
<li>A sports live streaming site labeling broadcasts as local events.</li>
<li>A woodworking site labeling instructions as recipes.</li>
</ul>

<h3 id="completeness">Completeness</h3>

<ul>
<li>Specify all required properties listed in the <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">documentation for your specific rich result type</a>. Items that are missing required properties are not eligible for rich results.</li>
<li>The more recommended properties that you provide, the higher quality the result is to
      users. For example: users prefer job postings with explicitly stated
      salaries than those without; users prefer recipes with actual user reviews and genuine
      star ratings (note that reviews or ratings not by actual users may result in
      <a href="https://support.google.com/webmasters/answer/3498001">manual action</a>). Rich result
      ranking takes extra information into consideration.</li>
</ul>

<h3 id="location">Location</h3>

<ul>
<li>Put the structured data on the page that it describes, unless specified otherwise
      by the documentation.</li>
<li>If you have duplicate pages for the same content, we recommend placing the same structured
      data on all page duplicates, not just on the canonical page.</li>
</ul>

<h3 id="specificity">Specificity</h3>

<ul>
<li>Try to use the most specific applicable type and property names defined by schema.org
      for your markup.</li>
<li>Follow all additional guidelines given in the <a href="https://developers.google.com/search/docs/guides/search-gallery">
    documentation for your specific rich result type</a>.</li>
</ul>

<h3 id="images">Images</h3>

<ul>
<li>When specifying an image as a structured data property, make sure that the image is relevant
      to the page that it's on. For example, if you define the <code>image</code> property of <code>NewsArticle</code>,
      the image must be relevant to that news article.</li>
<li>All image URLs specified in structured data must be crawlable and indexable. Otherwise, Google Search can't find and
      display them on the search results page. To check if Google can access your URLs, use
      the <a href="https://support.google.com/webmasters/answer/9012289">URL
      Inspection tool</a>.</li>
</ul>

<h3 id="multiple-items">Multiple items on a page</h3>

<p>Multiple items on a page means that there is more than one kind of thing on a page. For
    example, a page could contain a recipe, a video that shows how to make that recipe,
    and breadcrumb information for how people can discover that recipe. All of this user-visible
    information can also be marked up with structured data, which makes it easier for search engines
    like Google Search to understand the information on a page. When you add more items that
    apply to a page, Google Search has a fuller picture of what the page is about and can display
    that page in different search features.
  </p>

<img alt="A recipe rich result that shows both a video and reviews" src="https://developers.google.com/static/search/docs/images/multiple-items-rich-result.png"/>

<p>
     Google Search understands multiple items on a page, whether you nest the items
    or specify each item individually:
  </p>

<ul>
<li><b>Nesting</b>: When there is one main item, and additional items are grouped
        under the main item. This is particularly helpful when grouping related items (for example,
        a recipe with a video and reviews).</li>
<li><b>Individual items</b>: When each item is a separate block on the same page.
      <aside>If there are items that are more helpful when
        they are linked together (for example, a recipe and a video), use <code>@id</code> in both
        the recipe and the video items to specify that the video is about the recipe on the
        page. If you didn't link the items together, Google Search may not know that it can show the
        video as a Recipe rich result.</aside></li>
</ul>

<p>These examples are trimmed for brevity, and they don't
    include all the required and recommended properties for the features. For a full example, refer to the
    <a href="https://developers.google.com/search/docs/guides/search-gallery">specific structured data type documentation</a>.</p>

<devsite-selector>
<section>
<h3 id="nesting">Nesting</h3>
<p>
      Here's an example of nested structured data, where <code>Recipe</code> is the main item, and <code>aggregateRating</code> and <code>video</code> are nested in the <code>Recipe</code>.
    </p>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;How To Make Banana Bread&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Banana Bread Recipe",
      "description": "The best banana bread recipe you'll ever find! Learn how to use up all those extra bananas.",
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 4.7,
        "ratingCount": 123
      },
      "video": {
        "@type": "VideoObject",
        "name": "How To Make Banana Bread",
        "description": "This is how you make banana bread, in 5 easy steps.",
        "contentUrl": "https://www.example.com/video123.mp4"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="individual-items">Individual items</h3>
<p>
      Here's an example of individual items of structured data. There are two, distinct items: <code>Recipe</code> and <code>BreadcrumbList</code>.
    </p>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;How To Make Banana Bread&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [{
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Banana Bread Recipe",
      "description": "The best banana bread recipe you'll ever find! Learn how to use up all those extra bananas."
    },
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [{
        "@type": "ListItem",
        "position": 1,
        "name": "Recipes",
        "item": "https://example.com/recipes"
      },{
        "@type": "ListItem",
        "position": 2,
        "name": "Bread recipes",
        "item": "https://example.com/recipes/bread-recipes"
      },{
        "@type": "ListItem",
        "position": 3,
        "name": "How To Make Banana Bread"
      }]
    }]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</devsite-selector>

<h4 id="additional-tips">
    Additional tips
  </h4>

<ul>
<li>To make sure that Google Search understands what the main purpose of the page is, include
      the main type of structured data that reflects the main focus of the page. For example, if a
      page is mainly about a recipe, make sure to include
      <a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe structured
      data</a> in addition to <a href="https://developers.google.com/search/docs/appearance/structured-data/video">Video</a> and
      <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet">Review</a> structured data. This is an opportunity for that
      page to be eligible for multiple search appearances (recipe rich results, video search, and
      review snippets). If the page only contained Video structured data, Google Search wouldn't know
      enough about the page to also display it as a recipe rich result.</li>
<li>To ensure that the page fully represents the content that's visible to users, make sure all
      structured data items are complete. For example, if you include multiple reviews, make sure
      that you include all of the reviews that are visible to people on the page. If a page didn't
      mark up all of the reviews on a page, this would be misleading for people who expect to see
      all of those reviews, based on the appearance of the page in Search results.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
