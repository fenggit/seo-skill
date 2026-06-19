---
source: "https://developers.google.com/search/docs/appearance/structured-data/carousel"
title: "Carousel ( ItemList ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Carousel ( ItemList ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/carousel
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>A carousel is a list-like rich result that people can swipe through on mobile devices. It
  displays multiple cards from the same site (also known as a host carousel). To be eligible for a
  host carousel rich result for your site, add <code>ItemList</code> structured data in
  combination with one of the following supported structured data features:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course list</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business#carousel">Restaurant</a></li>
</ul>

<p>
  Here's how carousels can look in Google Search when you add <code>ItemList</code> markup in combination
  with a supported content type:
</p>

<img alt="An illustration of how a course list can appear in Google Search. It shows 3 different courses from the same website in a list format that users can explore and select a specific course" src="https://developers.google.com/static/search/docs/images/course-carousel-rich-result.png"/>

<img alt="An illustration of how a movie host carousel can appear in Google Search. It shows 3 different movies from the same website in a carousel format that users can explore and select a specific movie" src="https://developers.google.com/static/search/docs/images/movie-rich-result.png"/>

<aside><b>Note</b>: There are other carousel-like features on Google
  Search, like Top stories, that show results from different sites. You can't control those
  types of carousels with carousel markup.</aside>

<h2 id="add-structured-data">Add structured data</h2>

<p>
  Structured data is a standardized format for providing information about a page and classifying the page
  content. If you're new to structured data, you can learn more about
  <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
</p>

<p>
  Here's an overview of how to add structured data to your site.</p>

<ol>
<li>Decide which page will contain the carousel structured data. There are two options:
    <ul>
<li><b><a href="https://developers.google.com#summary">Summary page and multiple detail pages</a></b>: The summary page has a short
        description of each item in the list, and each description points to a separate detail page
        that is focused entirely on one item. For example, a summary page that lists the best cookie
        recipes, and each description links out to the full recipe for each cookie.</li>
<li><b><a href="https://developers.google.com#all-in-one">A single, all-in-one-page list</a></b>: A single page that contains all
        list information, including full text of each item. For example, a list of the top movies in
        2020, all contained on one page.</li>
</ul>
</li>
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
<li>Add the required and recommended properties for the specific content type that the carousel is about:
    <ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business#carousel">Restaurant</a></li>
</ul>
</li>
<li>Follow the <a href="https://developers.google.com#guidelines">guidelines</a>.</li>
<li>Validate your code using the
  <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.</li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
    accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
    login requirements. If the page looks okay, you can
    <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to
      recrawl your URLs</a>.
  <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
    may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You can automate this with the
    <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h3 id="summary">Summary page and multiple detail pages</h3>

<p>The <b>summary page</b> has a short description of each item in the list. Each
  description points to a separate <b>details page</b> that is focused entirely on one
  item.
</p>

<h4 id="summary-page">
  Summary page
</h4>

<p>
  The summary page defines an <code>ItemList</code>, where each <code>ListItem</code> has
  only three properties: <code>@type</code> (set to <code>ListItem</code>),
  <code>position</code> (the position in the list), and <code>url</code> (the URL of a page with
  full details about that item).
</p>

<p>
  Here's an example of what the summary page looks like:
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Best cookie recipes&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context":"https://schema.org",
      "@type":"ItemList",
      "itemListElement":[
        {
          "@type":"ListItem",
          "position":1,
          "url":"https://example.com/peanut-butter-cookies.html"
        },
        {
          "@type":"ListItem",
          "position":2,
          "url":"https://example.com/triple-chocolate-chunk.html"
        },
        {
          "@type":"ListItem",
          "position":3,
          "url":"https://example.com/snickerdoodles.html"
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here are the best cookie recipes of all time.
    &lt;/p&gt;
    &lt;h2&gt;
      Peanut Butter Cookies
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/peanut-butter-cookies.html"&gt;Peanut Butter Cookie recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
    &lt;h2&gt;
      Triple Chocolate Chunk Cookies
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/triple-chocolate-chunk.html"&gt;Triple Chocolate Chunk Cookies recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
    &lt;h2&gt;
      Snickerdoodles
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/snickerdoodles.html"&gt;Snickerdoodles recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Best cookie recipes&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context":"https://schema.org",
      "@type":"ItemList",
      "itemListElement":[
        {
          "@type":"ListItem",
          "position":1,
          "url":"https://example.com/peanut-butter-cookies.html"
        },
        {
          "@type":"ListItem",
          "position":2,
          "url":"https://example.com/triple-chocolate-chunk.html"
        },
        {
          "@type":"ListItem",
          "position":3,
          "url":"https://example.com/snickerdoodles.html"
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here are the best cookie recipes of all time.
    &lt;/p&gt;
    &lt;h2&gt;
      Peanut Butter Cookies
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/peanut-butter-cookies.html"&gt;Peanut Butter Cookie recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
    &lt;h2&gt;
      Triple Chocolate Chunk Cookies
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/triple-chocolate-chunk.html"&gt;Triple Chocolate Chunk Cookies recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
    &lt;h2&gt;
      Snickerdoodles
    &lt;/h2&gt;
    &lt;p&gt;
      This &lt;a href="https://example.com/snickerdoodles.html"&gt;Snickerdoodles recipe&lt;/a&gt; is the tastiest one you'll find.
    &lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h4 id="details-page">
  Details page
</h4>

<p>
  The details page defines the specific structured data type that the carousel is about. For example,
  if the summary page is about the best cookie recipes, each detail page would contain
  <code>Recipe</code> structured data for a specific recipe.</p>

<p>
  Here's an example of what the detail pages look like:
</p>

<div>
<section>
<h4 id="peanut-butter-cookies">
      Peanut butter cookies
    </h4>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Peanut Butter Cookies&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Peanut Butter Cookies",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Peanut Butter Cookie recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "peanut butter, cookies",
      "recipeYield": 24,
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
        "2 cups of peanut butter",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the peanut butter and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Peanut Butter Cookies",
        "description": "This is how you make peanut butter cookies.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make peanut butter cookies.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the peanut butter and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Peanut Butter Cookies&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Peanut Butter Cookies",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Peanut Butter Cookie recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "peanut butter, cookies",
      "recipeYield": 24,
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
        "2 cups of peanut butter",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the peanut butter and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Peanut Butter Cookies",
        "description": "This is how you make peanut butter cookies.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make peanut butter cookies.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the peanut butter and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="triple-chocolate-chunk-cookies">
      Triple Chocolate Chunk Cookies
    </h4>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Triple Chocolate Chunk Cookies&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Triple Chocolate Chunk Cookies",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Triple Chocolate Chunk Cookie recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "chocolate, cookies",
      "recipeYield": 24,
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
        "2 cups of melted chocolate",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the chocolate and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Triple Chocolate Chunk Cookies",
        "description": "This is how you make peanut butter cookies.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make Triple Chocolate Chunk Cookies.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the chocolate and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Triple Chocolate Chunk Cookies&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Triple Chocolate Chunk Cookies",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Triple Chocolate Chunk Cookie recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "chocolate, cookies",
      "recipeYield": 24,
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
        "2 cups of melted chocolate",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the chocolate and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Triple Chocolate Chunk Cookies",
        "description": "This is how you make peanut butter cookies.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make Triple Chocolate Chunk Cookies.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the chocolate and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="snickerdoodles">Snickerdoodles</h4>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Snickerdoodles&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Snickerdoodles",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Snickerdoodles recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "cinnamon sugar, cookies",
      "recipeYield": 24,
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
        "2 cups of cinnamon",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the cinnamon and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Snickerdoodles",
        "description": "This is how you make snickerdoodles.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make snickerdoodles.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the cinnamon and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Snickerdoodles&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Recipe",
      "name": "Snickerdoodles",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "author": {
        "@type": "Person",
        "name": "Wendy Darling"
      },
      "datePublished": "2024-03-10",
      "description": "This Snickerdoodles recipe is everyone's favorite",
      "prepTime": "PT10M",
      "cookTime": "PT25M",
      "totalTime": "PT35M",
      "recipeCuisine": "French",
      "recipeCategory": "Cookies",
      "keywords": "cinnamon sugar, cookies",
      "recipeYield": 24,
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
        "2 cups of cinnamon",
        "1/3 cup of sugar"
      ],
      "recipeInstructions": [
        {
          "@type": "HowToStep",
          "text": "Mix together the cinnamon and sugar."
        },
        {
          "@type": "HowToStep",
          "text": "Roll cookie dough into small balls and place on a cookie sheet."
        },
        {
          "@type": "HowToStep",
          "text": "Bake for 25 minutes."
        }
      ],
      "video": {
        "@type": "VideoObject",
        "name": "How to Snickerdoodles",
        "description": "This is how you make snickerdoodles.",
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
        "expires": "2025-02-05T08:00:00+08:00"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Here's how to make snickerdoodles.
    &lt;/p&gt;
    &lt;ol&gt;
      &lt;li&gt;Mix together the cinnamon and sugar.&lt;/li&gt;
      &lt;li&gt;Roll cookie dough into small balls and place on a cookie sheet.&lt;/li&gt;
      &lt;li&gt;Bake for 25 minutes.&lt;/li&gt;
    &lt;/ol&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="all-in-one">Single, all-in-one-page list</h3>

<p>
  A single, all-in-one-page list contains all carousel information, including full text of each
  item. For example, a list of the top movies in 2020, all contained on one page. This page doesn't
  link out to other detail pages.
</p>

<p>
  Here's an example of a single, all-in-one-page:
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Best Movies from the Oscars - 2024&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Movie",
            "url": "https://example.com/2024-best-picture-noms#a-star-is-born",
            "name": "A Star Is Born",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-10-05",
            "director": {
                "@type": "Person",
                "name": "Bradley Cooper"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 5
              },
              "author": {
                "@type": "Person",
                "name": "John D."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 90,
                "bestRating": 100,
                "ratingCount": 19141
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Movie",
            "name": "Bohemian Rhapsody",
            "url": "https://example.com/2024-best-picture-noms#bohemian-rhapsody",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-11-02",
            "director": {
                "@type": "Person",
                "name": "Bryan Singer"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 3
              },
              "author": {
                "@type": "Person",
                "name": "Vin S."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 61,
                "bestRating": 100,
                "ratingCount": 21985
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Movie",
            "name": "Black Panther",
            "url": "https://example.com/2024-best-picture-noms#black-panther",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-02-16",
            "director": {
                "@type": "Person",
                "name": "Ryan Coogler"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 2
              },
              "author": {
                "@type": "Person",
                "name": "Trevor R."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 96,
                "bestRating": 100,
                "ratingCount": 88211
              }
            }
          }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Best Movies from the Oscars - 2024&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Movie",
            "url": "https://example.com/2024-best-picture-noms#a-star-is-born",
            "name": "A Star Is Born",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-10-05",
            "director": {
                "@type": "Person",
                "name": "Bradley Cooper"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 5
              },
              "author": {
                "@type": "Person",
                "name": "John D."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 90,
                "bestRating": 100,
                "ratingCount": 19141
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Movie",
            "name": "Bohemian Rhapsody",
            "url": "https://example.com/2024-best-picture-noms#bohemian-rhapsody",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-11-02",
            "director": {
                "@type": "Person",
                "name": "Bryan Singer"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 3
              },
              "author": {
                "@type": "Person",
                "name": "Vin S."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 61,
                "bestRating": 100,
                "ratingCount": 21985
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Movie",
            "name": "Black Panther",
            "url": "https://example.com/2024-best-picture-noms#black-panther",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-02-16",
            "director": {
                "@type": "Person",
                "name": "Ryan Coogler"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 2
              },
              "author": {
                "@type": "Person",
                "name": "Trevor R."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 96,
                "bestRating": 100,
                "ratingCount": 88211
              }
            }
          }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>For your page to be eligible for a carousel rich result, you must follow the
  <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a> and <a href="https://developers.google.com/search/docs/guides/sd-policies">general structured data guidelines</a>.
  In addition, the following guidelines apply to carousel structured data:</p>

<ul>
<li>All items in the list must be of the same type. For example, if a list is about recipes,
    only include <code>Recipe</code> items. Don't mix different types.</li>
<li>Make sure that the carousel structured data is complete and contains all the items that are
    listed on the page. </li>
<li>The text visible to the user must be similar to the information contained in the structured
    data on the page.</li>
<li>Items shown in list format will be shown in the order specified by the <code>position</code>
    property.</li>
</ul>

<h2 id="validate">
  Validate and deploy structured data
</h2>

<ol>
<li>Validate your code using the
    <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.
    For a <a href="https://developers.google.com#summary">summary page</a>, there are some things you need to verify yourself:
    <ul>
<li>Check that <code>itemListElement</code> contains two or more <code>ListItem</code> elements.</li>
<li>Make sure that all of the <code>ListItem</code> elements are the same type (for example, they are all about recipes).</li>
<li>Validate each URL that's mentioned in the list using the Rich Results Test. Each page in the list
        must contain valid structured data, per the documentation for the supported content
        type that the list is about:
        <a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a>,
        <a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course</a>,
        <a href="https://developers.google.com/search/docs/appearance/structured-data/local-business#carousel-example">Restaurant</a>,
        <a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a>.</li>
</ul>
</li>
<li>Deploy a few pages that include your structured data and use the
    <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
    accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
    login requirements. If the page looks okay, you can
    <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
  <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
    may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You can automate this with the
    <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a rich
  result.</p>

<h3 id="item-list"><code>ItemList</code></h3>

<p><code>ItemList</code> is the  container item that holds all elements in the list. If used on a
  <a href="https://developers.google.com#summary">summary page</a>, all URLs in the list must point to different pages on the same domain. If used on
  an <a href="https://developers.google.com#all-in-one">all-in-one-page list</a>, all URLs must point to an anchor on the page that's hosting the list
  structured data.</p>

<p>The full definition of <code>ItemList</code> is
  available at <a href="https://schema.org/ItemList">schema.org/ItemList</a>.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>itemListElement</code></td>
<td><p><code><a href="https://schema.org/ListItem">ListItem</a></code></p>
<p>List of items. To specify a list, define an <code>ItemList</code> that contains at least
        two <code>ListItem</code> elements. All items must be of the same type. See <code>
<a href="https://developers.google.com#list-item">ListItem</a></code> for details.</p></td>
</tr>
</tbody>
</table>

<h3 id="list-item"><code>ListItem</code></h3>

<p><code>ListItem</code> contains details about an individual item in the list.</p>

<ul>
<li>If this is a <a href="https://developers.google.com#summary">summary page</a>, include only
    the <code>type</code>, <code>position</code>, and <code>url</code> properties in the <code>ListItem</code>.</li>
<li>If this is an <b>all-in-one-page list</b>, include all the additional schema.org
    properties for the data type that it describes. The supported data types are:
    <ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business#carousel">Restaurant</a></li>
</ul>
</li>
</ul>

<p>The full definition of <code>ListItem</code> is available at
  <a href="https://schema.org/ListItem">schema.org/ListItem</a>.</p>

<div>
<section>
<h4 id="summary-pages">
      Summary pages
    </h4>
<p>
      The following properties apply to summary pages:
    </p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>position</code>
</td>
<td>
<p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The item's position in the carousel. This is a 1-based number.</p>
</td>
</tr>
<tr>
<td>
<code>url</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The canonical URL of the item detail page. All URLs in the list must be unique, but live
              on the same domain (the same domain or sub/super domain as the current page).</p>
</td>
</tr>
</tbody>
</table>
</section>
<section>
<h4 id="all-in-one-pages">
      All-in-one pages
    </h4>
<p>
      The following properties apply to all-in-one pages:
    </p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>item</code>
</td>
<td>
<p><code><a href="https://schema.org/Thing">Thing</a></code></p>
<p>An individual thing in a list. Populate this object with the following values, plus all the
            properties of the specific structured data type being described:</p>
<ul>
<li><code><a href="https://developers.google.com#item-name">item.name</a></code></li>
<li><code><a href="https://developers.google.com#item-url">item.url</a></code></li>
<li>Any other properties required for this data type, as described in schema.org and the rules
              described in the documents for your content type:
              <ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business#carousel">Restaurant</a></li>
</ul>
<b>Example</b>: For a recipe, you would provide <code>prepTime</code> and <code>image</code>
              properties.</li>
</ul>
</td>
</tr>
<tr>
<td>
<code>item.name</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The string name of the item. The <code>item.name</code> is displayed as the title of an
              individual item in the carousel. HTML formatting is ignored.</p>
</td>
</tr>
<tr>
<td>
<code>item.url</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The fully-qualified URL and page anchor to this item on the page. The URL must be
              the current page, and you must include an HTML anchor (<code>&lt;a&gt;</code> tag or
              <code>name</code> or <code>id</code> value) in your page near the user-visible text.
              <b>Example</b>: <code>https://example.org/recipes/pies#apple_pie</code>.</p>
</td>
</tr>
<tr>
<td>
<code>position</code>
</td>
<td>
<p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The item's position in the carousel. This is a 1-based number.</p>
</td>
</tr>
</tbody>
</table>
</section>
</div>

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
