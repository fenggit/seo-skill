---
source: "https://developers.google.com/search/docs/appearance/structured-data/product-snippet"
title: "Product snippet ( Product , Review , Offer ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Product snippet ( Product , Review , Offer ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/product-snippet
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="product snippet presentation in search results" src="https://developers.google.com/static/search/docs/images/product-snippet.png"/>

<p>
  When you add <code>Product</code> markup to your page, it can be eligible for display as a product
  snippet, which is a <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result">text result</a>
  that includes additional product information such as ratings, review information, price,
  and availability.
</p>

<p>
  This guide focuses on the <code>Product</code> structured data requirements for
  product snippets. If you're not sure which markup to use, read our
  <a href="https://developers.google.com/search/docs/appearance/structured-data/product">intro to <code>Product</code> markup</a>.
</p>

<aside><b>Can customers purchase products from you?</b> Consider adding
  <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing">merchant listing markup</a>.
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

<p>
  The following examples illustrate how to include structured data on your web pages for different
  situations.
</p>

<h3 id="product-review-page-example">Product review page</h3>

<p>Here's an example of structured data on a product review page for product snippets treatment in search results.</p>

<div>
<section>
<h4 id="json-ld">JSON-LD</h4>
<form><input/><textarea> &lt;html&gt;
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
      "description": "Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height.",
      "sku": "0446310786",
      "mpn": "925872",
      "brand": {
        "@type": "Brand",
        "name": "ACME"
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
          "name": "Fred Benson"
        }
      },
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 4.4,
        "reviewCount": 89
      },
      "offers": {
        "@type": "Offer",
        "url": "https://example.com/anvil",
        "priceCurrency": "USD",
        "price": 119.99,
        "priceValidUntil": "2024-11-20",
        "itemCondition": "https://schema.org/UsedCondition",
        "availability": "https://schema.org/InStock"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "name": "Executive Anvil",
      "description": "Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height.",
      "review": {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": 4,
          "bestRating": 5
        },
        "author": {
          "@type": "Person",
          "name": "Fred Benson"
        }
      },
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": 4.4,
        "reviewCount": 89
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="rdfa">RDFa</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
        &lt;div rel="schema:review"&gt;
          &lt;div typeof="schema:Review"&gt;
            &lt;div rel="schema:reviewRating"&gt;
              &lt;div typeof="schema:Rating"&gt;
                &lt;div property="schema:ratingValue" content="4"&gt;&lt;/div&gt;
                &lt;div property="schema:bestRating" content="5"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:author"&gt;
              &lt;div typeof="schema:Person"&gt;
                &lt;div property="schema:name" content="Fred Benson"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:image" resource="https://example.com/photos/4x3/photo.jpg"&gt;&lt;/div&gt;
        &lt;div property="schema:mpn" content="925872"&gt;&lt;/div&gt;
        &lt;div property="schema:name" content="Executive Anvil"&gt;&lt;/div&gt;
        &lt;div property="schema:description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height."&gt;&lt;/div&gt;
        &lt;div rel="schema:image" resource="https://example.com/photos/1x1/photo.jpg"&gt;&lt;/div&gt;
        &lt;div rel="schema:brand"&gt;
          &lt;div typeof="schema:Brand"&gt;
            &lt;div property="schema:name" content="ACME"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:aggregateRating"&gt;
          &lt;div typeof="schema:AggregateRating"&gt;
            &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
            &lt;div property="schema:ratingValue" content="4.4"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:offers"&gt;
          &lt;div typeof="schema:Offer"&gt;
            &lt;div property="schema:price" content="119.99"&gt;&lt;/div&gt;
            &lt;div property="schema:availability" content="https://schema.org/InStock"&gt;&lt;/div&gt;
            &lt;div property="schema:priceCurrency" content="USD"&gt;&lt;/div&gt;
            &lt;div property="schema:priceValidUntil" datatype="xsd:date" content="2024-11-20"&gt;&lt;/div&gt;
            &lt;div rel="schema:url" resource="https://example.com/anvil"&gt;&lt;/div&gt;
            &lt;div property="schema:itemCondition" content="https://schema.org/UsedCondition"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div rel="schema:image" resource="https://example.com/photos/16x9/photo.jpg"&gt;&lt;/div&gt;
        &lt;div property="schema:sku" content="0446310786"&gt;&lt;/div&gt;
      &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
        &lt;div rel="schema:review"&gt;
          &lt;div typeof="schema:Review"&gt;
            &lt;div rel="schema:reviewRating"&gt;
              &lt;div typeof="schema:Rating"&gt;
                &lt;div property="schema:ratingValue" content="4"&gt;&lt;/div&gt;
                &lt;div property="schema:bestRating" content="5"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:author"&gt;
              &lt;div typeof="schema:Person"&gt;
                &lt;div property="schema:name" content="Fred Benson"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div property="schema:name" content="Executive Anvil"&gt;&lt;/div&gt;
        &lt;div property="schema:description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height."&gt;&lt;/div&gt;
        &lt;div rel="schema:aggregateRating"&gt;
          &lt;div typeof="schema:AggregateRating"&gt;
            &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
            &lt;div property="schema:ratingValue" content="4.4"&gt;&lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata">Microdata</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="mpn" content="925872" /&gt;
      &lt;meta itemprop="name" content="Executive Anvil" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/16x9/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/4x3/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/1x1/photo.jpg" /&gt;
      &lt;meta itemprop="description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height." /&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/Offer" itemscope&gt;
        &lt;link itemprop="url" href="https://example.com/anvil" /&gt;
        &lt;meta itemprop="availability" content="https://schema.org/InStock" /&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
        &lt;meta itemprop="itemCondition" content="https://schema.org/UsedCondition" /&gt;
        &lt;meta itemprop="price" content="119.99" /&gt;
        &lt;meta itemprop="priceValidUntil" content="2024-11-20" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Fred Benson" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="reviewRating" itemtype="https://schema.org/Rating" itemscope&gt;
          &lt;meta itemprop="ratingValue" content="4" /&gt;
          &lt;meta itemprop="bestRating" content="5" /&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;meta itemprop="sku" content="0446310786" /&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="ACME" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="name" content="Executive Anvil" /&gt;
      &lt;meta itemprop="description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height." /&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Fred Benson" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="reviewRating" itemtype="https://schema.org/Rating" itemscope&gt;
          &lt;meta itemprop="ratingValue" content="4" /&gt;
          &lt;meta itemprop="bestRating" content="5" /&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="pros-cons-example">Pros and cons</h3>

<p>Here's an example of an editorial product review page with pros and cons for product snippets
  treatment in search results.</p>

<img alt="Example of visual appearance of pros and cons in search results" src="https://developers.google.com/static/search/docs/images/pros-and-cons.png"/>

<div>
<section>
<h4 id="json-ld_1">JSON-LD</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": "Cheese Grater Pro",
        "review": {
          "@type": "Review",
          "name": "Cheese Knife Pro review",
          "author": {
            "@type": "Person",
            "name": "Pascal Van Cleeff"
          },
          "positiveNotes": {
            "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "name": "Consistent results"
              },
              {
                "@type": "ListItem",
                "position": 2,
                "name": "Still sharp after many uses"
              }
            ]
          },
          "negativeNotes": {
            "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "name": "No child protection"
              },
              {
                "@type": "ListItem",
                "position": 2,
                "name": "Lacking advanced features"
              }
            ]
          }
        }
      }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": "Cheese Grater Pro",
        "review": {
          "@type": "Review",
          "name": "Cheese Knife Pro review",
          "author": {
            "@type": "Person",
            "name": "Pascal Van Cleeff"
          },
          "positiveNotes": {
            "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "name": "Consistent results"
              },
              {
                "@type": "ListItem",
                "position": 2,
                "name": "Still sharp after many uses"
              }
            ]
          },
          "negativeNotes": {
            "@type": "ItemList",
            "itemListElement": [
              {
                "@type": "ListItem",
                "position": 1,
                "name": "No child protection"
              },
              {
                "@type": "ListItem",
                "position": 2,
                "name": "Lacking advanced features"
              }
            ]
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
<h4 id="rdfa_1">RDFa</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div property="schema:name" content="Cheese Knife Pro review"&gt;&lt;/div&gt;
        &lt;div rel="schema:review"&gt;
          &lt;div typeof="schema:Review"&gt;
            &lt;div rel="schema:positiveNotes"&gt;
              &lt;div typeof="schema:ItemList"&gt;
                &lt;div rel="schema:itemListElement"&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="1"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Consistent results"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="2"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Still sharp after many uses"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:negativeNotes"&gt;
              &lt;div typeof="schema:ItemList"&gt;
                &lt;div rel="schema:itemListElement"&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="1"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="No child protection"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="2"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Lacking advanced features"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:author"&gt;
              &lt;div typeof="schema:Person"&gt;
                &lt;div property="schema:name" content="Pascal Van Cleeff"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div property="schema:name" content="Cheese Knife Pro review"&gt;&lt;/div&gt;
        &lt;div rel="schema:review"&gt;
          &lt;div typeof="schema:Review"&gt;
            &lt;div rel="schema:positiveNotes"&gt;
              &lt;div typeof="schema:ItemList"&gt;
                &lt;div rel="schema:itemListElement"&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="1"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Consistent results"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="2"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Still sharp after many uses"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:negativeNotes"&gt;
              &lt;div typeof="schema:ItemList"&gt;
                &lt;div rel="schema:itemListElement"&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="1"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="No child protection"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div typeof="schema:ListItem"&gt;
                    &lt;div property="schema:position" content="2"&gt;&lt;/div&gt;
                    &lt;div property="schema:name" content="Lacking advanced features"&gt;&lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            &lt;div rel="schema:author"&gt;
              &lt;div typeof="schema:Person"&gt;
                &lt;div property="schema:name" content="Pascal Van Cleeff"&gt;&lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata_1">Microdata</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="name" content="Cheese Knife Pro" /&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Pascal Van Cleeff" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="positiveNotes" itemtype="https://schema.org/ItemList" itemscope&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="1" /&gt;
            &lt;meta itemprop="name" content="Consistent results" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="2" /&gt;
            &lt;meta itemprop="name" content="Still sharp after many uses" /&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div itemprop="negativeNotes" itemtype="https://schema.org/ItemList" itemscope&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="1" /&gt;
            &lt;meta itemprop="name" content="No child protection" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="2" /&gt;
            &lt;meta itemprop="name" content="Lacking advanced features" /&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cheese Knife Pro review&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="name" content="Cheese Knife Pro" /&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Pascal Van Cleeff" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="positiveNotes" itemtype="https://schema.org/ItemList" itemscope&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="1" /&gt;
            &lt;meta itemprop="name" content="Consistent results" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="2" /&gt;
            &lt;meta itemprop="name" content="Still sharp after many uses" /&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div itemprop="negativeNotes" itemtype="https://schema.org/ItemList" itemscope&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="1" /&gt;
            &lt;meta itemprop="name" content="No child protection" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="itemListElement" itemtype="https://schema.org/ListItem" itemscope&gt;
            &lt;meta itemprop="position" content="2" /&gt;
            &lt;meta itemprop="name" content="Lacking advanced features" /&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="shopping-aggregator-page-example">Shopping aggregator page</h3>

<p>Here's an example of a shopping aggregator page for product snippets treatment in search results.</p>

<div>
<section>
<h4 id="json-ld_2">JSON-LD</h4>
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
        "description": "Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height.",
        "sku": "0446310786",
        "mpn": "925872",
        "brand": {
          "@type": "Brand",
          "name": "ACME"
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
            "name": "Fred Benson"
          }
        },
        "aggregateRating": {
          "@type": "AggregateRating",
          "ratingValue": 4.4,
          "reviewCount": 89
        },
        "offers": {
          "@type": "AggregateOffer",
          "offerCount": 5,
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
        "description": "Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height.",
        "sku": "0446310786",
        "mpn": "925872",
        "brand": {
          "@type": "Brand",
          "name": "ACME"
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
            "name": "Fred Benson"
          }
        },
        "aggregateRating": {
          "@type": "AggregateRating",
          "ratingValue": 4.4,
          "reviewCount": 89
        },
        "offers": {
          "@type": "AggregateOffer",
          "offerCount": 5,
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
<h4 id="rdfa_2">RDFa</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div rel="schema:review"&gt;
        &lt;div typeof="schema:Review"&gt;
          &lt;div rel="schema:reviewRating"&gt;
            &lt;div typeof="schema:Rating"&gt;
              &lt;div property="schema:ratingValue" content="4"&gt;&lt;/div&gt;
              &lt;div property="schema:bestRating" content="5"&gt;&lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div rel="schema:author"&gt;
            &lt;div typeof="schema:Person"&gt;
              &lt;div property="schema:name" content="Fred Benson"&gt;&lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:aggregateRating"&gt;
        &lt;div typeof="schema:AggregateRating"&gt;
          &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
          &lt;div property="schema:ratingValue" content="4.4"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/4x3/photo.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:mpn" content="925872"&gt;&lt;/div&gt;
      &lt;div property="schema:name" content="Executive Anvil"&gt;&lt;/div&gt;
      &lt;div property="schema:description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height."&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/1x1/photo.jpg"&gt;
      &lt;/div&gt;
      &lt;div rel="schema:brand"&gt;
        &lt;div typeof="schema:Brand"&gt;
          &lt;div property="schema:name" content="ACME"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:offers"&gt;
        &lt;div typeof="schema:AggregateOffer"&gt;
          &lt;div property="schema:offerCount" content="5"&gt;&lt;/div&gt;
          &lt;div property="schema:lowPrice" content="119.99"&gt;&lt;/div&gt;
          &lt;div property="schema:highPrice" content="199.99"&gt;&lt;/div&gt;
          &lt;div property="schema:priceCurrency" content="USD"&gt;&lt;/div&gt;
          &lt;div rel="schema:url" resource="https://example.com/anvil"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/16x9/photo.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:sku" content="0446310786"&gt;&lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div rel="schema:review"&gt;
        &lt;div typeof="schema:Review"&gt;
          &lt;div rel="schema:reviewRating"&gt;
            &lt;div typeof="schema:Rating"&gt;
              &lt;div property="schema:ratingValue" content="4"&gt;&lt;/div&gt;
              &lt;div property="schema:bestRating" content="5"&gt;&lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div rel="schema:author"&gt;
            &lt;div typeof="schema:Person"&gt;
              &lt;div property="schema:name" content="Fred Benson"&gt;&lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:aggregateRating"&gt;
        &lt;div typeof="schema:AggregateRating"&gt;
          &lt;div property="schema:reviewCount" content="89"&gt;&lt;/div&gt;
          &lt;div property="schema:ratingValue" content="4.4"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/4x3/photo.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:mpn" content="925872"&gt;&lt;/div&gt;
      &lt;div property="schema:name" content="Executive Anvil"&gt;&lt;/div&gt;
      &lt;div property="schema:description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height."&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/1x1/photo.jpg"&gt;
      &lt;/div&gt;
      &lt;div rel="schema:brand"&gt;
        &lt;div typeof="schema:Brand"&gt;
          &lt;div property="schema:name" content="ACME"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:offers"&gt;
        &lt;div typeof="schema:AggregateOffer"&gt;
          &lt;div property="schema:offerCount" content="5"&gt;&lt;/div&gt;
          &lt;div property="schema:lowPrice" content="119.99"&gt;&lt;/div&gt;
          &lt;div property="schema:highPrice" content="199.99"&gt;&lt;/div&gt;
          &lt;div property="schema:priceCurrency" content="USD"&gt;&lt;/div&gt;
          &lt;div rel="schema:url" resource="https://example.com/anvil"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/16x9/photo.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:sku" content="0446310786"&gt;&lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata_2">Microdata</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="mpn" content="925872" /&gt;
      &lt;meta itemprop="name" content="Executive Anvil" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/16x9/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/4x3/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/1x1/photo.jpg" /&gt;
      &lt;meta itemprop="description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height." /&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/AggregateOffer" itemscope&gt;
        &lt;meta itemprop="lowPrice" content="119.99" /&gt;
        &lt;meta itemprop="highPrice" content="199.99" /&gt;
        &lt;meta itemprop="offerCount" content="6" /&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Fred Benson" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="reviewRating" itemtype="https://schema.org/Rating" itemscope&gt;
          &lt;meta itemprop="ratingValue" content="4" /&gt;
          &lt;meta itemprop="bestRating" content="5" /&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;meta itemprop="sku" content="0446310786" /&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="ACME" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Executive Anvil&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="mpn" content="925872" /&gt;
      &lt;meta itemprop="name" content="Executive Anvil" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/16x9/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/4x3/photo.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/1x1/photo.jpg" /&gt;
      &lt;meta itemprop="description" content="Sleeker than ACME's Classic Anvil, the Executive Anvil is perfect for the business traveler looking for something to drop from a height." /&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/AggregateOffer" itemscope&gt;
        &lt;meta itemprop="lowPrice" content="119.99" /&gt;
        &lt;meta itemprop="highPrice" content="199.99" /&gt;
        &lt;meta itemprop="offerCount" content="6" /&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="review" itemtype="https://schema.org/Review" itemscope&gt;
        &lt;div itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;meta itemprop="name" content="Fred Benson" /&gt;
        &lt;/div&gt;
        &lt;div itemprop="reviewRating" itemtype="https://schema.org/Rating" itemscope&gt;
          &lt;meta itemprop="ratingValue" content="4" /&gt;
          &lt;meta itemprop="bestRating" content="5" /&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;meta itemprop="sku" content="0446310786" /&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="ACME" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h2 id="guidelines">Guidelines</h2>

<p>For your <code>Product</code> markup to be eligible for product snippets, you must follow these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Currently, product rich results only support pages that focus on a single product (or
    multiple variants of the same product). For example, "shoes in our shop" is not a specific product.
    This includes product variants where <a href="https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites#how-google-understands-urls-for-product-variants">each product variant has a distinct URL</a>.
    We recommend focusing on adding markup to product pages instead of pages that list products or a category of products.
  </li>
<li>For details about how to mark up product variants, refer to <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.</li>
<li>When offering products for sale in multiple currencies, have a distinct URL per currency.
    For example, if a product is available for sale in Canadian and US dollars, use two
    distinct URLs, one per currency.
  </li>
<li><a href="https://schema.org/Car"><code>Car</code></a>
    isn't supported automatically as a subtype of <code>Product</code>. For now, include
    both <a href="https://schema.org/Car"><code>Car</code></a> and
    <a href="https://schema.org/Product"><code>Product</code></a> types if you
    want to attach ratings to it and be eligible for the Search feature. For example in JSON-LD:
    <devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": ["Product", "Car"],
  ...
}</pre></devsite-code>
</li>
<li><b>For <a href="https://developers.google.com#pros-cons">pros and cons</a> structured data</b>:
    Only editorial product review pages are eligible for the pros and cons appearance in
    Search, not merchant product pages or customer product reviews.</li>
<li>If you're a merchant optimizing for all types of shopping results, we recommend putting
    <code>Product</code> structured data in the initial HTML for best results.</li>
<li><b>For JavaScript-generated <code>Product</code> markup</b>: Be aware that <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">dynamically-generated markup</a>
    can make Shopping crawls less frequent and less reliable, which can be an issue for
    fast-changing content like product availability and price. If you're using JavaScript to
    generate <code>Product</code> markup, make sure your server has enough computing resources to
    handle increased traffic from Google.</li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<ul>
<li>We don't allow content that promotes widely prohibited or regulated goods, services, or
    information that may facilitate serious, immediate, or long term harm to people. This
    includes content related to firearms and weapons, recreational drugs, tobacco and vaping
    products, and gambling-related products.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a
  rich result. You can also include the recommended properties to add more information to your
  structured data, which could provide a better user experience.</p>

<h3 id="product-properties"><code>Product</code></h3>

<p>The full definition of <code>Product</code> is available at
  <a href="https://schema.org/Product">schema.org/Product</a>. When you mark up
  your content for product information, use the following properties of the
  <code>Product</code> type:
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the product.</p>
</td>
</tr>
<tr>
<td>Product snippets require either <code>review</code> or <code>aggregateRating</code> or <code>offers</code></td>
<td>
<p>You must include one of the following properties:</p>
<ul>
<li><code>review</code></li>
<li><code>aggregateRating</code></li>
<li><code>offers</code></li>
</ul>
<aside>You only need to provide one of <code>review</code>,
          <code>aggregateRating</code>, and <code>offers</code>, but the product snippets
          section of the Rich Results Test may report a warning if you provide
          <code>offers</code> without <code>review</code> or <code>aggregateRating</code>
          properties.</aside>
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
<td><code>aggregateRating</code></td>
<td>
<p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code></p>
<p>A nested <code>aggregateRating</code> of the product. Follow the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
            guidelines</a> and the list of required and recommended
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregated-rating-type-definition"><code>AggregateRating</code>
            properties</a>.</p>
</td>
</tr>
<tr>
<td><code>offers</code></td>
<td>
<p><code><a href="https://schema.org/Offer">Offer</a></code> or <code><a href="https://schema.org/AggregateOffer">AggregateOffer</a></code></p>
<p>A nested <code>Offer</code> or
          <code>AggregateOffer</code> to sell the product. Include the required and
          recommended properties for either <a href="https://developers.google.com#offer-properties"><code>Offer</code></a>
          or <a href="https://developers.google.com#aggregate-offer-properties"><code>AggregateOffer</code></a> (whichever
          is applicable to your content).</p>
<p>
          To be eligible for the <a href="https://developers.google.com/search/docs/appearance/structured-data/product#price-drop">price drop enhancement</a>, use <a href="https://developers.google.com#offer-properties"><code>Offer</code></a>,
          not <code>AggregateOffer</code>.
        </p>
</td>
</tr>
<tr>
<td><code>review</code></td>
<td>
<p><a href="https://schema.org/Review"><code>Review</code></a></p>
<p>A nested <code>Review</code> of the product. Follow the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
            guidelines</a> and the list of required and recommended
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">review
            properties</a>.</p>
<p>If you add a review for the product, the reviewer's name must be a valid name for a <code>Person</code> or
          <code>Team</code>.</p>
<p><b>Not recommended</b>: 50% off on Black Friday</p>
<p><b>Recommended</b>: "James Smith" or "CNET Reviewers"</p>
<p>
          To manually tell Google about the <a href="https://developers.google.com#pros-cons">pros and cons</a> of an editorial product review page,
          add the <code>positiveNotes</code> and/or <code>negativeNotes</code> properties to your nested product review.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="product-reviews">Product Reviews</h3>

<h4 id="review-properties"><code>Review</code></h4>

<p>
  As reviews are shared by multiple structured data types (such as
  <code><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></code> and
  <code><a href="https://developers.google.com/search/docs/appearance/structured-data/movie">Movie</a></code>), the
  <code>Review</code> type is described separately in the
  <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet">review snippet documentation</a>.
</p>

<p>
  The following properties are additional properties for the Review type to help people
  see a high-level summary of the pros and cons of an editorial product review.
  The pros and cons experience is available in Dutch, English, French, German, Italian,
  Japanese, Polish, Portuguese, Spanish, and Turkish in all countries where Google Search
  is available.
</p>

<p>
  While Google tries to automatically understand the pros and cons of an editorial product
  review, you can explicitly provide this information by adding the <code>positiveNotes</code> and/or
  <code>negativeNotes</code> properties to your nested product review. Be sure to follow the
  <a href="https://developers.google.com#pros-cons-guidelines">pros and cons guidelines</a>.
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td>Two statements about the product</td>
<td>You must provide at least two statements about the product in any combination of
        positive or negative statements (for example, <code>ItemList</code> markup with two
        positive statements is valid):
        <ul>
<li><a href="https://developers.google.com#negative-notes"><code>negativeNotes</code></a></li>
<li><a href="https://developers.google.com#positive-notes"><code>positiveNotes</code></a></li>
</ul>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>negativeNotes</code></td>
<td>
<p><code><a href="https://schema.org/ItemList">ItemList</a></code>
          (see <a href="https://developers.google.com#pros-cons-item-list"><code>ItemList</code> for Positive and Negative Notes</a>
          on usage of <code>ItemList</code> in this context)
        </p>
<p>
          An optional nested list of negative statements about the product (cons).
        </p>
<p>
          To list multiple negative statements, specify multiple <code>ListItem</code>
          properties in an <code>itemListElement</code> array. For example:
        </p>
<devsite-code><pre>"review": {
  "@type": "Review",
  "negativeNotes": {
    "@type": "ItemList",
    "itemListElement": [
      {
        "@type": "ListItem",
        "position": 1,
        "name": "No child protection"
      },
      {
        "@type": "ListItem",
        "position": 2,
        "name": "Lacking advanced features"
      }
    ]
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>positiveNotes</code></td>
<td>
<p><code><a href="https://schema.org/ItemList">ItemList</a></code>
        (see <a href="https://developers.google.com#pros-cons-item-list"><code>ItemList</code> for Positive and Negative Notes</a>
        on usage of <code>ItemList</code> in this context)
      </p>
<p>
        An optional nested list of positive statements about the product (pros).
      </p>
<p>
        To list multiple positive statements, specify multiple <code>ListItem</code>
        properties in an <code>itemListElement</code> array. For example:
      </p>
<devsite-code><pre>"review": {
  "@type": "Review",
  "positiveNotes": {
    "@type": "ItemList",
    "itemListElement": [
      {
        "@type": "ListItem",
        "position": 1,
        "name": "Consistent results"
      },
      {
        "@type": "ListItem",
        "position": 2,
        "name": "Still sharp after many uses"
      }
    ]
  }
}</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<h4 id="pros-cons-item-list"><code>ItemList</code> for Positive and Negative Notes</h4>

<p>
  Positive and negative notes (pros and cons) inside the <code>Review</code> type make use
  of the generic <code>ItemList</code> and <code>ListItem</code> types.
  This section describes how to use these types for positive and negative notes.
</p>

<p>
  The following properties are used to capture pros and cons in a review.
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>itemListElement</code></td>
<td>
<p><code><a href="https://schema.org/ListItem">ListItem</a></code></p>
<p>
          A list of statements about the product, listed in a specific order.
          Specify each statement with a <code>ListItem</code>.
        </p>
</td>
</tr>
<tr>
<td><code>itemListElement.name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>
          The key statement of the review.
        </p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>itemListElement.position</code></td>
<td>
<p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>
          The position of the review. Position 1 signifies the first statement in the list.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="offer-details">Offer details</h3>

<h4 id="offer-properties"><code>Offer</code></h4>

<p>The full definition of <code>Offer</code> is available at
  <a href="https://schema.org/Offer">schema.org/Offer</a>. When marking up
  offers within a product, use the following properties of the <code>schema.org</code>
<a href="https://schema.org/Offer"><code>Offer</code></a> type.
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>price</code> or <code>priceSpecification.price</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The offer price of a product. Follow
          <a href="https://schema.org/price">schema.org usage guidelines</a>.</p>
<p>
          Here's an example of the <code>price</code> property (the value can be a JSON string
          or number):
        </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  <strong>"price": 39.99,</strong>
  "priceCurrency": "USD"
}</pre></devsite-code>
<p>
          Here's an example of how to specify that a product is available without payment:
        </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  <strong>"price": 0,</strong>
  "priceCurrency": "EUR"
}</pre></devsite-code>
<p>
          Alternatively, the offer price may be nested inside a <code>priceSpecification</code>
          property instead of being provided at the <code>Offer</code> level.
        </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  "priceSpecification": {
    "@type": "PriceSpecification",
    "price": 9.99,
    "priceCurrency": "AUD"
  }
}</pre></devsite-code>
<aside>
      If you use both the <code>offers.price</code> and <code>offers.priceSpecification</code>
      properties to encode an active price, Google will use the price provided through
      the <code>offers.price</code> property and ignore the <code>offers.priceSpecification</code>
      property.
    </aside>
<aside>If you have complex pricing, check out the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#pricing-example">pricing examples</a> and
          supported <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#offer-details">pricing properties</a> in the merchant listing documentation.
        </aside>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>availability</code></td>
<td>
<p><code><a href="https://schema.org/ItemAvailability">ItemAvailability</a></code></p>
<p>Use the single most appropriate product availability option from the following list.</p>
<ul>
<li><code>https://schema.org/BackOrder</code>: The item is on back order.</li>
<li><code>https://schema.org/Discontinued</code>: The item has been discontinued.</li>
<li><code>https://schema.org/InStock</code>: The item is in stock.</li>
<li><code>https://schema.org/InStoreOnly</code>: The item is only available for purchase in store.</li>
<li><code>https://schema.org/LimitedAvailability</code>: The item has limited availability.</li>
<li><code>https://schema.org/OnlineOnly</code>: The item is available online only.</li>
<li><code>https://schema.org/OutOfStock</code>: The item is currently out of stock.</li>
<li><code>https://schema.org/PreOrder</code>: The item is available for pre-order.</li>
<li><code>https://schema.org/PreSale</code>: The item is available for ordering and delivery before general availability.</li>
<li><code>https://schema.org/SoldOut</code>: The item has been sold out.</li>
</ul>
<p>The short names without the URL prefix are also supported (for example, <code>BackOrder</code>).</p>
</td>
</tr>
<tr>
<td><code>priceCurrency</code> or <code>priceSpecification.priceCurrency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency used to describe the product price, in three-letter
          <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a>
          format.</p>
<p>This property is currently recommended for product snippets to help Google
          determine the currency more accurately, but required for merchant listing experiences.
          It is therefore best to always provide this property.</p>
</td>
</tr>
<tr>
<td><code>priceValidUntil</code></td>
<td>
<p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The date (in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a>
          date format) after which the price will no longer be available, if applicable. Your product snippet
          may not display if the <code>priceValidUntil</code> property indicates a past date.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="unit-price-specification-properties"><code>UnitPriceSpecification</code></h4>

<p>
  The full definition of <code>UnitPriceSpecification</code> is available at
  <code><a href="https://schema.org/UnitPriceSpecification">schema.org/UnitPriceSpecification</a></code>.
  Use the following properties to capture more complex pricing schemes.
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>price</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>
          The offer price of a product. See also the <code>price</code> property of <code>Offer</code>.
        </p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>priceCurrency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency used to describe the product price, in three-letter
          <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.
          See also the <code>priceCurrency</code> property of <code>Offer</code>.</p>
<p>While this property is optional for product snippets, it's strongly recommended because
          it avoids pricing ambiguities and it's required for merchant
          listing experiences.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="aggregate-offer-properties"><code>AggregateOffer</code></h4>

<p>
  The full definition of <code>AggregateOffer</code> is available at
  <code><a href="https://schema.org/AggregateOffer">schema.org/AggregateOffer</a></code>.
  An <code>AggregateOffer</code> is a kind of <code>Offer</code> representing an aggregation of
  other offers. For example, it can be used for a product that is being sold by multiple merchants.
  Don't use <code>AggregateOffer</code> to describe a set of product variants.
  When marking up aggregate offers within a product, use the following properties of the <code>schema.org</code>
<a href="https://schema.org/AggregateOffer"><code>AggregateOffer</code></a> type:
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>lowPrice</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>
          The lowest price of all offers available. Use a decimal separator (<code>.</code>) when
          expressing fractions of a currency unit, such as 1.23 for $1.23 US dollars.
        </p>
</td>
</tr>
<tr>
<td><code>priceCurrency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency used to describe the product price, in three-letter
          <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>highPrice</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The highest price of all offers available. Use a floating point number if necessary.</p>
</td>
</tr>
<tr>
<td><code>offerCount</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The number of offers for the product.</p>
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

    <p>
      There are two Search Console reports related to <code>Product</code> structured data:
    </p>
<ul>
<li><b><a href="https://search.google.com/search-console/r/merchant-listings">Merchant listings report</a></b>:
        For pages where shoppers can buy products.</li>
<li><b><a href="https://search.google.com/search-console/r/product">Product snippets report</a></b>:
        For other product related pages such as product reviews and aggregator sites.</li>
</ul>
<p>
      Both reports provide warnings and errors related to <code>Product</code> structured data, but
      are separate due to the different requirements for the associated experiences. For example, the
      <a href="https://search.google.com/search-console/r/merchant-listings">Merchant listings report</a>
      includes checks for product snippets that include <code>Offer</code>
      structured data, so the
      <a href="https://search.google.com/search-console/r/product">Product snippets</a>
      report only needs to be consulted for non-merchant listing pages.
    </p>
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
