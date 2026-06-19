---
source: "https://developers.google.com/search/docs/appearance/structured-data/carousels-beta"
title: "Structured data carousels (beta)"
last_updated: "2026-01-21 UTC"
fetched_at: "2026-06-19"
---

# Structured data carousels (beta)

> Source: https://developers.google.com/search/docs/appearance/structured-data/carousels-beta
> Last updated: 2026-01-21 UTC
> Fetched: 2026-06-19

<p>
  Google uses <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a>
  to understand the content on the page and show that content in a richer appearance in search
  results, which is called a <i>rich result</i>. This guide focuses on a <a href="https://developers.google.com/search/blog/2024/02/search-experiences-in-eea">new carousel rich result that's in beta</a>,
  which is a list-like rich result that people can scroll horizontally to see more entities
  from a given site (also known as a host carousel). Each tile in the carousel may have information
  from your site about the price, rating, and images for entities on the page.
</p>

<p>
  To be eligible for this beta rich result, add <code>ItemList</code> structured data in combination
  with at least one one of the following supported structured data items:
</p>

<ul>
<li><a href="https://developers.google.com#localbusiness"><code>LocalBusiness</code></a>
    and its subtypes, for example:
    <ul>
<li><a href="https://schema.org/Restaurant"><code>Restaurant</code></a></li>
<li><a href="https://schema.org/Hotel"><code>Hotel</code></a></li>
<li><a href="https://schema.org/VacationRental"><code>VacationRental</code></a></li>
</ul>
</li>
<li><a href="https://developers.google.com#product"><code>Product</code></a></li>
<li><a href="https://developers.google.com#event"><code>Event</code></a></li>
</ul>

<p>
  Here's how carousels can look in Google Search when you add <code>ItemList</code> markup in
  combination with a supported content type:
</p>

<img alt="New carousel rich result" src="https://developers.google.com/static/search/blog/images/new-carousel-rich-result.png"/>

<h2 id="availability">Feature availability</h2>

<p>
  This feature is in beta and you may see changes in requirements or guidelines, as we develop this
  feature. This feature is also only available in <a href="https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary:European_Economic_Area_(EEA)#:~:text=See%20EEA%20disambiguation%20page%20for,and%20Norway%3B%20excluding%20Switzerland).">European Economic Area</a>
  (EEA) countries, Turkey, and South Africa, on both desktop and mobile devices. In EEA countries,
  this experience is available for queries related to hotels, vacation rentals, ground transportation,
  flights, local businesses, things to do (events, tours, and activities), and shopping. In Turkey,
  this experience is only available for queries related to hotels, vacation rentals, and local
  businesses. In South Africa, this experience is available for queries related to hotels, vacation
  rentals, things to do (events, tours, and activities), flights, shopping, food delivery, car hire,
  and bus booking.
</p>

<p>
  If your business is based in the EEA or Turkey, or serves users in the EEA or Turkey, fill out the
  applicable form:
</p>

<ul>
<li>
    For queries related to ground transportation, hotels, vacation rentals, local business, and
    things to do (for example, events, tours, and activities), use this
    <a href="https://support.google.com/websearch/contact/search_dma">Google Search aggregator features interest form</a>
</li>
<li>
    For flight features, use this
    <a href="https://support.google.com/travel/contact/flight_queries_interest">flight queries interest form</a>
</li>
<li>
    For shopping queries in <a href="https://support.google.com/css-center/answer/7524491#Supported_countries">CSS Program countries</a>,
    get started with the
    <a href="https://support.google.com/css-center/answer/7524491">Comparison Shopping Services (CSS) program</a>
</li>
</ul>

<p>
  If your business is based in South Africa, fill out the
  <a href="https://docs.google.com/forms/d/e/1FAIpQLSeio2rTpaGNFohJQNKRDLQENyfK5avJFGJSx1nguoRwqsocIQ/viewform">Google Search South African Badging and Refinement Chips Interest Form</a>.
</p>

<h2 id="add-structured-data">Add structured data</h2>

<p>
  Structured data is a standardized format for providing information about a page and classifying the page
  content. If you're new to structured data, you can learn more about
  <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
</p>

<p>
  Here's an overview of how to add structured data to your site.</p>

<ol>
<li>Pick a single summary page that contains some information about every entity in the list.
    For example, a category page that lists the "Top hotels in Paris", with links out to specific detail
    pages on your site for more information about each hotel. You can
    mix and match different types of entities (for example, hotels, restaurants), if needed for your
    scenario. For example, if you have a "Things to do in Switzerland" article that lists both local
    events and local businesses.
  </li>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required properties</a> to that summary
    page. You don't need to add markup to the detail pages in order to be eligible for this beta feature.
    Based on the format you're using, learn where to
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
    <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
      <br/>
<b>Using JavaScript?</b> Learn how to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.</aside>
</li>
<li>Add the required and recommended properties for the specific content type that the carousel
    is about:
    <ul>
<li><a href="https://developers.google.com#localbusiness"><code>LocalBusiness</code></a> and its subtypes, for example:
        <ul>
<li><a href="https://schema.org/Restaurant"><code>Restaurant</code></a></li>
<li><a href="https://schema.org/Hotel"><code>Hotel</code></a></li>
<li><a href="https://schema.org/VacationRental"><code>VacationRental</code></a></li>
</ul>
</li>
<li><a href="https://developers.google.com#product"><code>Product</code></a></li>
<li><a href="https://developers.google.com#event"><code>Event</code></a></li>
</ul>
<p>Depending on your scenario, you may choose the best type to use. For example, if you have
        a list of hotels and vacation rentals on your page,  use both <code>Hotel</code> and
        <code>VacationRental</code> types. While it's ideal to use the type that's closest to your
        scenario, you can choose to use a more generic type (for example, <code>LocalBusiness</code>).
      </p>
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
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You
    can automate this with the
    <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h2 id="guidelines">Guidelines</h2>

<p>
  For your page to be eligible for carousel rich results (beta), you must follow the <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>
  and <a href="https://developers.google.com/search/docs/guides/sd-policies">general structured data guidelines</a>. In addition,
  the following guidelines apply to carousel rich results (beta):
</p>

<ul>
<li>Use of generic types is allowed. However, to use recommended properties, you must use the
    respective types. For example, to use <code>amenityFeature</code>, use the <code>LodgingBusiness</code>
    type.</li>
<li>Use of additional or extra fields is allowed, but may not appear in the rich result.</li>
<li>Your site must have a summary page and multiple detail pages. Currently, this feature isn't
    designed to support other scenarios, such as an all-in-one page where the "details" are anchor
    points within the same page.</li>
<li>The markup must be on a summary or category page, which is a list-like page that contains information
    about at least three entities and then links out to other pages on your site for more information
    on those entities. While you don't need to add markup to the detail pages, you must include the
    detail page URLs in your summary page's markup.
  </li>
<li>Mark up all items that are on the summary or category page. For paginated categories, add an
    <code>ItemList</code> to each subsequent page and include the entities that are listed on that
    page. For infinite scroll, focus on marking up the entities that are initially loaded in the
    viewport.
  </li>
</ul>

<h2 id="examples">Examples</h2>

<p>The following is a high level structure of the carousel. The order specified in the markup is the
  order that will be used to order the tiles in the carousel rich result.</p>

<form><input/><textarea>
  &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Restaurants in Italy&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
        "@context": "https://schema.org",
        "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
                "position": 1,
                "item": {
                  "@type": "Restaurant",
                  "name": "Trattoria Luigi",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$",
                  "servesCuisine": "Italian",
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.5,
                    "reviewCount": 250
                  },
                "url": "https://www.example.com/trattoria-luigi"
              }
            },
            {
              "@type": "ListItem",
                "position": 2,
                "item": {
                  "@type": "Restaurant",
                  "name": "La Pergola",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$",
                  "servesCuisine": "Italian",
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.9,
                    "reviewCount": 1150
                  },
                "url": "https://www.example.com/la-pergola"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Restaurant",
                "name": "Pasta e Basta",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
              "url": "https://www.example.com/pasta-e-basta"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </textarea></form>

<br/>

<devsite-code><pre>
  &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Restaurants in Italy&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
        "@context": "https://schema.org",
        "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
                "position": 1,
                "item": {
                  "@type": "Restaurant",
                  "name": "Trattoria Luigi",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$",
                  "servesCuisine": "Italian",
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.5,
                    "reviewCount": 250
                  },
                "url": "https://www.example.com/trattoria-luigi"
              }
            },
            {
              "@type": "ListItem",
                "position": 2,
                "item": {
                  "@type": "Restaurant",
                  "name": "La Pergola",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$",
                  "servesCuisine": "Italian",
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.9,
                    "reviewCount": 1150
                  },
                "url": "https://www.example.com/la-pergola"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Restaurant",
                "name": "Pasta e Basta",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
              "url": "https://www.example.com/pasta-e-basta"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </pre></devsite-code>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a rich
  result. You can also include the recommended properties to add more information about your content,
  which could provide a better user experience.</p>

<h3 id="itemlist"><code>ItemList</code></h3>

<p>
<code>ItemList</code> is the container item that holds all elements in the list. All URLs of the
   elements in the list must point to different pages on the same domain.
</p>

<p>
  The full definition of <code>ItemList</code> is available at
  <a href="https://schema.org/ItemList">schema.org/ItemList</a>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>itemListElement</code></td>
<td>
<p><a href="https://schema.org/ListItem"><code>ListItem</code></a>
</p>
<p>
          List of items. To specify a list, define an <code>ItemList</code> that contains at least
          three <code>itemListElement.item</code> elements.
        </p>
</td>
</tr>
<tr>
<td><code>itemListElement.item</code>
</td>
<td>
<p>Subtype of <code>LocalBusiness</code>, <code>Product</code>, or <code>Event</code>
</p>
<p>
          An individual item in a list. Populate this object with:
        </p>
<ul>
<li>The <a href="https://developers.google.com#common">general properties</a> that all carousels must have (<code>image</code>,
            <code>url</code>, <code>name</code>)</li>
<li>Any other properties required for this data type, as described for your content type:
            <ul>
<li><a href="https://developers.google.com#localbusiness"><code>LocalBusiness</code> and its subtypes</a></li>
<li><a href="https://developers.google.com#product"><code>Product</code></a></li>
<li><a href="https://developers.google.com#event"><code>Event</code></a></li>
</ul>
</li>
</ul>
<p>
<b>Example</b>: For a hotel, provide <code>priceRange</code> and <code>amenityFeature</code> properties.
        </p>
</td>
</tr>
<tr>
<td><code>itemListElement.position</code>
</td>
<td>
<p>
<a href="https://schema.org/Integer"><code>Integer</code></a>
</p>
<p>
          The item's position in the carousel. This is a 1-based number.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="common">Common list item properties (<code>LocalBusiness</code>, <code>Product,</code> or <code>Event</code>)</h3>

<p>
  All of the carousel item types have the following properties in common.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>image</code></td>
<td>
<p>Repeated <code><a href="https://schema.org/URL">URL</a></code> or
          <code><a href="https://schema.org/ImageObject">ImageObject</a></code>
</p>
<p>
          One or more images of the entity or item (for example, an image of the hotel). Don't include
          logos in this image property.
        </p>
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
<tr>
<td><code>name</code></td>
<td>
<p>
<a href="https://schema.org/Text"><code>Text</code></a>
</p>
<p>
          The string name of the entity or item. For example, the name of a hotel or a vacation
          listing. The <code>item.name</code> is displayed as the title of an individual item in
          the carousel. HTML formatting is ignored.
        </p>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td>
<p>
<a href="https://schema.org/URL"><code>URL</code></a>
</p>
<p>
          The canonical URL of the item detail page (for example, the standalone page for a single
          hotel or vacation listing that was referenced in the summary page). All URLs in the
          list must be unique, but live on the same domain (the same domain, or sub or super domain
          as the summary page).
        </p>
<aside>Anchor links within a summary or category page aren't supported; your
          site must have standalone detail pages for each item in the list.</aside>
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
<code>aggregateRating.bestRating</code>
</td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The highest value allowed in this rating system (for example, <code>5 / 10</code>). If
          <code>bestRating</code> is omitted, <code>5</code> is assumed.
        </p>
</td>
</tr>
<tr>
<td>
<code>aggregateRating.ratingCount</code>
</td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The total number of ratings for the item on your site.
        </p>
</td>
</tr>
<tr>
<td>
<code>aggregateRating.ratingValue</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code> or
          <code><a href="https://schema.org/Text">Text</a></code></p>
<p>A numerical quality rating for the item, either a number, fraction, or percentage (for
          example, <code>4</code>, <code>60%</code>, or <code>6 / 10</code>).
          Google understands the scale for fractions and percentages, since the scale is
          implied in the fraction itself or the percentage. The default scale for numbers is a
          5-point scale, where 1 is the lowest value and 5 is the highest value.  If another scale is
          intended, use <code>bestRating</code> and <code>worstRating</code>.</p>
<p>For decimal numbers, use a dot instead of a comma to specify the value (for example
          <code>4.4</code> instead of <code>4,4</code>). In Microdata and RDFa, you can use
          <code>content</code> attributes to override the visible content. That way, you can show
          the user whatever style convention you want, while also satisfying the dot requirement
          for structured data. For example:</p>
<devsite-code><pre>&lt;span itemprop="ratingValue" content="4.4"&gt;4,4&lt;/span&gt; stars</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<h3 id="additional-type-specific-properties-definitions">Additional type-specific properties definitions</h3>

<h4 id="localbusiness"><code>LocalBusiness</code> (and subtypes)</h4>

<p>
  In addition to the <a href="https://developers.google.com#listitem"><code>ListItem</code> properties</a>, Google supports the
  following <code>LocalBusiness</code> properties (including its subtypes) for carousel rich results
  Nest these properties under <code>itemListElement.item</code>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>amenityFeature</code></td>
<td>
<p>
<a href="https://schema.org/LocationFeatureSpecification"><code>LocationFeatureSpecification</code></a>
</p>
<p><b>For <code>LodgingBusiness</code> only</b>: An amenity feature (for example, a
          characteristic or service) of the accommodation.</p>
<devsite-code><pre>"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "beachAccess",
  "value": true
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>priceRange</code></td>
<td>
<p>
<a href="https://schema.org/Text"><code>Text</code></a>
</p>
<p>
          The relative price range of a business, commonly specified by a normalized number of
          currency signs. Provide the price range in either of the following formats:
        </p>
<ul>
<li><b>Price level:</b> for example, "$", "$$", "$$$"</li>
<li><b>Range:</b> for example, "$-$$"</li>
</ul>
<p>
            This field must be shorter than 12 characters. If it's longer than 12 characters, Google
            won't show a price range for the business.
          </p>
</td>
</tr>
<tr>
<td><code>servesCuisine</code></td>
<td>
<p>
<a href="https://schema.org/Text"><code>Text</code></a>
</p>
<p><b>For restaurants only</b>: The type of cuisine the restaurant serves.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="product"><code>Product</code>
</h4>

<p>
  In addition to the <a href="https://developers.google.com#listitem"><code>ListItem</code> properties</a>, Google supports the
  following <code>Product</code> properties for carousel rich results. Nest these properties under
   <code>itemListElement.item</code>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>offers</code></td>
<td>
<p><a href="https://schema.org/Offer"><code>Offer</code></a> or
          <a href="https://schema.org/AggregateOffer"><code>AggregateOffer</code></a></p>
<p>A nested <code>Offer</code> or <code>AggregateOffer</code> to sell the product. Include
           the recommended properties for either <code>Offer</code> or <code>AggregateOffer</code>
          (whichever is applicable to your content).</p>
<p>If you're using <code>Offer</code>, including the following properties:</p>
<ul>
<li><code>offers.price</code></li>
<li><code>offers.priceCurrency</code></li>
</ul>
<p>If you're using <code>AggregateOffer</code>, including the following properties:</p>
<ul>
<li><code>offers.highPrice</code></li>
<li><code>offers.lowPrice</code></li>
<li><code>offers.priceCurrency</code></li>
</ul>
</td>
</tr>
<tr>
<td><code>offers.highPrice</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The highest price of all offers available. If you're specifying a single price with
          <code>price</code>, don't need to include the <code>highPrice</code> and <code>lowPrice</code>
          properties.
          </p>
</td>
</tr>
<tr>
<td><code>offers.lowPrice</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The lowest price of all offers available. If you're specifying a single price with
          <code>price</code>, don't need to include the <code>highPrice</code> and <code>lowPrice</code>
          properties.
        </p>
</td>
</tr>
<tr>
<td><code>offers.price</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The offer price of a product, or of a price component when attached to <code>PriceSpecification</code>
          and its subtypes. If you're specifying a price range with <code>lowPrice</code> and <code>highPrice</code>,
          don't include the <code>price</code> property.
          </p>
</td>
</tr>
<tr>
<td><code>offers.priceCurrency</code></td>
<td>
<p>
<a href="https://schema.org/Text"><code>Text</code></a>
</p>
<p>
          The currency used to describe the product price, in three-letter
          <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format. If a currency is
          not provided, Google defaults to <code>USD</code>.
        </p>
</td>
</tr>
</tbody>
</table>

<h4 id="event"><code>Event</code>
</h4>

<p>
  In addition to the <a href="https://developers.google.com#listitem"><code>ListItem</code> properties</a>, Google supports the
  following <code>Event</code> properties for carousel rich results. Nest these properties under
  <code>itemListElement.item</code>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>offers</code></td>
<td>
<p><code>Offer</code> or <code>AggregateOffer</code></p>
<p>A nested <code>Offer</code> or <code>AggregateOffer</code> to sell the event. Include
           the recommended propeties for either <code>Offer</code> or <code>AggregateOffer</code>
          (whichever is applicable to your content).</p>
<p>If you're using <code>Offer</code>, including the following properties:</p>
<ul>
<li><code>offers.price</code></li>
<li><code>offers.priceCurrency</code></li>
</ul>
<p>If you're using <code>AggregateOffer</code>, including the following properties:</p>
<ul>
<li><code>offers.highPrice</code></li>
<li><code>offers.lowPrice</code></li>
<li><code>offers.priceCurrency</code></li>
</ul>
</td>
</tr>
<tr>
<td><code>offers.highPrice</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The highest price of all offers available. If you're specifying a single price with
          <code>price</code>, don't need to include the <code>highPrice</code> and <code>lowPrice</code>
          properties.
          </p>
</td>
</tr>
<tr>
<td><code>offers.lowPrice</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The lowest price of all offers available. If you're specifying a single price with
          <code>price</code>, don't need to include the <code>highPrice</code> and <code>lowPrice</code>
          properties.
        </p>
</td>
</tr>
<tr>
<td><code>offers.price</code></td>
<td>
<p>
<a href="https://schema.org/Number"><code>Number</code></a>
</p>
<p>
          The price for your tickets, including service charges and fees. Don't forget to update it
          as prices change or tickets sell out. If you're specifying a price range with
          <code>lowPrice</code> and <code>highPrice</code>, don't include the <code>price</code> property.
        </p>
<p>
          If the event is available without payment, fees, or service charges, set the
          <code>price</code> to <code>0</code>.
        </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  "price": 0
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>offers.priceCurrency</code></td>
<td>
<p>
<a href="https://schema.org/Text"><code>Text</code></a>
</p>
<p>
          The currency used to describe the event price, in three-letter
          <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format. If a currency is
          not provided, Google defaults to <code>USD</code>.
        </p>
</td>
</tr>
</tbody>
</table>

<h2 id="examples-for-common-scenarios">Examples for common scenarios</h2>

<h3 id="restaurant-example"><code>Restaurant</code> example</h3>

<p>Here is an example of a restaurant carousel in JSON-LD.</p>

<form><input/><textarea>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Restaurants in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Restaurant",
                "name": "Trattoria Luigi",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.5,
                  "reviewCount": 250
                },
                "url": "https://www.example.com/restaurant-location-1"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "Restaurant",
                "name": "La Pergola",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1150
                },
                "url": "https://www.example.com/restaurant-location-2"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Restaurant",
                "name": "Pasta e Basta",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
                "url": "https://www.example.com/restaurant-location-3"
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
      &lt;title&gt;Top 5 Restaurants in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Restaurant",
                "name": "Trattoria Luigi",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.5,
                  "reviewCount": 250
                },
                "url": "https://www.example.com/restaurant-location-1"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "Restaurant",
                "name": "La Pergola",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1150
                },
                "url": "https://www.example.com/restaurant-location-2"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Restaurant",
                "name": "Pasta e Basta",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$$$",
                "servesCuisine": "Italian",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
                "url": "https://www.example.com/restaurant-location-3"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;</pre></devsite-code>

<h3 id="lodging-hotels-and-vacationrental-example">Lodging (<code>Hotels</code> and <code>VacationRental</code>) example</h3>

<p>Here is an example of a lodging carousel in JSON-LD.</p>

<form><input/><textarea>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Hotels in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
        "@context": "https://schema.org",
        "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "item": {
                  "@type": "Hotel",
                  "name": "Four Seasons Hotel George V, Paris",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$$",
                  "amenityFeature": {
                      "@type": "LocationFeatureSpecification",
                      "name" : "internetType",
                      "value": "Free"
                  },
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.9,
                    "reviewCount": 50
                  },
                  "url": "https://www.example.com/four-seasons"
                }
              },
              {
                "@type": "ListItem",
                "position": 2,
                "item": {
                  "@type": "VacationRental",
                  "name": "Downtown Condo",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$",
                  "amenityFeature": {
                    "@type": "LocationFeatureSpecification",
                    "name" : "instantBookable",
                    "value": true
                  },
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.7,
                    "reviewCount": 827
                  },
                  "url": "https://www.example.com/downtown-condo"
                }
              },
              {
                "@type": "ListItem",
                "position": 3,
                "item": {
                  "@type": "Hotel",
                  "name": "Ritz Paris",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$$",
                  "amenityFeature": {
                    "@type": "LocationFeatureSpecification",
                    "name" : "freeBreakfast",
                    "value": true
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1290
                },
                "url": "https://www.example.com/ritz-paris"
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
      &lt;title&gt;Top 5 Hotels in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
        "@context": "https://schema.org",
        "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "item": {
                  "@type": "Hotel",
                  "name": "Four Seasons Hotel George V, Paris",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$$",
                  "amenityFeature": {
                      "@type": "LocationFeatureSpecification",
                      "name" : "internetType",
                      "value": "Free"
                  },
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.9,
                    "reviewCount": 50
                  },
                  "url": "https://www.example.com/four-seasons"
                }
              },
              {
                "@type": "ListItem",
                "position": 2,
                "item": {
                  "@type": "VacationRental",
                  "name": "Downtown Condo",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$",
                  "amenityFeature": {
                    "@type": "LocationFeatureSpecification",
                    "name" : "instantBookable",
                    "value": true
                  },
                  "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": 4.7,
                    "reviewCount": 827
                  },
                  "url": "https://www.example.com/downtown-condo"
                }
              },
              {
                "@type": "ListItem",
                "position": 3,
                "item": {
                  "@type": "Hotel",
                  "name": "Ritz Paris",
                  "image": [
                    "https://example.com/photos/1x1/photo.jpg",
                    "https://example.com/photos/4x3/photo.jpg",
                    "https://example.com/photos/16x9/photo.jpg"
                  ],
                  "priceRange": "$$$$",
                  "amenityFeature": {
                    "@type": "LocationFeatureSpecification",
                    "name" : "freeBreakfast",
                    "value": true
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1290
                },
                "url": "https://www.example.com/ritz-paris"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;</pre></devsite-code>

<h3 id="things-to-do-example-example">Things to do example example</h3>

<p>Here is an example of a things to do carousel in JSON-LD.</p>

<form><input/><textarea>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Things To Do in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Event",
                "name": "Paris Seine River Dinner Cruise",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 45.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
                "url": "https://www.example.com/event-location1"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "LocalBusiness",
                "name": "Notre-Dame Cathedral",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.8,
                  "reviewCount": 4220
                },
                "url": "https://www.example.com/localbusiness-location"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Event",
                "name": "Eiffel Tower With Host Summit Tour",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 59.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 652
                },
                "url": "https://www.example.com/event-location2"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top 5 Things To Do in Paris&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Event",
                "name": "Paris Seine River Dinner Cruise",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 45.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.2,
                  "reviewCount": 690
                },
                "url": "https://www.example.com/event-location1"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "LocalBusiness",
                "name": "Notre-Dame Cathedral",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "priceRange": "$",
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.8,
                  "reviewCount": 4220
                },
                "url": "https://www.example.com/localbusiness-location"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Event",
                "name": "Eiffel Tower With Host Summit Tour",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 59.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 652
                },
                "url": "https://www.example.com/event-location2"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </pre></devsite-code>

<h3 id="product-example"><code>Product</code> example</h3>

<p>Here is an example of a product carousel in JSON-LD.</p>

<form><input/><textarea>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top coats of the season&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Product",
                "name": "Puffy Coat Series by Goat Coat",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "AggregateOffer",
                  "lowPrice": 45.00,
                  "highPrice": 60.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 50
                },
                "url": "https://www.example.com/puffy-coats"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "Product",
                "name": "Wool Coat Series by Best Coats Around",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "AggregateOffer",
                  "lowPrice": 189.00,
                  "highPrice": 200.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.7,
                  "reviewCount": 827
                },
                "url": "https://www.example.com/wool-coats"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Product",
                "name": "Antarctic Coat by Cold Coats",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 45.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1290
                },
                "url": "https://www.example.com/antarctic-coat"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Top coats of the season&lt;/title&gt;
      &lt;script type="application/ld+json"&gt;
        {
          "@context": "https://schema.org",
          "@type": "ItemList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "item": {
                "@type": "Product",
                "name": "Puffy Coat Series by Goat Coat",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "AggregateOffer",
                  "lowPrice": 45.00,
                  "highPrice": 60.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 50
                },
                "url": "https://www.example.com/puffy-coats"
              }
            },
            {
              "@type": "ListItem",
              "position": 2,
              "item": {
                "@type": "Product",
                "name": "Wool Coat Series by Best Coats Around",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "AggregateOffer",
                  "lowPrice": 189.00,
                  "highPrice": 200.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.7,
                  "reviewCount": 827
                },
                "url": "https://www.example.com/wool-coats"
              }
            },
            {
              "@type": "ListItem",
              "position": 3,
              "item": {
                "@type": "Product",
                "name": "Antarctic Coat by Cold Coats",
                "image": [
                  "https://example.com/photos/1x1/photo.jpg",
                  "https://example.com/photos/4x3/photo.jpg",
                  "https://example.com/photos/16x9/photo.jpg"
                ],
                "offers": {
                  "@type": "Offer",
                  "price": 45.00,
                  "priceCurrency": "EUR"
                },
                "aggregateRating": {
                  "@type": "AggregateRating",
                  "ratingValue": 4.9,
                  "reviewCount": 1290
                },
                "url": "https://www.example.com/antarctic-coat"
              }
            }
          ]
        }
      &lt;/script&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;/body&gt;
  &lt;/html&gt;
  </pre></devsite-code>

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
