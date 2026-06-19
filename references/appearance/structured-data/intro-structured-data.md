---
source: "https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data"
title: "Introduction to structured data markup in Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Introduction to structured data markup in Google Search

> Source: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Google Search works hard to understand the content of a page. You can help us by providing explicit
  clues about the meaning of a page to Google by including structured data on the page.
  Structured data is a standardized format for providing information about a page and classifying
  the page content; for example, on a recipe page, what are the ingredients, the cooking
  time and temperature, the calories, and so on.</p>

<h2 id="why">Why add structured data to a page?</h2>

<p>Adding structured data can enable search results that are more engaging to users and might
  encourage them to interact more with your website, which are called <i>rich results</i>.
  Here are some case studies of websites that have implemented structured data for their site:</p>

<ul>
<li>Rotten Tomatoes added structured data to 100,000 unique pages and measured a 25% higher click-through rate for pages enhanced with structured data, compared to pages without structured data.</li>
<li>The Food Network has converted 80% of their pages to enable search features, and has seen a 35% increase in visits.</li>
<li>Rakuten has found that users spend 1.5x more time on pages that implemented structured data
    than on non-structured data pages, and have a 3.6x higher interaction rate on AMP pages
    with search features vs non-feature AMP pages.</li>
<li>Nestlé has measured pages that show as rich results in search have an 82% higher click
    through rate than non-rich result pages.</li>
</ul>

<aside>Read more <a href="https://developers.google.com/search/case-studies">case studies from sites that have implemented structured data</a>.
</aside>

<h2 id="how-structured-data-works-in-google-search">How structured data works in Google Search</h2>

<p>Google uses structured data that it finds on the web to understand the content of the page,
  as well as to gather information about the web and the world in general, such as information
  about the people, books, or companies that are included in the markup. For example,
  when a recipe page has <a href="https://json-ld.org">JSON-LD</a> structured data
  (describing the title of the recipe, the author of the recipe, and other details), Google Search
  can use that information to display a rich result for the recipe:
</p>

<img alt="How a recipe web page's structured data can influence a rich result in Google Search" src="https://developers.google.com/static/search/docs/images/structured-data-explainer.png"/>

<p>Because the structured data labels each individual element of the recipe, users can search
  for your recipe by ingredient, calorie count, cook time, and so on.</p>

<aside><b>If you use a CMS, such as Wix, WordPress, or Shopify,</b> you might not be able
  to edit your HTML directly. Instead, your CMS may have a search engine settings page, or you may be able
  to install a plugin that allows you to specify structured data. Search for instructions about
  adding structured data to your CMS (for example, search for "wix structured data" or "wordpress structured data plugin").</aside>

<p>Structured data is coded using in-page markup on the page that the information applies to.
  The structured data on the page describes the content of that page. Don't create
  blank or empty pages just to hold structured data, and don't add structured data about
  information that is not visible to the user, even if the information is accurate. For more technical
  and quality guidelines, see the <a href="https://developers.google.com/search/docs/guides/sd-policies">Structured data
  general guidelines</a>. </p>

<p>The <a href="https://search.google.com/test/rich-results">Rich Results Test</a> is an easy and useful
  tool for validating your structured data, and in some cases, previewing a feature in Google Search. Try it out:
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Non-Alcoholic Piña Colada&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Non-Alcoholic Piña Colada",
      "image": [
      "https://example.com/photos/1x1/photo.jpg",
      "https://example.com/photos/4x3/photo.jpg",
      "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Mary Stone"
      },
      "datePublished": "2024-03-10",
      "description": "This non-alcoholic pina colada is everyone's favorite!",
      "recipeCuisine": "American",
      "prepTime": "PT1M",
      "cookTime": "PT2M",
      "totalTime": "PT3M",
      "keywords": "non-alcoholic",
      "recipeYield": "4 servings",
      "recipeCategory": "Drink",
      "nutrition": {
        "@type": "NutritionInformation",
        "calories": "120 calories"
      },
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 5,
        "ratingCount": 18
      },
      "recipeIngredient": [
        "400ml of pineapple juice",
        "100ml cream of coconut",
        "ice"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "name": "Blend",
          "text": "Blend 400ml of pineapple juice and 100ml cream of coconut until smooth.",
          "url": "https://example.com/non-alcoholic-pina-colada#step1",
          "image": "https://example.com/photos/non-alcoholic-pina-colada/step1.jpg"
        },
        {
          "@type": "HowToStep",
          "name": "Fill",
          "text": "Fill a glass with ice.",
          "url": "https://example.com/non-alcoholic-pina-colada#step2",
          "image": "https://example.com/photos/non-alcoholic-pina-colada/step2.jpg"
        },
        {
          "@type": "HowToStep",
          "name": "Pour",
          "text": "Pour the pineapple juice and coconut mixture over ice.",
          "url": "https://example.com/non-alcoholic-pina-colada#step3",
          "image": "https://example.com/photos/non-alcoholic-pina-colada/step3.jpg"
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Make a Non-Alcoholic Piña Colada",
        "description": "This is how you make a non-alcoholic piña colada.",
        "thumbnailUrl": [
          "https://example.com/photos/1x1/photo.jpg",
          "https://example.com/photos/4x3/photo.jpg",
          "https://example.com/photos/16x9/photo.jpg"
         ],
        "contentUrl": "https://www.example.com/video123.mp4",
        "embedUrl": "https://www.example.com/videoplayer?video=123",
        "uploadDate": "2024-02-05T08:00:00+08:00",
        "duration": "PT1M33S",
        "interactionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": { "@type": "WatchAction" },
          "userInteractionCount": 2347
        },
        "expires": "2024-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<h2 id="structured-data-vocabulary-and-format">Structured data vocabulary and format</h2>

<p>This documentation describes which properties are required, recommended, or optional for
  structured data with special meaning to Google Search. Most Search structured data uses
  <a href="https://schema.org/">schema.org</a> vocabulary, but you should rely
  on the Google Search Central documentation as definitive for Google Search behavior, rather
  than the schema.org documentation. There are more attributes and objects on schema.org that
  aren't required by Google Search; they may be useful for other search engines, services, tools, and platforms.</p>

<aside>Data-vocabulary.org markup is no longer
  eligible for Google rich result features. Learn more about
  <a href="https://developers.google.com/search/blog/2020/01/data-vocabulary">sunsetting support for data-vocabulary</a>.</aside>

<p>Be sure to check your structured data using the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> during development, and the
  <a href="https://support.google.com/webmasters/answer/7552505">Rich result status reports</a>
  after deployment, to monitor the validity of your pages, which might break
  after deployment due to templating or serving issues.</p>

<p>You must include all the required properties for an object to be eligible for appearance in
  Google Search with enhanced display. In general, defining more recommended features can make
  it more likely that your information can appear in Search results with enhanced display.
  <b>However</b>, it is more important to supply fewer but complete and accurate
  recommended properties rather than trying to provide every possible recommended property with
  less complete, badly-formed, or inaccurate data.</p>

<p>In addition to the properties and objects documented here, Google can make general use of the
  <a href="https://schema.org/sameAs"><code>sameAs</code></a> property and other
  <a href="https://schema.org/">schema.org</a>
  structured data. Some of these elements may be used to enable future Search features, if they
  are deemed useful.</p>

<h3 id="supported-formats">
  Supported formats
</h3>

<p>
  Google Search supports structured data in the following formats, unless documented otherwise.
  In general, we recommend using a format that's easiest for you to implement and maintain (in most cases,
  that's JSON-LD); all 3 formats are equally fine for Google, as long as the markup is valid and
  properly implemented per the feature's documentation.
</p>

<table>
<tr>
<th>Formats</th>
</tr>
<tr>
<td><a href="https://json-ld.org/">JSON-LD</a>* <b>(Recommended)</b></td>
<td>A JavaScript notation embedded in a <code>&lt;script&gt;</code> tag in the <code>&lt;head&gt;</code>
      and <code>&lt;body&gt;</code> elements of an HTML page. The
      markup is not interleaved with the user-visible text, which makes nested data items easier
      to express, such as the <code>Country</code> of a <code>PostalAddress</code>
      of a <code>MusicVenue</code> of an <code>Event</code>.
      Also, Google can read JSON-LD data when it is <a href="https://developers.google.com/search/docs/guides/generate-structured-data-with-javascript">dynamically
      injected into the page's contents</a>, such as by JavaScript code or embedded widgets in
      your content management system.</td>
</tr>
<tr>
<td><a href="https://html.spec.whatwg.org/multipage/microdata.html#microdata">Microdata</a></td>
<td>An open-community HTML specification used to nest structured data within HTML
      content. Like RDFa, it uses HTML tag attributes to name the properties you want
      to expose as structured data. It is typically used in the <code>&lt;body&gt;</code> element, but can be used in the <code>&lt;head&gt;</code> element.</td>
</tr>
<tr>
<td><a href="https://rdfa.info/">RDFa</a></td>
<td>An HTML5 extension that supports linked data by introducing
      <a href="https://www.w3.org/TR/rdfa-lite/#the-attributes">HTML tag attributes</a> that
      correspond to the user-visible content that you want to describe for search engines. RDFa
      is commonly used in both the <code>&lt;head&gt;</code> and <code>&lt;body&gt;</code> sections of the HTML page.</td>
</tr>
</table>

<aside>In general, Google recommends using JSON-LD for structured data if your
  site's setup allows it, as it's the easiest solution for website
  owners to implement and maintain at scale (in other words, less prone to user errors).
</aside>

<h2 id="guidelines">Structured data guidelines</h2>

<p>Be sure to follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a>, as well
  as any guidelines specific to your structured data type; otherwise your structured
  data might be ineligible for rich result display in Google Search.</p>

<h2 id="get-started">Get started with structured data</h2>

<p>If you're new to structured data, check out <a href="https://schema.org/docs/gs.html">schema.org
  beginner's guide to structured data</a>. While the guide focuses on Microdata,
  the basic ideas are relevant for JSON-LD and RDFa.</p>

<p>
  Once you're comfortable with the basics of structured data, explore the <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">list of structured data features in Google Search</a>
  and pick a feature to implement. Each guide goes into detail on how to
  implement the structured data in a way that makes your site eligible for a rich result
  appearance on Google Search.</p>

<p><a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">Choose a feature</a></p>

<h2 id="measuring">Measuring the effect of structured data</h2>

<p>You probably want to compare performance of your pages with structured data with those pages that
  don't have structured data, in order to decide if it's worth your effort. The best way to do that
  is to run a <a href="https://developers.google.com/search/docs/crawling-indexing/website-testing">before and after test on a few pages on your site</a>.
   This can be a little tricky, since page views can vary for a single page for various reasons.</p>

<ol>
<li>Take some pages on your site that are not using any structured data, and have several months of
    data in Search Console. Be sure to choose pages that won't be affected by the time of year or
    timeliness of the page content; use pages that won't change much, but are still popular enough to
    be read often enough to generate meaningful data.</li>
<li>Add structured data or other features to your pages. Confirm that your markup is valid, and
    that Google has found your structured data using the
    <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
    on your page.</li>
<li>Record the performance for a few months in the
    <a href="https://support.google.com/webmasters/answer/7576553#by_search_appearance">Performance report</a>,
    and filter by URL to compare performance of your page.</li>
</ol>

<devsite-hats-survey></devsite-hats-survey>
