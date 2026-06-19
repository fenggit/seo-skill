---
source: "https://developers.google.com/search/docs/appearance/structured-data/review-snippet"
title: "Review snippet ( Review , AggregateRating ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Review snippet ( Review , AggregateRating ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/review-snippet
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>A review snippet is a short excerpt of a review or a rating from a review website, usually an
  average of the combined rating scores from many reviewers. When Google finds valid reviews or
  ratings markup, we may show a rich snippet that includes stars and other summary info from
  reviews or ratings. In addition to the text of the review, a rating is an evaluation described
  on a numeric scale (such as 1 to 5). Review snippets may appear in rich results or Google
  Knowledge Panels. You can supply ratings for the following features:
</p>

<figure>
<img alt="Review snippet on Google Search" src="https://developers.google.com/static/search/docs/images/reviews04.png"/>
<figcaption>
<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>
</figcaption>
</figure>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/book">Book</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/course">Course list</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/event">Event</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business">Local business</a> (only for
    sites that capture reviews about other local businesses; see the <a href="https://developers.google.com#self-serving">guidelines about self-serving reviews</a>)
  </li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/product">Product</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/software-app">Software App</a></li>
</ul>

<p>
    Google also supports reviews for the following schema.org types (and their subtypes):
</p>

<ul>
<li><code><a href="https://schema.org/CreativeWorkSeason">CreativeWorkSeason</a></code></li>
<li><code><a href="https://schema.org/CreativeWorkSeries">CreativeWorkSeries</a></code></li>
<li><code><a href="https://schema.org/Episode">Episode</a></code></li>
<li><code><a href="https://schema.org/Game">Game</a></code></li>
<li><code><a href="https://schema.org/MediaObject">MediaObject</a></code></li>
<li><code><a href="https://schema.org/MusicPlaylist">MusicPlaylist</a></code></li>
<li><code><a href="https://schema.org/MusicRecording">MusicRecording</a></code></li>
<li><code><a href="https://schema.org/Organization">Organization</a></code>
      (only for sites that capture reviews about other organizations; see the
      <a href="https://developers.google.com#self-serving">guidelines about self-serving reviews</a>)</li>
</ul>

<aside>
<b>Does your site provide reviews about other employers?</b> Use
  <a href="https://developers.google.com/search/docs/appearance/structured-data/employer-rating"><code>EmployerAggregateRating</code>
    structured
    data</a>.</aside>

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

<p>There are several ways you can add <code>Review</code> structured data to a page:</p>

<ul>
<li>Add a simple review.</li>
<li>Nest a review into another schema.org type using its
    <a href="https://schema.org/review"><code>review</code></a> property.</li>
<li>Add aggregate ratings. You can omit the rating for an individual review if your marked-up
    content contains both an author and a review date. For aggregate reviews, you must supply
    the average rating for the rich snippet to display.</li>
<li>Nest aggregate ratings into another schema.org type using its
    <a href="https://schema.org/aggregateRating"><code>aggregateRating</code></a>
    property.</li>
</ul>

<h3 id="simple-review-example">Simple review</h3>

<p>Here's an example of a simple review.</p>

<div>
<section>
<h3 id="json-ld">JSON-LD</h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Legal Seafood&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Review",
      "itemReviewed": {
        "@type": "Restaurant",
        "image": "https://www.example.com/seafood-restaurant.jpg",
        "name": "Legal Seafood",
        "servesCuisine": "Seafood",
        "priceRange": "$$$",
        "telephone": "1234567",
        "address" :{
          "@type": "PostalAddress",
          "streetAddress": "123 William St",
          "addressLocality": "New York",
          "addressRegion": "NY",
          "postalCode": "10038",
          "addressCountry": "US"
        }
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": 4
      },
      "author": {
        "@type": "Person",
        "name": "Bob Smith"
      },
      "publisher": {
        "@type": "Organization",
        "name": "Washington Times"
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
  &lt;title&gt;Legal Seafood&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Review",
      "itemReviewed": {
        "@type": "Restaurant",
        "image": "https://www.example.com/seafood-restaurant.jpg",
        "name": "Legal Seafood",
        "servesCuisine": "Seafood",
        "priceRange": "$$$",
        "telephone": "1234567",
        "address" :{
          "@type": "PostalAddress",
          "streetAddress": "123 William St",
          "addressLocality": "New York",
          "addressRegion": "NY",
          "postalCode": "10038",
          "addressCountry": "US"
        }
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": 4
      },
      "author": {
        "@type": "Person",
        "name": "Bob Smith"
      },
      "publisher": {
        "@type": "Organization",
        "name": "Washington Times"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa">RDFa</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="Review"&gt;
      &lt;div property="itemReviewed" typeof="Restaurant"&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span property="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span property="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span property="priceRange"&gt;$$$&lt;/span&gt;
        &lt;span property="telephone"&gt;1234567&lt;/span&gt;
        &lt;span property="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span property="reviewRating" typeof="Rating"&gt;
        &lt;span property="ratingValue"&gt;4&lt;/span&gt;
      &lt;/span&gt; stars -
      &lt;b&gt;"A good seafood place." &lt;/b&gt;
      &lt;span property="author" typeof="Person"&gt;
        &lt;span property="name"&gt;Bob Smith&lt;/span&gt;
      &lt;/span&gt;
      &lt;div property="publisher" typeof="Organization"&gt;
        &lt;meta property="name" content="Washington Times"&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="Review"&gt;
      &lt;div property="itemReviewed" typeof="Restaurant"&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span property="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span property="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span property="priceRange"&gt;$$$&lt;/span&gt;
        &lt;span property="telephone"&gt;1234567&lt;/span&gt;
        &lt;span property="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span property="reviewRating" typeof="Rating"&gt;
        &lt;span property="ratingValue"&gt;4&lt;/span&gt;
      &lt;/span&gt; stars -
      &lt;b&gt;"A good seafood place." &lt;/b&gt;
      &lt;span property="author" typeof="Person"&gt;
        &lt;span property="name"&gt;Bob Smith&lt;/span&gt;
      &lt;/span&gt;
      &lt;div property="publisher" typeof="Organization"&gt;
        &lt;meta property="name" content="Washington Times"&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata">Microdata</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Review"&gt;
      &lt;div itemprop="itemReviewed" itemscope itemtype="https://schema.org/Restaurant"&gt;
        &lt;img itemprop="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span itemprop="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span itemprop="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span itemprop="priceRange"&gt;$$$&lt;/span&gt;
        &lt;span itemprop="telephone"&gt;1234567&lt;/span&gt;
        &lt;span itemprop="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
        &lt;span itemprop="ratingValue"&gt;4&lt;/span&gt;
      &lt;/span&gt; stars -
      &lt;b&gt;"A good seafood place." &lt;/b&gt;
      &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
        &lt;span itemprop="name"&gt;Bob Smith&lt;/span&gt;
      &lt;/span&gt;
      &lt;div itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
        &lt;meta itemprop="name" content="Washington Times"&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Review"&gt;
      &lt;div itemprop="itemReviewed" itemscope itemtype="https://schema.org/Restaurant"&gt;
        &lt;img itemprop="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span itemprop="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span itemprop="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span itemprop="priceRange"&gt;$$$&lt;/span&gt;
        &lt;span itemprop="telephone"&gt;1234567&lt;/span&gt;
        &lt;span itemprop="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
        &lt;span itemprop="ratingValue"&gt;4&lt;/span&gt;
      &lt;/span&gt; stars -
      &lt;b&gt;"A good seafood place." &lt;/b&gt;
      &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
        &lt;span itemprop="name"&gt;Bob Smith&lt;/span&gt;
      &lt;/span&gt;
      &lt;div itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
        &lt;meta itemprop="name" content="Washington Times"&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="embedded-review-example">Nested review</h3>

<p>Here's an example of a review that's nested in a <code>Product</code>. You can copy and
  paste the example to your own HTML page.</p>

<div>
<section>
<h3 id="json-ld_1">JSON-LD</h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "brand": {
        "@type": "Brand",
        "name": "Penguin Books"
      },
      "description": "The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind.",
      "sku": "9780241984758",
      "mpn": "925872",
      "image": "https://www.example.com/catcher-in-the-rye-book-cover.jpg",
      "name": "The Catcher in the Rye",
      "review": [{
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 5
        },
        "author": {
          "@type": "Person",
          "name": "John Doe"
        }
       },
      {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 1
        },
        "author": {
          "@type": "Person",
          "name": "Jane Doe"
        }
      }],
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 88,
        "bestRating": 100,
        "ratingCount": 20
      },
      "offers": {
        "@type": "Offer",
        "url": "https://example.com/offers/catcher-in-the-rye",
        "priceCurrency": "USD",
        "price": 5.99,
        "priceValidUntil": "2024-11-05",
        "itemCondition": "https://schema.org/UsedCondition",
        "availability": "https://schema.org/InStock",
        "seller": {
          "@type": "Organization",
          "name": "eBay"
        }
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
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "brand": {
        "@type": "Brand",
        "name": "Penguin Books"
      },
      "description": "The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind.",
      "sku": "9780241984758",
      "mpn": "925872",
      "image": "https://www.example.com/catcher-in-the-rye-book-cover.jpg",
      "name": "The Catcher in the Rye",
      "review": [{
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 5
        },
        "author": {
          "@type": "Person",
          "name": "John Doe"
        }
       },
      {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 1
        },
        "author": {
          "@type": "Person",
          "name": "Jane Doe"
        }
      }],
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 88,
        "bestRating": 100,
        "ratingCount": 20
      },
      "offers": {
        "@type": "Offer",
        "url": "https://example.com/offers/catcher-in-the-rye",
        "priceCurrency": "USD",
        "price": 5.99,
        "priceValidUntil": "2024-11-05",
        "itemCondition": "https://schema.org/UsedCondition",
        "availability": "https://schema.org/InStock",
        "seller": {
          "@type": "Organization",
          "name": "eBay"
        }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_1">RDFa</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
  &lt;/head&gt;
    &lt;body&gt;
      &lt;div vocab="https://schema.org/" typeof="Product"&gt;
        &lt;div rel="schema:brand"&gt;
          &lt;div typeof="schema:Brand"&gt;
            &lt;div property="schema:name" content="Penguin"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div property="schema:description" content="The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind."&gt;&lt;/div&gt;
        &lt;div property="schema:sku" content="9780241984758"&gt;&lt;/div&gt;
        &lt;div property="schema:mpn" content="925872"&gt;&lt;/div&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/catcher-in-the-rye-book-cover.jpg" alt="Catcher in the Rye"/&gt;
        &lt;span property="name"&gt;The Catcher in the Rye&lt;/span&gt;
        &lt;div property="review" typeof="Review"&gt; Reviews:
          &lt;span property="reviewRating" typeof="Rating"&gt;
            &lt;span property="ratingValue"&gt;5&lt;/span&gt; -
          &lt;/span&gt;
          &lt;b&gt;"A masterpiece of literature" &lt;/b&gt; by
          &lt;span property="author" typeof="Person"&gt;
            &lt;span property="name"&gt;John Doe&lt;/span&gt;&lt;/span&gt;, written on
          &lt;meta property="datePublished" content="2006-05-04"&gt;4 May 2006
          &lt;div&gt;I really enjoyed this book. It captures the essential challenge people face as they try make sense of their lives and grow to adulthood.&lt;/div&gt;
          &lt;span property="publisher" typeof="Organization"&gt;
            &lt;meta property="name" content="Washington Times"&gt;
          &lt;/span&gt;
        &lt;/div&gt;&lt;div property="review" typeof="Review"&gt;
          &lt;span property="reviewRating" typeof="Rating"&gt;
            &lt;span property="ratingValue"&gt;1&lt;/span&gt; -
          &lt;/span&gt;
          &lt;b&gt;"The worst thing I've ever read" &lt;/b&gt; by
          &lt;span property="author" typeof="Person"&gt;
            &lt;span property="name"&gt;Jane Doe&lt;/span&gt;&lt;/span&gt;, written on
          &lt;meta property="datePublished" content="2006-05-10"&gt;10 May 2006
          &lt;span property="publisher" typeof="Organization"&gt;
            &lt;meta property="name" content="Washington Times"&gt;
          &lt;/span&gt;
        &lt;/div&gt;
        &lt;div rel="schema:aggregateRating"&gt;
          &lt;div typeof="schema:AggregateRating"&gt;
            &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
            &lt;div property="schema:ratingValue" content="4.4"&gt;4,4&lt;/div&gt; stars
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:offers"&gt;
          &lt;div typeof="schema:Offer"&gt;
            &lt;div property="schema:price" content="4.99"&gt;&lt;/div&gt;
            &lt;div property="schema:availability" content="https://schema.org/InStock"&gt;&lt;/div&gt;
            &lt;div property="schema:priceCurrency" content="GBP"&gt;&lt;/div&gt;
            &lt;div property="schema:priceValidUntil" datatype="xsd:date" content="2024-11-21"&gt;&lt;/div&gt;
            &lt;div rel="schema:url" resource="https://example.com/catcher"&gt;&lt;/div&gt;
            &lt;div property="schema:itemCondition" content="https://schema.org/UsedCondition"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
  &lt;/head&gt;
    &lt;body&gt;
      &lt;div vocab="https://schema.org/" typeof="Product"&gt;
        &lt;div rel="schema:brand"&gt;
          &lt;div typeof="schema:Brand"&gt;
            &lt;div property="schema:name" content="Penguin"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div property="schema:description" content="The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind."&gt;&lt;/div&gt;
        &lt;div property="schema:sku" content="9780241984758"&gt;&lt;/div&gt;
        &lt;div property="schema:mpn" content="925872"&gt;&lt;/div&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/catcher-in-the-rye-book-cover.jpg" alt="Catcher in the Rye"/&gt;
        &lt;span property="name"&gt;The Catcher in the Rye&lt;/span&gt;
        &lt;div property="review" typeof="Review"&gt; Reviews:
          &lt;span property="reviewRating" typeof="Rating"&gt;
            &lt;span property="ratingValue"&gt;5&lt;/span&gt; -
          &lt;/span&gt;
          &lt;b&gt;"A masterpiece of literature" &lt;/b&gt; by
          &lt;span property="author" typeof="Person"&gt;
            &lt;span property="name"&gt;John Doe&lt;/span&gt;&lt;/span&gt;, written on
          &lt;meta property="datePublished" content="2006-05-04"&gt;4 May 2006
          &lt;div&gt;I really enjoyed this book. It captures the essential challenge people face as they try make sense of their lives and grow to adulthood.&lt;/div&gt;
          &lt;span property="publisher" typeof="Organization"&gt;
            &lt;meta property="name" content="Washington Times"&gt;
          &lt;/span&gt;
        &lt;/div&gt;&lt;div property="review" typeof="Review"&gt;
          &lt;span property="reviewRating" typeof="Rating"&gt;
            &lt;span property="ratingValue"&gt;1&lt;/span&gt; -
          &lt;/span&gt;
          &lt;b&gt;"The worst thing I've ever read" &lt;/b&gt; by
          &lt;span property="author" typeof="Person"&gt;
            &lt;span property="name"&gt;Jane Doe&lt;/span&gt;&lt;/span&gt;, written on
          &lt;meta property="datePublished" content="2006-05-10"&gt;10 May 2006
          &lt;span property="publisher" typeof="Organization"&gt;
            &lt;meta property="name" content="Washington Times"&gt;
          &lt;/span&gt;
        &lt;/div&gt;
        &lt;div rel="schema:aggregateRating"&gt;
          &lt;div typeof="schema:AggregateRating"&gt;
            &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
            &lt;div property="schema:ratingValue" content="4.4"&gt;4,4&lt;/div&gt; stars
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:offers"&gt;
          &lt;div typeof="schema:Offer"&gt;
            &lt;div property="schema:price" content="4.99"&gt;&lt;/div&gt;
            &lt;div property="schema:availability" content="https://schema.org/InStock"&gt;&lt;/div&gt;
            &lt;div property="schema:priceCurrency" content="GBP"&gt;&lt;/div&gt;
            &lt;div property="schema:priceValidUntil" datatype="xsd:date" content="2024-11-21"&gt;&lt;/div&gt;
            &lt;div rel="schema:url" resource="https://example.com/catcher"&gt;&lt;/div&gt;
            &lt;div property="schema:itemCondition" content="https://schema.org/UsedCondition"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_1">Microdata</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Product"&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="Penguin" /&gt;
      &lt;/div&gt;
      &lt;meta itemprop="description" content="The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind." /&gt;
      &lt;meta itemprop="sku" content="0446310786" /&gt;
      &lt;meta itemprop="mpn" content="925872" /&gt;
      &lt;img itemprop="image" src="https://example.com/photos/1x1/catcher-in-the-rye-book-cover.jpg" alt="Catcher in the Rye"/&gt;
      &lt;span itemprop="name"&gt;The Catcher in the Rye&lt;/span&gt;
      &lt;div itemprop="review" itemscope itemtype="https://schema.org/Review"&gt; Reviews:
        &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
          &lt;span itemprop="ratingValue"&gt;5&lt;/span&gt; -
        &lt;/span&gt;
        &lt;b&gt;"A masterpiece of literature" &lt;/b&gt; by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;span itemprop="name"&gt;John Doe&lt;/span&gt;&lt;/span&gt;, written on
        &lt;meta itemprop="datePublished" content="2006-05-04"&gt;4 May 2006
        &lt;div&gt;I really enjoyed this book. It captures the essential challenge people face as they try make sense of their lives and grow to adulthood.&lt;/div&gt;
        &lt;span itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
            &lt;meta itemprop="name" content="Washington Times"&gt;
        &lt;/span&gt;
      &lt;/div&gt;&lt;div itemprop="review" itemscope itemtype="https://schema.org/Review"&gt;
        &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
            &lt;span itemprop="ratingValue"&gt;1&lt;/span&gt; -
        &lt;/span&gt;
        &lt;b&gt;"The worst thing I've ever read" &lt;/b&gt; by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;span itemprop="name"&gt;Jane Doe&lt;/span&gt;&lt;/span&gt;, written on
        &lt;meta itemprop="datePublished" content="2006-05-10"&gt;10 May 2006
        &lt;span itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
          &lt;meta itemprop="name" content="Washington Times"&gt;
        &lt;/span&gt;
      &lt;/div&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;span itemprop="ratingValue" content="4.4"&gt;4,4&lt;/span&gt; stars
      &lt;/div&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/Offer" itemscope&gt;
        &lt;link itemprop="url" href="https://example.com/catcher" /&gt;
        &lt;meta itemprop="availability" content="https://schema.org/InStock" /&gt;
        &lt;meta itemprop="priceCurrency" content="GBP" /&gt;
        &lt;meta itemprop="itemCondition" content="https://schema.org/UsedCondition" /&gt;
        &lt;meta itemprop="price" content="4.99" /&gt;
        &lt;meta itemprop="priceValidUntil" content="2024-11-21" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Catcher in the Rye&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Product"&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="Penguin" /&gt;
      &lt;/div&gt;
      &lt;meta itemprop="description" content="The Catcher in the Rye is a classic coming-of-age story: an story of teenage alienation, capturing the human need for connection and the bewildering sense of loss as we leave childhood behind." /&gt;
      &lt;meta itemprop="sku" content="0446310786" /&gt;
      &lt;meta itemprop="mpn" content="925872" /&gt;
      &lt;img itemprop="image" src="https://example.com/photos/1x1/catcher-in-the-rye-book-cover.jpg" alt="Catcher in the Rye"/&gt;
      &lt;span itemprop="name"&gt;The Catcher in the Rye&lt;/span&gt;
      &lt;div itemprop="review" itemscope itemtype="https://schema.org/Review"&gt; Reviews:
        &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
          &lt;span itemprop="ratingValue"&gt;5&lt;/span&gt; -
        &lt;/span&gt;
        &lt;b&gt;"A masterpiece of literature" &lt;/b&gt; by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;span itemprop="name"&gt;John Doe&lt;/span&gt;&lt;/span&gt;, written on
        &lt;meta itemprop="datePublished" content="2006-05-04"&gt;4 May 2006
        &lt;div&gt;I really enjoyed this book. It captures the essential challenge people face as they try make sense of their lives and grow to adulthood.&lt;/div&gt;
        &lt;span itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
            &lt;meta itemprop="name" content="Washington Times"&gt;
        &lt;/span&gt;
      &lt;/div&gt;&lt;div itemprop="review" itemscope itemtype="https://schema.org/Review"&gt;
        &lt;span itemprop="reviewRating" itemscope itemtype="https://schema.org/Rating"&gt;
            &lt;span itemprop="ratingValue"&gt;1&lt;/span&gt; -
        &lt;/span&gt;
        &lt;b&gt;"The worst thing I've ever read" &lt;/b&gt; by
        &lt;span itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
          &lt;span itemprop="name"&gt;Jane Doe&lt;/span&gt;&lt;/span&gt;, written on
        &lt;meta itemprop="datePublished" content="2006-05-10"&gt;10 May 2006
        &lt;span itemprop="publisher" itemscope itemtype="https://schema.org/Organization"&gt;
          &lt;meta itemprop="name" content="Washington Times"&gt;
        &lt;/span&gt;
      &lt;/div&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;span itemprop="ratingValue" content="4.4"&gt;4,4&lt;/span&gt; stars
      &lt;/div&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/Offer" itemscope&gt;
        &lt;link itemprop="url" href="https://example.com/catcher" /&gt;
        &lt;meta itemprop="availability" content="https://schema.org/InStock" /&gt;
        &lt;meta itemprop="priceCurrency" content="GBP" /&gt;
        &lt;meta itemprop="itemCondition" content="https://schema.org/UsedCondition" /&gt;
        &lt;meta itemprop="price" content="4.99" /&gt;
        &lt;meta itemprop="priceValidUntil" content="2024-11-21" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="aggregate-rating">Aggregate rating</h3>

<p>Here's an example of an aggregate rating.</p>

<div>
<section>
<h3 id="json-ld_2">JSON-LD</h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "AggregateRating",
      "itemReviewed": {
        "@type": "Restaurant",
        "image": "https://www.example.com/seafood-restaurant.jpg",
        "name": "Legal Seafood",
        "servesCuisine": "Seafood",
        "telephone": "1234567",
        "address" : {
          "@type": "PostalAddress",
          "streetAddress": "123 William St",
          "addressLocality": "New York",
          "addressRegion": "NY",
          "postalCode": "10038",
          "addressCountry": "US"
        }
      },
      "ratingValue": 88,
      "bestRating": 100,
      "ratingCount": 20
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "AggregateRating",
      "itemReviewed": {
        "@type": "Restaurant",
        "image": "https://www.example.com/seafood-restaurant.jpg",
        "name": "Legal Seafood",
        "servesCuisine": "Seafood",
        "telephone": "1234567",
        "address" : {
          "@type": "PostalAddress",
          "streetAddress": "123 William St",
          "addressLocality": "New York",
          "addressRegion": "NY",
          "postalCode": "10038",
          "addressCountry": "US"
        }
      },
      "ratingValue": 88,
      "bestRating": 100,
      "ratingCount": 20
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_2">RDFa</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="AggregateRating"&gt;
      &lt;div property="itemReviewed" typeof="Restaurant"&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span property="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span property="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span property="telephone"&gt;1234567&lt;/span&gt;
        &lt;span property="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span property="ratingValue"&gt;4.2&lt;/span&gt; out of &lt;span property="bestRating"&gt;5&lt;/span&gt; stars -
      &lt;span property="ratingCount"&gt;123&lt;/span&gt; votes
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="AggregateRating"&gt;
      &lt;div property="itemReviewed" typeof="Restaurant"&gt;
        &lt;img property="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span property="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span property="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span property="telephone"&gt;1234567&lt;/span&gt;
        &lt;span property="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span property="ratingValue"&gt;4.2&lt;/span&gt; out of &lt;span property="bestRating"&gt;5&lt;/span&gt; stars -
      &lt;span property="ratingCount"&gt;123&lt;/span&gt; votes
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_2">Microdata</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/AggregateRating"&gt;
      &lt;div itemprop="itemReviewed" itemscope itemtype="https://schema.org/Restaurant"&gt;
        &lt;img itemprop="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span itemprop="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span itemprop="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span itemprop="telephone"&gt;1234567&lt;/span&gt;
        &lt;span itemprop="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span itemprop="ratingValue"&gt;4.2&lt;/span&gt; out of &lt;span itemprop="bestRating"&gt;5&lt;/span&gt; stars -
      &lt;span itemprop="ratingCount"&gt;123&lt;/span&gt; votes
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Legal Seafood&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/AggregateRating"&gt;
      &lt;div itemprop="itemReviewed" itemscope itemtype="https://schema.org/Restaurant"&gt;
        &lt;img itemprop="image" src="https://example.com/photos/1x1/seafood-restaurant.jpg" alt="Legal Seafood"/&gt;
        &lt;span itemprop="name"&gt;Legal Seafood&lt;/span&gt;
        &lt;span itemprop="servesCuisine"&gt;Seafood&lt;/span&gt;
        &lt;span itemprop="telephone"&gt;1234567&lt;/span&gt;
        &lt;span itemprop="address"&gt;123 William St, New York&lt;/span&gt;
      &lt;/div&gt;
      &lt;span itemprop="ratingValue"&gt;4.2&lt;/span&gt; out of &lt;span itemprop="bestRating"&gt;5&lt;/span&gt; stars -
      &lt;span itemprop="ratingCount"&gt;123&lt;/span&gt; votes
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="embedded-aggregate-rating">Nested aggregate rating</h3>

<p>Here's an example of an aggregate rating that's nested in a <code>Product</code>. You can copy and paste the
  example to your own HTML page.</p>

<div>
<section>
<h3 id="json-ld_3">JSON-LD</h3>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org/",
    "@type": "Product",
    "name": "Executive Anvil",
    "image": [
      "https://example.com/photos/1x1/photo.jpg",
      "https://example.com/photos/4x3/photo.jpg",
      "https://example.com/photos/16x9/photo.jpg"
     ],
    "brand": {
      "@type": "Brand",
      "name": "ACME"
    },
    "aggregateRating": {
      "@type": "AggregateRating",
      "ratingValue": 4.4,
      "ratingCount": 89
    },
    "offers": {
      "@type": "AggregateOffer",
      "lowPrice": 119.99,
      "highPrice": 199.99,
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
  &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org/",
    "@type": "Product",
    "name": "Executive Anvil",
    "image": [
      "https://example.com/photos/1x1/photo.jpg",
      "https://example.com/photos/4x3/photo.jpg",
      "https://example.com/photos/16x9/photo.jpg"
     ],
    "brand": {
      "@type": "Brand",
      "name": "ACME"
    },
    "aggregateRating": {
      "@type": "AggregateRating",
      "ratingValue": 4.4,
      "ratingCount": 89
    },
    "offers": {
      "@type": "AggregateOffer",
      "lowPrice": 119.99,
      "highPrice": 199.99,
      "priceCurrency": "USD"
    }
  }
  &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="rdfa_3">RDFa</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="Product"&gt;
     &lt;span property="brand" typeof="Brand"&gt;ACME&lt;/span&gt; &lt;span property="name"&gt;Executive Anvil&lt;/span&gt;
     &lt;img property="image" src="https://example.com/photos/1x1/anvil_executive.jpg" alt="Executive Anvil logo" /&gt;
     &lt;span property="aggregateRating"
           typeof="AggregateRating"&gt;
      Average rating: &lt;span property="ratingValue"&gt;4.4&lt;/span&gt;, based on
      &lt;span property="ratingCount"&gt;89&lt;/span&gt; reviews
     &lt;/span&gt;
     &lt;span property="offers" typeof="AggregateOffer"&gt;
      from $&lt;span property="lowPrice"&gt;119.99&lt;/span&gt; to
      $&lt;span property="highPrice"&gt;199.99&lt;/span&gt;
      &lt;meta property="priceCurrency" content="USD" /&gt;
     &lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div vocab="https://schema.org/" typeof="Product"&gt;
     &lt;span property="brand" typeof="Brand"&gt;ACME&lt;/span&gt; &lt;span property="name"&gt;Executive Anvil&lt;/span&gt;
     &lt;img property="image" src="https://example.com/photos/1x1/anvil_executive.jpg" alt="Executive Anvil logo" /&gt;
     &lt;span property="aggregateRating"
           typeof="AggregateRating"&gt;
      Average rating: &lt;span property="ratingValue"&gt;4.4&lt;/span&gt;, based on
      &lt;span property="ratingCount"&gt;89&lt;/span&gt; reviews
     &lt;/span&gt;
     &lt;span property="offers" typeof="AggregateOffer"&gt;
      from $&lt;span property="lowPrice"&gt;119.99&lt;/span&gt; to
      $&lt;span property="highPrice"&gt;199.99&lt;/span&gt;
      &lt;meta property="priceCurrency" content="USD" /&gt;
     &lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="microdata_3">Microdata</h3>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Product"&gt;
      &lt;span itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;ACME&lt;/span&gt; &lt;span itemprop="name"&gt;Executive Anvil&lt;/span&gt;
      &lt;img itemprop="image" src="https://example.com/photos/1x1/anvil_executive.jpg" /&gt;
      &lt;span itemprop="aggregateRating" itemscope itemtype="https://schema.org/AggregateRating"&gt;
        Average rating: &lt;span itemprop="ratingValue"&gt;4.4&lt;/span&gt;, based on
        &lt;span itemprop="ratingCount"&gt;89&lt;/span&gt; reviews
      &lt;/span&gt;
      &lt;span itemprop="offers" itemscope itemtype="https://schema.org/AggregateOffer"&gt;
        from $&lt;span itemprop="lowPrice"&gt;119.99&lt;/span&gt; to
        $&lt;span itemprop="highPrice"&gt;199.99&lt;/span&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
      &lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemscope itemtype="https://schema.org/Product"&gt;
      &lt;span itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;ACME&lt;/span&gt; &lt;span itemprop="name"&gt;Executive Anvil&lt;/span&gt;
      &lt;img itemprop="image" src="https://example.com/photos/1x1/anvil_executive.jpg" /&gt;
      &lt;span itemprop="aggregateRating" itemscope itemtype="https://schema.org/AggregateRating"&gt;
        Average rating: &lt;span itemprop="ratingValue"&gt;4.4&lt;/span&gt;, based on
        &lt;span itemprop="ratingCount"&gt;89&lt;/span&gt; reviews
      &lt;/span&gt;
      &lt;span itemprop="offers" itemscope itemtype="https://schema.org/AggregateOffer"&gt;
        from $&lt;span itemprop="lowPrice"&gt;119.99&lt;/span&gt; to
        $&lt;span itemprop="highPrice"&gt;199.99&lt;/span&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
      &lt;/span&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h2 id="guidelines">Guidelines</h2>

<p>Your content must follow these guidelines to be eligible to appear as a rich result.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines,
  then Google may take <a href="https://support.google.com/webmasters/answer/2604824">manual action</a>
  against it. Once you have remedied the problem, you can submit your site for
  <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Make sure to mark up an aggregate evaluation of an item by many people with
    <a href="https://schema.org/AggregateRating">schema.org/AggregateRating</a>. Google may
    display aggregate ratings as rich snippets or, for certain types of items, answers in
    search results.</li>
<li>Refer clearly to a specific product or service by nesting the review within the markup of
    another schema.org type, such as <a href="https://schema.org/Book">schema.org/Book</a> or
    <a href="https://schema.org/Recipe">schema.org/Recipe</a>, or by using a
    schema.org type as a value for the <code>itemReviewed</code> property.</li>
<li>Make sure the review content you mark up are readily available to users from the
    marked-up page. It must be immediately obvious to users that the page has review
    content. For example, if you marked up reviews, users should be able to see the text of the
    review and associated rating. If you use <code>AggregateRating</code>, users should be able to
    see that aggregate rating on the page.</li>
<li>We recommend only accepting ratings that are accompanied by a review comment and author's name.
    While not required, this approach can help your users see supporting details that explain the
    rating.</li>
<li>Provide review information about a specific item, not about a category or a list of
    items.
  </li>
<li>If you include multiple individual reviews, also include an aggregate rating of the individual reviews.</li>
<li>Don't aggregate reviews or ratings from other websites.</li>
<li>If the review snippet is for a local business or an organization, you must follow these additional guidelines:
    <ul>
<li>If the entity that's being reviewed controls the reviews about itself, their pages
        that use <code>LocalBusiness</code> or any other type of <code>Organization</code>
        structured data are ineligible for star review feature. For example, a review about entity A is placed on
        the website of entity A, either directly in their structured data or through an
        embedded third-party widget (for example, Google Business reviews or Facebook reviews widget).
        <aside>For more information, check out our
        <a href="https://developers.google.com/search/blog/2019/09/making-review-rich-results-more-helpful#updated">blog post on why we added this guideline</a>
        and our <a href="https://developers.google.com/search/blog/2019/09/making-review-rich-results-more-helpful#faq">FAQ about the change</a>.</aside>
</li>
<li>Ratings must be sourced directly from users.</li>
<li>Don't rely on human editors to create, curate, or compile ratings information for
        local businesses.</li>
</ul>
</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your structured data to display in search
  results. You can also include the recommended properties to add more information to your
  structured data, which could provide a better user experience.</p>

<h3 id="review-properties"><code>Review</code></h3>

<p>The full definition of <code>Review</code> is available at
  <a href="https://schema.org/Review">schema.org/Review</a>.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>author</code></td>
<td><p><code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The author of the review. The reviewer's name must be a valid name. For example,
          "50% off until Saturday" is not a valid name for a reviewer.</p>
<p>This field must be shorter than 100 characters. If it's longer than 100 characters,
          your page won't be eligible for an author-based review snippet.</p>
<p>
          To help Google best
          understand authors across various features, consider following the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.
        </p>
</td>
</tr>
<tr>
<td>
<code>itemReviewed</code> (if review is not a <a href="https://developers.google.com#embedded-review-example">Nested Review</a>)
      </td>
<td>
<p>One of the valid types</p>
<p>The item that is being reviewed. However, if the review is nested into another
          schema.org type using the
          <code><a href="https://schema.org/review">review</a></code> property,
          omit the <code>itemReviewed</code> property (we assume the parent item is the reviewed item).</p>
<p>
            The valid types for the reviewed item are:</p>
<ul>
<li><code><a href="https://schema.org/Book">Book</a></code></li>
<li><code><a href="https://schema.org/Course">Course</a></code></li>
<li><code><a href="https://schema.org/CreativeWorkSeason">CreativeWorkSeason</a></code></li>
<li><code><a href="https://schema.org/CreativeWorkSeries">CreativeWorkSeries</a></code></li>
<li><code><a href="https://schema.org/Episode">Episode</a></code></li>
<li><code><a href="https://schema.org/Event">Event</a></code></li>
<li><code><a href="https://schema.org/Game">Game</a></code></li>
<li><code><a href="https://schema.org/HowTo">HowTo</a></code></li>
<li><code><a href="https://schema.org/LocalBusiness">LocalBusiness</a></code></li>
<li><code><a href="https://schema.org/MediaObject">MediaObject</a></code></li>
<li><code><a href="https://schema.org/Movie">Movie</a></code></li>
<li><code><a href="https://schema.org/MusicPlaylist">MusicPlaylist</a></code></li>
<li><code><a href="https://schema.org/MusicRecording">MusicRecording</a></code></li>
<li><code><a href="https://schema.org/Organization">Organization</a></code></li>
<li><code><a href="https://schema.org/Product">Product</a></code></li>
<li><code><a href="https://schema.org/Recipe">Recipe</a></code></li>
<li><code><a href="https://schema.org/SoftwareApplication">SoftwareApplication</a></code></li>
</ul>
</td>
</tr>
<tr>
<td>
<code>itemReviewed.name</code> or parent item <code>name</code> in <a href="https://developers.google.com#embedded-review-example">Nested Review</a>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the item that is being reviewed. If the review is nested into another
          schema.org type using the
          <code><a href="https://schema.org/review">review</a></code> property,
          you still need to provide the <code>name</code> of the thing that is being reviewed. For example:</p>
<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Game",
  <strong>"name": "Firefly",</strong>
  "review": {
    "@type": "Review",
    "reviewRating": {
      "@type": "Rating",
      "ratingValue": 5
    },
    "author": {
      "@type": "Person",
      "name": "John Doe"
    }
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>reviewRating</code>
</td>
<td>
<p><code><a href="https://schema.org/Rating">Rating</a></code></p>
<p>The rating given in this review. The rating can be a nested
           <a href="https://schema.org/Rating"><code>Rating</code></a> or more specific subtype. The most typical
           subtype is <a href="https://developers.google.com#aggregated-rating-type-definition"><code>AggregateRating</code></a>.</p>
</td>
</tr>
<tr>
<td>
<code>reviewRating.ratingValue</code>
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

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>datePublished</code></td>
<td>
<p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The date that the review was published, in
            <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a> date
            format.
          </p>
</td>
</tr>
<tr>
<td>
<code>reviewRating.bestRating</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The highest value allowed in this rating system. If <code>bestRating</code>
          is omitted, 5 is assumed.</p>
</td>
</tr>
<tr>
<td>
<code>reviewRating.worstRating</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The lowest value allowed in this rating system. If <code>worstRating</code>
          is omitted, 1 is assumed.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="aggregated-rating-type-definition"><code>AggregateRating</code></h3>

<p>The full definition of <code>AggregateRating</code> is available at
    <a href="https://schema.org/AggregateRating">schema.org/AggregateRating</a>.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>itemReviewed</code> (if aggregate rating is not a <a href="https://developers.google.com#embedded-aggregate-rating">Nested Aggregate Rating</a>)
      </td>
<td>
<p>One of the valid types</p>
<p>The item that is being rated. However, if the aggregate rating is nested into
            another schema.org type using the
            <code><a href="https://schema.org/aggregateRating">aggregateRating</a></code>
            property, omit the <code>itemReviewed</code> property.</p>
<p>
              The valid types for the reviewed item are:</p>
<ul>
<li><code><a href="https://schema.org/Book">Book</a></code></li>
<li><code><a href="https://schema.org/Course">Course</a></code></li>
<li><code><a href="https://schema.org/CreativeWorkSeason">CreativeWorkSeason</a></code></li>
<li><code><a href="https://schema.org/CreativeWorkSeries">CreativeWorkSeries</a></code></li>
<li><code><a href="https://schema.org/Episode">Episode</a></code></li>
<li><code><a href="https://schema.org/Event">Event</a></code></li>
<li><code><a href="https://schema.org/Game">Game</a></code></li>
<li><code><a href="https://schema.org/HowTo">HowTo</a></code></li>
<li><code><a href="https://schema.org/LocalBusiness">LocalBusiness</a></code></li>
<li><code><a href="https://schema.org/MediaObject">MediaObject</a></code></li>
<li><code><a href="https://schema.org/Movie">Movie</a></code></li>
<li><code><a href="https://schema.org/MusicPlaylist">MusicPlaylist</a></code></li>
<li><code><a href="https://schema.org/MusicRecording">MusicRecording</a></code></li>
<li><code><a href="https://schema.org/Organization">Organization</a></code></li>
<li><code><a href="https://schema.org/Product">Product</a></code></li>
<li><code><a href="https://schema.org/Recipe">Recipe</a></code></li>
<li><code><a href="https://schema.org/SoftwareApplication">SoftwareApplication</a></code></li>
</ul>
</td>
</tr>
<tr>
<td>
<code>itemReviewed.name</code> or parent item <code>name</code> in <a href="https://developers.google.com#embedded-aggregate-rating">Nested Aggregate Rating</a>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the item that is being reviewed. If the review is nested into another
          schema.org type using the
          <code><a href="https://schema.org/aggregateRating">aggregateRating</a></code> property,
          you still need to provide the <code>name</code> of the thing that is being reviewed. For example:</p>
<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Game",
  <strong>"name": "Firefly",</strong>
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": 88,
    "bestRating": 100,
    "ratingCount": 20
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>ratingCount</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The total number of ratings for the item on your site. At least one of
          <code>ratingCount</code> or <code>reviewCount</code> is required.</p>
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
<tr>
<td>
<code>ratingValue</code>
</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code> or
           <code><a href="https://schema.org/Text">Text</a></code></p>
<p>The average rating for the item's quality using a numerical rating of either a number,
          fraction, or percentage (for example, <code>4</code>, <code>60%</code>, or <code>6 / 10</code>).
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
