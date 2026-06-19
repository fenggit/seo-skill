---
source: "https://developers.google.com/search/docs/appearance/structured-data/local-business"
title: "Local business ( LocalBusiness ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Local business ( LocalBusiness ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/local-business
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>When users search for businesses on Google Search or Maps, Search results may
  display a prominent Google knowledge panel with details about a business that matched
  the query. When users search for a type of business (for example, "best NYC restaurants"), they
  may see a carousel of businesses related to the query. With Local Business structured data, you
  can tell Google about business hours, different departments within a business, reviews (if your site captures reviews about other businesses), and more. If you want to help users to make a reservation or place an order
  directly in Search results, you can use the <a href="https://developers.google.com/maps-booking/guides/starter-integration/overview">Maps Booking API</a> to enable bookings, payments, and other actions.</p>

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

<h3 id="simple-business-listing">
      Simple local business listing
    </h3>

<p>Here's an example of a local business listing using JSON-LD.</p>

<p><img alt="Local business listing on Google Search" src="https://developers.google.com/static/search/docs/images/local-business01.png"/></p>

<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Dave's Steak House&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Restaurant",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "name": "Dave's Steak House",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "148 W 51st St",
        "addressLocality": "New York",
        "addressRegion": "NY",
        "postalCode": "10019",
        "addressCountry": "US"
      },
      "review": {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 4,
          "bestRating": 5
        },
        "author": {
          "@type": "Person",
          "name": "Lillian Ruiz"
        }
      },
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.761293,
        "longitude": -73.982294
      },
      "url": "https://www.example.com/restaurant-locations/manhattan",
      "telephone": "+12122459600",
      "servesCuisine": "American",
      "priceRange": "$$$",
      "openingHoursSpecification": [
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Monday",
            "Tuesday"
          ],
          "opens": "11:30",
          "closes": "22:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Wednesday",
            "Thursday",
            "Friday"
          ],
          "opens": "11:30",
          "closes": "23:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Saturday",
          "opens": "16:00",
          "closes": "23:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Sunday",
          "opens": "16:00",
          "closes": "22:00"
        }
      ],
      "menu": "https://www.example.com/menu"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Dave's Steak House&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Restaurant",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "name": "Dave's Steak House",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "148 W 51st St",
        "addressLocality": "New York",
        "addressRegion": "NY",
        "postalCode": "10019",
        "addressCountry": "US"
      },
      "review": {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 4,
          "bestRating": 5
        },
        "author": {
          "@type": "Person",
          "name": "Lillian Ruiz"
        }
      },
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.761293,
        "longitude": -73.982294
      },
      "url": "https://www.example.com/restaurant-locations/manhattan",
      "telephone": "+12122459600",
      "servesCuisine": "American",
      "priceRange": "$$$",
      "openingHoursSpecification": [
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Monday",
            "Tuesday"
          ],
          "opens": "11:30",
          "closes": "22:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Wednesday",
            "Thursday",
            "Friday"
          ],
          "opens": "11:30",
          "closes": "23:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Saturday",
          "opens": "16:00",
          "closes": "23:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Sunday",
          "opens": "16:00",
          "closes": "22:00"
        }
      ],
      "menu": "https://www.example.com/menu"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="carousel-example">
      Restaurant carousel (limited access)
    </h3>

<p>
      Here's an example of a restaurant that meets the requirements of a <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#details-page">details page</a> (assuming there is also a <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#summary-page">summary page</a> with Carousel markup). The Restaurant carousel is limited to a
      small set of restaurant providers. If you would like to participate, <a href="https://docs.google.com/a/google.com/forms/d/e/1FAIpQLSdZCJXAe2TtpiBe8Lx2dWR6LatLcCbFq7SZsyWqH6xJ7ulbaQ/viewform">register your interest</a> in our form.
    </p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Trattoria Luigi&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Restaurant",
      "name": "Trattoria Luigi",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
       "priceRange": "$$$",
       "servesCuisine": "Italian",
       "telephone": "+12125557234",
       "address": {
         "@type": "PostalAddress",
         "streetAddress": "148 W 51st St",
         "addressLocality": "New York",
         "addressRegion": "NY",
         "postalCode": "10019",
         "addressCountry": "US"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Trattoria Luigi&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Restaurant",
      "name": "Trattoria Luigi",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
       "priceRange": "$$$",
       "servesCuisine": "Italian",
       "telephone": "+12125557234",
       "address": {
         "@type": "PostalAddress",
         "streetAddress": "148 W 51st St",
         "addressLocality": "New York",
         "addressRegion": "NY",
         "postalCode": "10019",
         "addressCountry": "US"
       }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="business-hours">Business hours</h3>

<p>The following examples demonstrate how to mark up different types of business
  hours.</p>

<aside>
  We accept both the official schema.org notation for indicating
  <a href="https://schema.org/OpeningHoursSpecification">dayOfWeek</a>
  (canonical URLs for Monday, Tuesday), as well as a
  shorter form being discussed in the schema.org community. We expect
  to update this documentation to track the
  eventual outcome of those discussions, and to continue to accept both
  variations for backwards compatibility.</aside>

<section>
<article>
<header>Standard hours</header>
<p>Excluding the <code>validFrom</code> and <code>validThrough</code> properties signify that the hours are valid year-round.This example defines a business that is open weekdays from 9am to 9pm, with
      weekend hours from 10am until 11pm.</p>
<devsite-code><pre>"openingHoursSpecification": [
  {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": [
      "Monday",
      "Tuesday",
      "Wednesday",
      "Thursday",
      "Friday"
    ],
    "opens": "09:00",
    "closes": "21:00"
  },
  {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": [
      "Saturday",
      "Sunday"
    ],
    "opens": "10:00",
    "closes": "23:00"
  }
]</pre></devsite-code>
</article>
<article>
<header>Late night hours</header>
<p>For hours past midnight, define opening and closing hours using
        a single <code>OpeningHoursSpecification</code> property. This example defines hours from Saturday
          at 6pm until Sunday at 3am.</p>
<devsite-code><pre>"openingHoursSpecification": {
  "@type": "OpeningHoursSpecification",
  "dayOfWeek": "Saturday",
  "opens": "18:00",
  "closes": "03:00"
}</pre></devsite-code>
</article>
<article>
<header>All-day hours</header>
<p>To show a business as open 24 hours a day, set the <code>open</code>
        property to "00:00" and the <code>closes</code> property to "23:59".To show a business is closed
        all day, set both <code>opens</code> and <code>closes</code> properties to "00:00". This example
          shows a business open all day Saturday and closed all day Sunday.</p>
<devsite-code><pre>"openingHoursSpecification": [
  {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": "Saturday",
    "opens": "00:00",
    "closes": "23:59"
  },
  {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": "Sunday",
    "opens": "00:00",
    "closes": "00:00"
  }
]</pre></devsite-code>
</article>
<article>
<header>Seasonal hours</header>
<p>Use both the <code>validFrom</code> and <code>validThrough</code> properties to define seasonal
          hours. This example shows a business closed for winter holidays.</p>
<devsite-code><pre>"openingHoursSpecification": {
  "@type": "OpeningHoursSpecification",
  "opens": "00:00",
  "closes": "00:00",
  "validFrom": "2015-12-23",
  "validThrough": "2016-01-05"
}</pre></devsite-code>
</article>
</section>

<h3 id="multiple-departments">Multiple departments</h3>

<p>For a business with departments, each with its own distinct properties such
  as opening hours or telephone numbers, you can mark up the <code>department</code> property
  with an element for each department. Define properties that differ
  from the main store individually in each respective department element.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Dave's Department Store&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Store",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "name": "Dave's Department Store",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Saratoga Ave",
        "addressLocality": "San Jose",
        "addressRegion": "CA",
        "postalCode": "95129",
        "addressCountry": "US"
      },
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 37.293058,
        "longitude": -121.988331
      },
      "url": "https://www.example.com/store-locator/sl/San-Jose-Westgate-Store/1427",
      "priceRange": "$$$",
      "telephone": "+14088717984",
      "openingHoursSpecification": [
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday"
          ],
          "opens": "08:00",
          "closes": "23:59"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Sunday",
          "opens": "08:00",
          "closes": "23:00"
        }
      ],
      "department": [
        {
          "@type": "Pharmacy",
          "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
          "name": "Dave's Pharmacy",
          "address": {
            "@type": "PostalAddress",
            "streetAddress": "1600 Saratoga Ave",
            "addressLocality": "San Jose",
            "addressRegion": "CA",
            "postalCode": "95129",
            "addressCountry": "US"
          },
          "priceRange": "$",
          "telephone": "+14088719385",
          "openingHoursSpecification": [
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
              ],
              "opens": "09:00",
              "closes": "19:00"
            },
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": "Saturday",
              "opens": "09:00",
              "closes": "17:00"
            },
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": "Sunday",
              "opens": "11:00",
              "closes": "17:00"
            }
          ]
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Dave's Department Store&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Store",
      "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "name": "Dave's Department Store",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Saratoga Ave",
        "addressLocality": "San Jose",
        "addressRegion": "CA",
        "postalCode": "95129",
        "addressCountry": "US"
      },
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 37.293058,
        "longitude": -121.988331
      },
      "url": "https://www.example.com/store-locator/sl/San-Jose-Westgate-Store/1427",
      "priceRange": "$$$",
      "telephone": "+14088717984",
      "openingHoursSpecification": [
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday"
          ],
          "opens": "08:00",
          "closes": "23:59"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Sunday",
          "opens": "08:00",
          "closes": "23:00"
        }
      ],
      "department": [
        {
          "@type": "Pharmacy",
          "image": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
          "name": "Dave's Pharmacy",
          "address": {
            "@type": "PostalAddress",
            "streetAddress": "1600 Saratoga Ave",
            "addressLocality": "San Jose",
            "addressRegion": "CA",
            "postalCode": "95129",
            "addressCountry": "US"
          },
          "priceRange": "$",
          "telephone": "+14088719385",
          "openingHoursSpecification": [
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
              ],
              "opens": "09:00",
              "closes": "19:00"
            },
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": "Saturday",
              "opens": "09:00",
              "closes": "17:00"
            },
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": "Sunday",
              "opens": "11:00",
              "closes": "17:00"
            }
          ]
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines to be eligible to appear in Local Business rich results.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines,
      then Google may issue a <a href="https://support.google.com/webmasters/answer/2604824">manual
      action</a> against it. Once you have remedied the problem, you can submit your site for <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/guides/mark-up-listings">Carousel guidelines</a> (if applicable). The
    Restaurant carousel is currently limited to a small set of restaurant providers. If you would
    like to participate, <a href="https://docs.google.com/a/google.com/forms/d/e/1FAIpQLSdZCJXAe2TtpiBe8Lx2dWR6LatLcCbFq7SZsyWqH6xJ7ulbaQ/viewform">register your interest</a> in our form.
  </li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>The following tables list properties and usage for local business and business
  action types, based on the full definitions at
    <a href="https://schema.org/LocalBusiness">schema.org/LocalBusiness</a>.</p>

<p>You must include the required properties for your content to be eligible for display as a rich result.
    You can also include the recommended properties to add more information about your content,
    which could provide a better user experience.</p>

<p>You can add <code>LocalBusiness</code> structured data to any page on your
      site, though it may make more sense to put it on a page that contains information about your
      business.</p>

<h3 id="local-business-properties"><code>LocalBusiness</code></h3>

<p>The full definition of <code>LocalBusiness</code> is available at
      <a href="https://schema.org/LocalBusiness">schema.org/LocalBusiness</a>. Define each local
      business location as a <code><a href="https://schema.org/LocalBusiness">LocalBusiness</a></code> type. Use
      the <a href="https://schema.org/LocalBusiness#subtypes">most specific <code>LocalBusiness</code> sub-type possible</a>; for example,
      <code><a href="https://schema.org/Restaurant">Restaurant</a></code>,
      <code><a href="https://schema.org/DaySpa">DaySpa</a></code>,
      <code><a href="https://schema.org/HealthClub">HealthClub</a></code>, and
      so on.
    </p>

<aside>
      Since <a href="https://schema.org/LocalBusiness"><code>LocalBusiness</code></a> is
      a subtype of <a href="https://schema.org/Organization"><code>Organization</code></a>, we
      recommend following the fields for <a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization</a>
      in addition to the fields required and recommended below.
    </aside>

<p>
    If you have multiple types, specify them as an array (<code>additionalType</code> isn't
    supported). For example, if your business offers multiple services:</p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": ["Electrician", "Plumber", "Locksmith"],
  ....
}</pre></devsite-code>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>address</code></td>
<td><p><code><a href="https://schema.org/PostalAddress">PostalAddress</a></code></p>
<p>The physical location of the business. Include as many properties as possible. The more
        properties you provide, the higher quality the result is to users. For example:</p>
<devsite-code><pre>"address": {
  "@type": "PostalAddress",
  "streetAddress": "148 W 51st St Suit 42 Unit 7",
  "addressLocality": "New York",
  "addressRegion": "NY",
  "postalCode": "10019",
  "addressCountry": "US"
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the business.</p></td>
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
<p><b>This property is only recommended for sites that capture reviews about other local businesses</b>: The average rating of
          the local business based on multiple ratings or reviews. Follow the
            <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
              guidelines</a> and the list of required and recommended
            <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregated-rating-type-definition">aggregate
              rating properties</a>.</p></td>
</tr>
<tr>
<td><code>department</code></td>
<td><p><code><a href="https://schema.org/LocalBusiness">LocalBusiness</a></code></p>
<p>A nested item for a single department. You can define any of the
          properties in this table for a department. </p>
<p>
            Additional guidelines:
        </p>
<ul>
<li>Include the store name with the department name in the following
          format: <code>{store name} {department name}</code>. For example, <code>gMart</code> and
          <code>gMart Pharmacy</code>.</li>
<li>If the department name is explicitly branded, specify a department name by itself. For
            example: <code>Best Buy</code> and <code>Geek Squad</code>.</li>
</ul>
</td>
</tr>
<tr>
<td><code>geo</code></td>
<td><p><code><a href="https://schema.org/GeoCoordinates">GeoCoordinates</a></code></p>
<p>Geographic coordinates of the business.</p></td>
</tr>
<tr>
<td><code>geo.latitude</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The latitude of the business location. The precision must be at least 5
      decimal places.</p></td>
</tr>
<tr>
<td><code>geo.longitude</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The longitude of the business location. The precision must be at least 5
      decimal places.</p></td>
</tr>
<tr>
<td><code>menu</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code> </p>
<p>For food establishments, the fully-qualified URL of the menu.</p></td>
</tr>
<tr>
<td><code>openingHoursSpecification</code></td>
<td><p>Array or single object (both supported) of
        <code><a href="https://schema.org/OpeningHoursSpecification">OpeningHoursSpecification</a></code></p>
<p>Hours during which the business location is open.</p></td>
</tr>
<tr>
<td><code>openingHoursSpecification.closes</code></td>
<td><p><code><a href="https://schema.org/Time">Time</a></code></p>
<p>The time the business location closes, in hh:mm:ss format.</p></td>
</tr>
<tr>
<td><code>openingHoursSpecification.dayOfWeek</code></td>
<td><p><code><a href="https://schema.org/DayOfWeek">DayOfWeek</a></code></p>
<p>One or more of the following values: </p>
<ul>
<li><code>https://schema.org/Monday</code>: The day known as Monday.</li>
<li><code>https://schema.org/Tuesday</code>: The day known as Tuesday.</li>
<li><code>https://schema.org/Wednesday</code>: The day known as Wednesday.</li>
<li><code>https://schema.org/Thursday</code>: The day known as Thursday.</li>
<li><code>https://schema.org/Friday</code>: The day known as Friday.</li>
<li><code>https://schema.org/Saturday</code>: The day known as Saturday.</li>
<li><code>https://schema.org/Sunday</code>: The day known as Sunday.</li>
</ul>
<aside>
      We also support the short names without the URL prefix (for example, <code>Monday</code>).</aside>
</td>
</tr>
<tr>
<td><code>openingHoursSpecification.opens</code></td>
<td><p><code><a href="https://schema.org/Time">Time</a></code></p>
<p>The time the business location opens, in hh:mm:ss format.</p></td>
</tr>
<tr>
<td><code>openingHoursSpecification.validFrom</code></td>
<td><p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The start date of a seasonal business closure, in YYYY-MM-DD format.</p></td>
</tr>
<tr>
<td><code>openingHoursSpecification.validThrough</code></td>
<td><p><code><a href="https://schema.org/Date">Date</a></code> </p>
<p>The end date of a seasonal business closure, in YYYY-MM-DD format.</p></td>
</tr>
<tr>
<td><code>priceRange</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code> </p>
<p>The relative price range of a business, commonly specified by either a numerical range
        (for example, "$10-15") or a normalized number of currency signs (for example, "$$$").</p>
<p>This field must be shorter than 100 characters. If it's 100 characters or longer, Google
        won't show a price range for the business.</p></td>
</tr>
<tr>
<td><code>review</code></td>
<td><p><a href="https://schema.org/Review">Review</a></p>
<p><b>This property is only recommended for sites that capture reviews about other local businesses</b>: A review of the local business. Follow the
        <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
          guidelines</a> and the list of required and recommended
        <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">review
          properties</a>.</p></td>
</tr>
<tr>
<td><code>servesCuisine</code></td>
<td><p><code><a href="https://schema.org/servesCuisine">servesCuisine</a></code></p>
<p>The type of cuisine the restaurant serves.</p></td>
</tr>
<tr>
<td><code>telephone</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A business phone number meant to be the primary contact method for customers.
      Be sure to include the country code and area code in the phone number.</p></td>
</tr>
<tr>
<td><code>url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The fully-qualified URL of the specific business location. The URL must be a working link.</p></td>
</tr>
</tbody>
</table>

<h3 id="carousel">
  Restaurant carousel (limited access)
    </h3>

<aside>The Restaurant carousel is currently limited to a small set of restaurant providers.
      If you would like to participate, <a href="https://docs.google.com/a/google.com/forms/d/e/1FAIpQLSdZCJXAe2TtpiBe8Lx2dWR6LatLcCbFq7SZsyWqH6xJ7ulbaQ/viewform">register your interest</a> in our form.</aside>

<p>
      If you have multiple restaurants listed on your site, and you want them to be eligible for a
      host carousel, add the Carousel object. In addition to the <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel">standard Carousel properties</a>, define the following properties in your Carousel object. While carousel properties
      aren't required, you must add the following properties if you want your restaurant list to be
      eligible for a host carousel.
    </p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>image</code></td>
<td><p>Repeated <code><a href="https://schema.org/URL">URL</a></code> or <code><a href="https://schema.org/ImageObject">ImageObject</a></code></p>
<p>One or more images of the restaurant.</p>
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
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the restaurant.</p></td>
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
<td><code>address</code></td>
<td><p><code><a href="https://schema.org/PostalAddress">PostalAddress</a></code></p>
<p>The physical location of the business. Include as many properties as possible. The more
        properties you provide, the higher quality the result is to users. For example:</p>
<devsite-code><pre>"address": {
  "@type": "PostalAddress",
  "streetAddress": "148 W 51st St",
  "addressLocality": "New York",
  "addressRegion": "NY",
  "postalCode": "10019",
  "addressCountry": "US"
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>servesCuisine</code></td>
<td><p><code><a href="https://schema.org/servesCuisine">servesCuisine</a></code></p>
<p>The type of cuisine the restaurant serves.</p></td>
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
