---
source: "https://developers.google.com/search/docs/appearance/structured-data/recipe"
title: "Recipe ( Recipe , HowTo , ItemList ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Recipe ( Recipe , HowTo , ItemList ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/recipe
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Help users find your recipe content by telling Google about your recipe with structured data.
    When you provide information such as reviewer ratings, cooking and
    preparation times, and nutrition information, Google can better understand your recipe and
    present it to users in interesting ways. Recipes can appear in Google Search results and
    Google Images.</p>

<img alt="An illustration of how recipe rich results can appear in Google Search. It contains 4 rich results from different websites, with details about how long it takes to cook the recipe, an image, and review information." src="https://developers.google.com/static/search/docs/images/recipe-rich-result-google-search.png"/>

<img alt="An illustration of how a recipes can appear in Google Images. There are 6 images results showing different food items, with 3 results containing a recipe badge that tells the user it's a recipe" src="https://developers.google.com/static/search/docs/images/recipes-in-google-images.png"/>

<p>Based on how you mark up your content, your recipes can be eligible for the following enhancements:</p>

<table>
<tbody>
<th><b>Recipe enhancements</b></th>
<tr>
<td><b>Recipe host carousel</b>: Enable users to explore your recipe gallery
          pages by adding <a href="https://developers.google.com#item-list"><code>ItemList</code> structured data</a>.
          </td>
<td>
<img alt="An illustration of how a recipe host carousel can appear in Google Search. It shows 3 different recipes from the same website in a carousel format that users can explore and select a specific recipe" src="https://developers.google.com/static/search/docs/images/recipe-host-carousel-rich-result.png"/>
</td>
</tr>
</tbody>
</table>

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

<p>Here are some examples of recipes using JSON-LD code.</p>

<aside><b>Note</b>: The actual appearance in Search results might
    be different. Preview the structured data in the Rich Results Test for the most up-to-date
    layout.</aside>

<h3 id="search-only-example">Recipe on Search</h3>

<p>Here's an example of a page that's eligible to be displayed on Search.</p>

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

<devsite-code><pre>&lt;html&gt;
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
&lt;/html&gt;</pre></devsite-code>

<h3 id="carousel-example">Carousel</h3>

<p>Here's an example of a recipe summary page (a page with a list of recipes) with <code><a href="https://developers.google.com#item-list">itemList</a></code> structured data. This content may be eligible to be displayed in a grid in Search results.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Grandma's Best Pie Recipes&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "url": "https://example.com/apple-pie.html"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "url": "https://example.com/blueberry-pie.html"
        },
        {
          "@type": "ListItem",
          "position": 3,
          "url": "https://example.com/cherry-pie.html"
        }]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Grandma's Best Pie Recipes&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "url": "https://example.com/apple-pie.html"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "url": "https://example.com/blueberry-pie.html"
        },
        {
          "@type": "ListItem",
          "position": 3,
          "url": "https://example.com/cherry-pie.html"
        }]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>
      You must follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data
      guidelines</a> for your markup to be eligible to appear in Search results.
    <aside>If you violate these policies, your recipe might not show up as a rich result,
      but your content will still appear in Search results. Read about
      <a href="https://support.google.com/webmasters/answer/3498001">Spammy Structured Markup</a>.</aside>
<p>The following guidelines apply to <code>Recipe</code> structured data.</p>
<ul>
<li>Use <code>Recipe</code> structured data for content about preparing a particular dish. For example,
        "facial scrub" or "party ideas" are not valid names for a dish.</li>
<li>To enable your recipes to appear in a
        <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel">carousel</a> or grid, you must follow these
        guidelines:
        <ul>
<li>Provide <code>ItemList</code> structured data to summarize the recipes for your list.
          You can provide <code>ItemList</code> structured data separately or together with recipe
          structured data.</li>
<li>Your site must have a summary page that lists all the recipes in the collection. For
            example, when a user clicks the summary link from Search results, they are properly
            directed to a page on your site listing the recipes related to their search.</li>
</ul>
</li>
</ul>
<h2 id="structured-data-type-definitions">Structured data type definitions</h2>
<p>You must include the required properties for your content to be eligible for display as a rich
      result in Google Search. You can also include the recommended properties to add more information
      about your content, which could provide a better user experience.</p>
<h3 id="recipe-properties"><code>Recipe</code></h3>
<p>
      Mark up your recipe content with the following properties of the
      schema.org <a href="https://schema.org/Recipe"><code>Recipe</code></a> type. The full definition of
      <code>Recipe</code> is available at
      <a href="https://schema.org/Recipe">schema.org/Recipe</a>.
      The Google-supported properties are the following:
    </p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>image</code>
</td>
<td><p><code><a href="https://schema.org/URL">URL</a></code> or <code><a href="https://schema.org/ImageObject">ImageObject</a></code></p>
<p>Image of the completed dish.</p>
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
<aside>Specifying the <code>image</code> property in <code>Recipe</code> markup
            has no impact on the image chosen for a <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result-image">text result image</a>.
            To optimize for a text result image, follow the <a href="https://developers.google.com/search/docs/appearance/google-images">image SEO best practices</a>.</aside>
</p></td>
</tr>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the dish.</p></td>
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
<td><code>aggregateRating</code></td>
<td><p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code></p>
<p>Annotation for the average review score assigned to the item. Follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet guidelines</a> and list of required and recommended <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregated-rating-type-definition"><code>AggregateRating</code> properties</a>.</p>
<p>If the <code>Recipe</code> structured data contains a single review, the reviewer's name must be a valid
              person or organization. For example, "50% off ingredients" is not a valid name for a
              reviewer.</p></td>
</tr>
<tr>
<td><code>author</code></td>
<td><p><code><a href="https://schema.org/Person">Person</a></code>
              or <code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The name of the person or organization that wrote the recipe. To help Google best
            understand authors across various features, consider following the
            <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p></td>
</tr>
<tr>
<td><code>cookTime</code></td>
<td><p><code><a href="https://schema.org/Duration">Duration</a></code></p>
<p>The time it takes to actually cook the dish in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>, if applicable.
            </p>
<p>Always use in combination with <code>prepTime</code>. </p></td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The date the recipe was published in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
            if applicable.</p></td>
</tr>
<tr>
<td><code>description</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A short summary describing the dish.</p></td>
</tr>
<tr>
<td>
<code>keywords</code>
</td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Other terms for your recipe such as the season ("summer"), the holiday ("Halloween"), or other descriptors ("quick", "easy", "authentic").</p>
<p><b>Additional guidelines</b></p>
<ul>
<li>Separate multiple entries in a keywords list with commas.</li>
<li>Don't use a tag that's actually a <code>recipeCategory</code>
            or <code>recipeCuisine</code>.
                <br/>
<p><b>Not recommended</b>:</p>
<devsite-code><pre>"keywords": "dessert, American"</pre></devsite-code>
<p><b>Recommended</b>:</p>
<devsite-code><pre>"keywords": "winter apple pie, nutmeg crust"</pre></devsite-code></li>
</ul>
</td>
</tr>
<tr>
<td><code>nutrition.calories</code></td>
<td><p><code><a href="https://schema.org/Energy">Energy</a></code></p>
<p>The number of calories in each serving produced with this
          recipe. If <code>nutrition.calories</code> is defined, <code>recipeYield</code> must be defined
          with the number of servings.</p></td>
</tr>
<tr>
<td><code>prepTime</code></td>
<td>
<p>
<code><a href="https://schema.org/Duration">Duration</a></code>
</p>
<p>
              The length of time it takes to prepare ingredients and workspace for the dish, in
              <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
              if applicable.
            </p>
<p>Always use in combination with <code>cookTime</code>.</p>
</td>
</tr>
<tr>
<td><code>recipeCategory</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The type of meal or course your recipe is about. For example: "dinner", "main course", or "dessert, snack".</p></td>
</tr>
<tr>
<td><code>recipeCuisine</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The region associated with your recipe. For example, "French", Mediterranean", or "American".</p></td>
</tr>
<tr>
<td><code>recipeIngredient</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code>
<p>An ingredient used in the recipe. </p>
<p>For example:</p>
<devsite-code><pre>"recipeIngredient": [
  "1 (15 ounce) package double crust ready-to-use pie crust",
  "6 cups thinly sliced, peeled apples (6 medium)",
  "3/4 cup sugar",
  "2 tablespoons all-purpose flour",
  "3/4 teaspoon ground cinnamon",
  "1/4 teaspoon salt",
  "1/8 teaspoon ground nutmeg",
  "1 tablespoon lemon juice"
]</pre></devsite-code>
<p><b>Additional guidelines</b>:</p>
<ul>
<li>Include only the ingredient text that is necessary for making the recipe. </li>
<li>Don't include unnecessary information, such as a definition of the ingredient. </li>
</ul>
</p></td>
</tr>
<tr>
<td><code>recipeInstructions</code>
</td>
<td><p><code><a href="https://schema.org/HowToStep">HowToStep</a></code>, <code><a href="https://schema.org/HowToSection">HowToSection</a></code>, or <code><a href="https://schema.org/Text">Text</a></code>
<p>The steps to make the dish.</p>
<p>There are several options for setting the value of <code>recipeInstructions</code>. We recommend using <code>HowToStep</code>. <code>HowToSection</code> can also be used to group HowToSteps when the recipe has sections.</p>
<ul>
<li><b><code>HowToStep</code></b>: Specify this recipe's steps with <code>HowToStep</code>.
            <devsite-code><pre>"recipeInstructions": [
  {
    "@type": "HowToStep",
    "name": "Preheat",
    "text": "Heat oven to 425°F.",
    "url": "https://example.com/recipe#step1",
    "image": "https://example.com/photos/recipe/step1.jpg"
  }, {
    "@type": "HowToStep",
    "name": "Prepare crust",
    "text": "Place 1 pie crust in ungreased 9-inch glass pie plate, pressing firmly against side and bottom.",
    "url": "https://example.com/recipe#step2",
    "image": "https://example.com/photos/recipe/step2.jpg"
  }, {
    "@type": "HowToStep",
    "name": "Make filling",
    "text": "In large bowl, gently mix filling ingredients; spoon into crust-lined pie plate.",
    "url": "https://example.com/recipe#step3",
    "image": "https://example.com/photos/recipe/step3.jpg"
  }, {
    "@type": "HowToStep",
    "name": "Cover",
    "text": "Top with second crust. Cut slits or shapes in several places in top crust.",
    "url": "https://example.com/recipe#step4",
    "image": "https://example.com/photos/recipe/step4.jpg"
  }, {
    "@type": "HowToStep",
    "name": "Bake",
    "text": "Bake 40 to 45 minutes. The pie is ready when the apples are tender and the crust is golden brown.",
    "url": "https://example.com/recipe#step5",
    "image": "https://example.com/photos/recipe/step5.jpg"
  }, {
    "@type": "HowToStep",
    "name": "Cool",
    "text": "Cool on cooling rack at least 2 hours before serving.",
    "url": "https://example.com/recipe#step6",
    "image": "https://example.com/photos/recipe/step6.jpg"
  }
]</pre></devsite-code>
</li>
<li><b><code>HowToSection</code> (only if a recipe has multiple sections)</b>:
                Use to group steps into multiple sections. See <code><a href="https://developers.google.com#how-to-section">HowToSection</a></code> for an example.
              </li>
<li><b>Single or repeated property of text</b>: A block of text that includes one or more steps. Google treats all steps as being in a single section. Repeated
                property values are concatenated into a single block of text. Google then attempts to
                automatically split the single block of text into individual steps. Google tries to
                find and remove any section names, step numbers, keywords, and anything else that
                can incorrectly appear in recipe step text. For best results, we recommend you
                unambiguously specify steps with <code><a href="https://developers.google.com#how-to-step">HowToStep</a></code>.
            <devsite-code><pre>"recipeInstructions": [
  "In large bowl, gently mix filling ingredients; spoon into crust-lined pie
plate. Top with second crust. Cut slits or shapes in several places in top
crust. Bake 40 to 45 minutes. The pie is ready when the or until apples are
tender and the crust is golden brown. Cool on cooling rack at least 2 hours
before serving."
]</pre></devsite-code>
</li>
</ul>
<p><b>Additional guidelines</b></p>
<ul>
<li>Don't include metadata that belongs elsewhere. In particular, use the <code>author</code>
                property to specify the author, <code>recipeCuisine</code> for cuisine,
                <code>recipeCategory</code> for category, and <code>keywords</code> for other keywords.</li>
<li>Include only text on how to make the dish and don't include other text such as
                "Directions", "Watch the video", "Step 1". Specify those phrases
                outside of structured data.
              <p><b>Not recommended</b>:</p>
<devsite-code><pre>"recipeInstructions": [{
  "@type": "HowToStep",
  <strong>"text": "Step 1. Heat oven to 425°F."</strong>
}]</pre></devsite-code>
<p><b>Recommended</b>:</p>
<devsite-code><pre>"recipeInstructions": [{
  "@type": "HowToStep",
  <strong>"text": "Heat oven to 425°F."</strong>
}]</pre></devsite-code>
</li>
</ul>
</p></td>
</tr>
<tr>
<td><code>recipeYield</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The quantity produced by the recipe, if applicable. Specify the number of servings
            produced from this recipe with just a number. If you wish to use a different unit (for
            example, number of items), you may include additional yields. This is required if you
            specify any nutritional information per serving (such as <code>nutrition.calories</code>).
            <p>Example</p>
<devsite-code><pre>"recipeYield": [
  "6",
  "24 cookies"
]</pre></devsite-code>
</p></td>
</tr>
<tr>
<td><code>totalTime</code></td>
<td><p><code><a href="https://schema.org/Duration">Duration</a></code></p>
<p>The total time it takes to prepare
            the cook the dish, in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>, if applicable.
          </p>
<p>Use <code>totalTime</code> or a combination of both <code>cookTime</code> and <code>prepTime</code>. </p> </td>
</tr>
<tr>
<td>
<code>video</code>
</td>
<td><code><a href="https://schema.org/VideoObject">VideoObject</a></code>
<p>
          A video depicting the steps to make the dish. Follow the list of required and recommended
            <a href="https://developers.google.com/search/docs/appearance/structured-data/video#video-object">Video properties</a>.
        </p>
</td></tr>
</tbody>
</table>
<h3 id="how-to-section"><code>HowToSection</code></h3>
<aside>Most recipes don't have sections. Start by splitting the recipe instructions
    into <code>HowToStep</code> properties, and only add <code>HowToSection</code> if you need to
    additionally specify sections of steps.</aside>
<p>Use <code>HowToSection</code> to group a sequence of steps (or sub-sections) that make up
      part of the instructions for a recipe. Specify <code>HowToSection</code> directly within the
      definition of <code>recipeInstructions</code> property, or as an <code>itemListElement</code> of another
      <code>HowToSection</code>.</p>
<p>The <code>HowToSection</code> type defines a section of a single recipe and
      contains one or multiple steps. Don't use <code>HowToSection</code> to define different recipes
      for the same dish; instead, use <code>HowToSection</code> as part of a single recipe. For listing
      multiple recipes for a dish, use multiple <code>Recipe</code> objects. For example, for
      multiple ways to make an apple pie, list them as multiple <code>Recipe</code> objects, not
      <code>HowToSection</code> objects.</p>
<p>The full definition of <code>HowToSection</code> is available at
  <a href="https://schema.org/HowToSection">schema.org/HowToSection</a>.
</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>itemListElement</code>
</td>
<td><code><a href="https://developers.google.com#how-to-step">HowToStep</a></code>
<p>A list of detailed steps for the section, and/or sub-sections. For example, a pizza recipe may have
        one section of steps for making the crust, one for preparing the
        toppings, and one for combining and baking.</p>
<p>Example:</p>
<devsite-code><pre>{
  "@type": "HowToSection",
  "name": "Assemble the pie",
  "itemListElement": [
    {
      "@type": "HowToStep",
      "text": "In large bowl, gently mix filling ingredients; spoon into crust-lined pie plate."
    }, {
      "@type": "HowToStep",
      "text": "Top with second crust. Cut slits or shapes in several places in top crust."
    }
  ]
}</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>name</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The name of the section.</p>
</td>
</tr>
</tbody>
</table>
<h3 id="how-to-step"><code>HowToStep</code></h3>
<p>Use <code>HowToStep</code> to group one or more sentences that explain how to
    do part of the recipe, if this makes sense for your content. Define the <code>text</code> property with the
    sentences or, alternately, define <code>itemListElement</code> with
    a <code>HowToDirection</code> or <code>HowToTip</code> for each sentence.</p>
<p>Mark up your recipe steps with the following properties of
    the <a href="https://schema.org/HowToStep">HowToStep</a> type. Specify
    a <code>HowToStep</code> directly within the definition of <code>recipeInstructions</code>
    property, or as an <code>itemListElement</code> of a <code>HowToSection</code>.

    <p>The full definition of <code>HowToStep</code> is available at
      <a href="https://schema.org/HowToStep">schema.org/HowToStep</a>.
    </p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>itemListElement</code>
</td>
<td><code><a href="https://schema.org/HowToDirection">HowToDirection</a></code> or <code><a href="https://schema.org/HowToTip">HowToTip</a></code>
<p>A list of detailed substeps, including directions or tips.</p>
<p>Optional if <code>text</code> is used.</p>
</td>
</tr>
<tr>
<td>
<code>text</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The full instruction text of this step.</p>
<p>Optional if <code>itemListElement</code> is used. Additional guidelines:</p>
<ul>
<li>Include only instructional text and don't include other text such as
            "Directions", "Watch the video", "Step 1". Specify those phrases outside of the marked
            up property.
            <br/>
<p><b>Not recommended</b>:</p>
<devsite-code><pre>{
  "@type": "HowToStep",
  <strong>"text": "Step 1. Heat oven to 425°F."</strong>
}</pre></devsite-code>
<p><b>Recommended</b>:</p>
<devsite-code><pre>{
  "@type": "HowToStep",
  <strong>"text": "Heat oven to 425°F."</strong>
}</pre></devsite-code>
</li>
</ul>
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
<code>image</code>
</td>
<td><code><a href="https://schema.org/ImageObject">ImageObject</a></code> or <code><a href="https://schema.org/URL">URL</a></code>
<p>
          An image for the step. Additional image guidelines:
        </p>
<ul>
<li>Image URLs must be <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">crawlable and indexable</a>.</li>
<li>Images must represent the marked up content.</li>
<li>Images must be in .jpg, .png, or. gif format.</li>
</ul>
</td>
</tr>
<tr>
<td>
<code>name</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>
          The word or short phrase summarizing the step (for example, "Arrange pie crust").
          Don't use non-descriptive text (for example, "Step 1: [text]") or other form of step number
          (for example, "1. [text]").
        </p>
</td>
</tr>
<tr>
<td>
<code>url</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>
          A <code>URL</code> that directly links to the step (if one is available). For example,
          an anchor link fragment.
        </p>
</td>
</tr>
<tr>
<td>
<code>video</code>
</td>
<td><code><a href="https://schema.org/VideoObject">VideoObject</a></code> or <code><a href="https://schema.org/Clip">Clip</a></code>
<p> A video for this step or a clip of the video. </p>
<p> For <code><a href="https://schema.org/VideoObject">VideoObject</a></code>, follow the list of required and recommended
          <a href="https://developers.google.com/search/docs/appearance/structured-data/video#type-definitions">Video</a>
          or <a href="https://developers.google.com/search/docs/appearance/structured-data/video#clip">Clip</a> properties.
        </p>
</td>
</tr>
</tbody>
</table>
<h3 id="supply-tool"><code>HowToDirection</code> and <code>HowToTip</code></h3>
<p>Use <code>HowToDirection</code> and <code>HowToTip</code> to describe directions or tips, if applicable.
  They have the same required and recommended properties.</p>
<p>The full definitions of <code>HowToDirection</code> and <code>HowToTip</code> are available at
  <a href="https://schema.org/HowToDirection">schema.org/HowToDirection</a> and
  <a href="https://schema.org/HowToTip">schema.org/HowToTip</a>.
</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>text</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The text of the direction or tip.</p>
</td>
</tr>
</tbody>
</table>
<h3 id="item-list"><code>ItemList</code></h3>
<p>In addition to <a href="https://developers.google.com#recipe-properties">Recipe properties</a>, add the following properties for
      host-specific lists. While <code>ItemList</code> isn't required,
      you must add the following properties if you want your recipe to be eligible for a
      host carousel. For more information about host carousel, see
      <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel">Carousel</a>.</p>
<p>The full definition of <code>ItemList</code> is
    available at <a href="https://schema.org/ItemList">schema.org/ItemList</a>.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>itemListElement</code>
</td>
<td><p><code><a href="https://schema.org/ListItem">ListItem</a></code></p>
<p>Annotation for a single item page.</p></td>
</tr>
<tr>
<td>
<code>ListItem.position</code>
</td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>Ordinal position of the item page in the list. For example:</p>
<devsite-code><pre>
"itemListElement": [
  {
    "@type": "ListItem",
    <strong>"position": 1,</strong>
  }, {
    "@type": "ListItem",
    <strong>"position": 2,</strong>
  }
]
</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>ListItem.url</code>
</td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The canonical URL of the item page. Every item must have a unique URL.</p></td>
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
</p></p></p>
