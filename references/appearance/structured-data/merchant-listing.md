---
source: "https://developers.google.com/search/docs/appearance/structured-data/merchant-listing"
title: "Merchant listing ( Product , Offer ) structured data"
last_updated: "2026-05-20 UTC"
fetched_at: "2026-06-19"
---

# Merchant listing ( Product , Offer ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/merchant-listing
> Last updated: 2026-05-20 UTC
> Fetched: 2026-06-19

<img alt="shopping knowledge panel presentation in search results" src="https://developers.google.com/static/search/docs/images/shopping-knowledge-panel.png"/>

<p>
  When you add <code>Product</code> markup to your page, it can be eligible for display in merchant
  listing experiences on Google Search, including the shopping knowledge panel,
  Google Images, popular product results, and product snippets. Merchant listings can
  highlight more specific data about a product, such as its price, availability, and shipping and
  return information.
</p>

<p>
  This guide focuses on the <code>Product</code> structured data requirements for
  merchant listings. If you're not sure which markup to use, read our
  <a href="https://developers.google.com/search/docs/appearance/structured-data/product">intro to <code>Product</code> markup</a>.
</p>

<aside><b>Do you have editorial product review pages?</b> Consider adding
  <a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet">product snippet markup</a>.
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

<h3 id="single-product-page-example">Product page with an offer</h3>

<p>Here's an example of a product page selling a product, with product reviews.</p>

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
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="pricing-examples">Pricing</h3>

<p>
  Google recognizes three kinds of prices:
</p>

<dl>
<dt>Active price</dt>
<dd>The price at which the product is currently offered.</dd>
<dt>Strikethrough price</dt>
<dd>During a sale, the higher regular price at which the product is normally offered. It may be
  displayed as a struck-through price to draw attention to a lowered active price.</dd>
<dt>Member price</dt>
<dd>The price at which the product is offered to a member of a particular loyalty program.</dd>
</dl>

<p>
  These prices are encoded using price specifications under the <code>Offer</code> object (with the
  exception of the active price, which can also be encoded at the offer level). The respective price
  specifications are identified by the price specification properties <code>priceType</code>
  and <code>validForMemberTier</code>, which must not be used together:
</p>

<ul>
<li>Active prices have neither a <code>priceType</code> nor a <code>validForMemberTier</code>
  property.</li>
<li>Strikethrough prices set the <code>priceType</code> property
  to <code>StrikethroughPrice</code> (for a transition period, <code>ListPrice</code> is also
  allowed) and cannot have a <code>validForMemberTier</code> property.</li>
<li>Member prices are marked with a <code>validForMemberTier</code> property and cannot have
  a <code>priceType</code> property.</li>
</ul>

<p>
  Price specifications containing both of these properties are ignored.
</p>

<h3 id="active-price-examples">Active price</h3>

<p>
  Here are two examples of encoding the active price in JSON-LD. The active price can be specified
  using the <code>price</code> property as follows:
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  <strong>"price": 10.00,
  "priceCurrency": "USD",</strong>
  ...
}</pre></devsite-code>

<p>
  Alternatively, the active price can be specified using the <code>priceSpecification</code>
  property.
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  <strong>"priceSpecification": {
    "@type": "UnitPriceSpecification",
    "price": 10.00,
    "priceCurrency": "USD"
  },</strong>
  ...
}</pre></devsite-code>

<aside>
      If you use both the <code>offers.price</code> and <code>offers.priceSpecification</code>
      properties to encode an active price, Google will use the price provided through
      the <code>offers.price</code> property and ignore the <code>offers.priceSpecification</code>
      property.
    </aside>

<h3 id="sale-pricing-example">Sale pricing</h3>

<p>
  The following example shows a product with a sale price. The current, active price automatically
  becomes a sale price when you provide a second price with the original, strikethrough price and
  mark it with a <a href="https://developers.google.com#pricetype"><code>priceType</code></a> property of
  value <code>https://schema.org/StrikethroughPrice</code>. Don't mark the active price with
  a <code>priceType</code> property.
</p>

<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Product",
  "name": "Nice trinket",
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/trinket_offer",
    <strong>"price": 10.00,
    "priceCurrency": "GBP",
    "priceSpecification": {
      "@type": "UnitPriceSpecification",
      "priceType": "https://schema.org/StrikethroughPrice",
      "price": 15.00,
      "priceCurrency": "GBP"
    }</strong>
  }
}</pre></devsite-code>

<p>
  Alternatively, you can use two <code>UnitPriceSpecification</code> objects to specify the sale
  price and the strikethrough price:
</p>

<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Product",
  "name": "Nice trinket",
  "offers": {
    "@type": "Offer",
    <strong>"priceSpecification": [
      {
        "@type": "UnitPriceSpecification",
        "price": 10.00,
        "priceCurrency": "GBP"
      },
      {
        "@type": "UnitPriceSpecification",
        "priceType": "https://schema.org/StrikethroughPrice",
        "price": 15.00,
        "priceCurrency": "GBP"
      }
    ]</strong>
  }
}</pre></devsite-code>

<h3 id="member-price-example">Member prices</h3>

<p>
  Here are four examples of encoding a member price. In the first example, the active price is
  specified with the <code>price</code> property at the offer level, and the member price is given
  in a price specification marked with
  the <a href="https://developers.google.com#validForMemberTier"><code>validForMemberTier</code></a> property:
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  "url": "https://www.example.com/trinket_offer",
  "price": 10.00,
  "priceCurrency": "GBP",
  <strong>"priceSpecification": {
    "@type": "UnitPriceSpecification",
    "price": 8.00,
    "priceCurrency": "GBP",
    "validForMemberTier": {
      "@type": "MemberProgramTier",
      "@id": "https://www.example.com/com/members#tier_gold"
    }
  }</strong>
}</pre></devsite-code>

<p>
  The second example shows both the active price and the member price encoded with price
  specifications:
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  "url": "https://www.example.com/trinket_offer",
  <strong>"priceSpecification": [
    {
      "@type": "UnitPriceSpecification",
      "price": 10.00,
      "priceCurrency": "GBP"
    },
    {
      "@type": "UnitPriceSpecification",
      "price": 8.00,
      "priceCurrency": "GBP",
      "validForMemberTier": {
        "@type": "MemberProgramTier",
        "@id": "https://www.example.com/com/members#tier_gold"
      }
    }
  ]</strong>
}</pre></devsite-code>

<p>
  The third example demonstrates how to encode a sale price, a strikethrough price, and member
  prices for several loyalty program tiers in a single offer:
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  "url": "https://www.example.com/trinket_offer",
  <strong>"priceSpecification": [
    {
      "@type": "UnitPriceSpecification",
      "price": 9.00,
      "priceCurrency": "GBP"
    },
    {
      "@type": "UnitPriceSpecification",
      "priceType": "https://schema.org/StrikethroughPrice",
      "price": 10.00,
      "priceCurrency": "GBP"
    },
    {
      "@type": "UnitPriceSpecification",
      "price": 8.00,
      "priceCurrency": "GBP",
      "validForMemberTier": {
        "@type": "MemberProgramTier",
        "@id": "https://www.example.com/com/members#tier_silver"
      }
    },
    {
      "@type": "UnitPriceSpecification",
      "price": 7.00,
      "priceCurrency": "GBP",
      "validForMemberTier": [
        {
          "@type": "MemberProgramTier",
          "@id": "https://www.example.com/com/members#tier_gold"
        },
        {
          "@type": "MemberProgramTier",
          "@id": "https://www.example.com/com/members#tier_platinum"
        }
      ]
    }
  ]</strong>
}</pre></devsite-code>

<p>
  The active price could also be encoded at the offer level, as shown in the first example.
</p>

<p>
  In the fourth example, the member price specification shows membership points instead of a member
  price:
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  "url": "https://www.example.com/trinket_offer",
  "price": 10.00,
  "priceCurrency": "GBP",
  <strong>"priceSpecification": {
    "@type": "UnitPriceSpecification",
    "membershipPointsEarned": 20,
    "validForMemberTier": {
      "@type": "MemberProgramTier",
      "@id": "https://www.example.com/com/members#tier_gold"
    }
  }</strong>
}</pre></devsite-code>

<h3 id="unit-pricing-example">Pricing with unit pricing measures</h3>

<p>
  Here is an example of how to specify a price for 200 ml of a product that is customarily sold in
  multiples of 100 ml. For example, if you were selling a 200 ml bottle of perfume, you could show customers how
  much your perfume costs per 100 ml. The following example shows that the perfume costs €100 per
  100 ml, which means a 200 ml bottle of perfume would cost €200. This form of pricing is
  particularly important in the EU, New Zealand, and Australia for products sold by volume, length, or weight.
</p>

<p>
  When the <a href="https://support.google.com/merchants/answer/6324455">unit pricing measure</a>
  and <a href="https://support.google.com/merchants/answer/6324490">unit pricing base measure</a>
  are present, specify the active price inside
  a <code>UnitPriceSpecification</code> and use the
  <a href="https://developers.google.com#referenceQuantity"><code>referenceQuantity</code></a> property to provide the unit
  pricing.
</p>

<devsite-code><pre>"offers": {
  "@type": "Offer",
  "url": "https://www.example.com/perfume_offer",
  "priceSpecification": {
    "@type": "UnitPriceSpecification",
    "price": 200.00,
    "priceCurrency": "EUR",
    <strong>"referenceQuantity": {
      "@type": "QuantitativeValue",
      "value": "200",
      "unitCode": "ML",
      "valueReference": {
        "@type": "QuantitativeValue",
        "value": "100",
        "unitCode": "ML"
      }
    }</strong>
  }
}</pre></devsite-code>

<h3 id="product-with-shipping-example">Shipping details</h3>

<p>Here's an example of a product page with shipping details. This example would
  result in a shipping rate of $3.49 for all users that live in
  the US. For more examples, review the
  <a href="https://developers.google.com#shipping">Shipping</a> section.</p>

<div>
<section>
<h4 id="json-ld_1">JSON-LD</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Nice trinket&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "sku": "trinket-12345",
      "gtin14": "00012345600012",
      "image": [
        "https://example.com/photos/16x9/trinket.jpg",
        "https://example.com/photos/4x3/trinket.jpg",
        "https://example.com/photos/1x1/trinket.jpg"
      ],
      "name": "Nice trinket",
      "description": "Trinket with clean lines",
      "brand": {
        "@type": "Brand",
        "name": "MyBrand"
      },
      "offers": {
        "@type": "Offer",
        "url": "https://www.example.com/trinket_offer",
        "itemCondition": "https://schema.org/NewCondition",
        "availability": "https://schema.org/InStock",
        "price": 39.99,
        "priceCurrency": "USD",
        "priceValidUntil": "2024-11-20",
        "shippingDetails": {
          "@type": "OfferShippingDetails",
          "shippingRate": {
            "@type": "MonetaryAmount",
            "value": 3.49,
            "currency": "USD"
          },
          "shippingDestination": {
            "@type": "DefinedRegion",
            "addressCountry": "US"
          },
          "deliveryTime": {
            "@type": "ShippingDeliveryTime",
            "handlingTime": {
              "@type": "QuantitativeValue",
              "minValue": 0,
              "maxValue": 1,
              "unitCode": "DAY"
            },
            "transitTime": {
              "@type": "QuantitativeValue",
              "minValue": 1,
              "maxValue": 5,
              "unitCode": "DAY"
            }
          }
        }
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
    &lt;title&gt;Nice trinket&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "sku": "trinket-12345",
      "gtin14": "00012345600012",
      "image": [
        "https://example.com/photos/16x9/trinket.jpg",
        "https://example.com/photos/4x3/trinket.jpg",
        "https://example.com/photos/1x1/trinket.jpg"
      ],
      "name": "Nice trinket",
      "description": "Trinket with clean lines",
      "brand": {
        "@type": "Brand",
        "name": "MyBrand"
      },
      "offers": {
        "@type": "Offer",
        "url": "https://www.example.com/trinket_offer",
        "itemCondition": "https://schema.org/NewCondition",
        "availability": "https://schema.org/InStock",
        "price": 39.99,
        "priceCurrency": "USD",
        "priceValidUntil": "2024-11-20",
        "shippingDetails": {
          "@type": "OfferShippingDetails",
          "shippingRate": {
            "@type": "MonetaryAmount",
            "value": 3.49,
            "currency": "USD"
          },
          "shippingDestination": {
            "@type": "DefinedRegion",
            "addressCountry": "US"
          },
          "deliveryTime": {
            "@type": "ShippingDeliveryTime",
            "handlingTime": {
              "@type": "QuantitativeValue",
              "minValue": 0,
              "maxValue": 1,
              "unitCode": "DAY"
            },
            "transitTime": {
              "@type": "QuantitativeValue",
              "minValue": 1,
              "maxValue": 5,
              "unitCode": "DAY"
            }
          }
        }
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
    &lt;title&gt;Nice trinket&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div property="schema:sku" content="trinket-12345"&gt;&lt;/div&gt;
      &lt;div property="schema:gtin14" content="00012345600012"&gt;&lt;/div&gt;
      &lt;div property="schema:name" content="Nice trinket"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/16x9/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/4x3/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/1x1/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:description" content="Trinket with clean lines"&gt;&lt;/div&gt;
      &lt;div rel="schema:brand"&gt;
        &lt;div typeof="schema:Brand"&gt;
          &lt;div property="schema:name" content="MyBrand"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:offers"&gt;
        &lt;div typeof="schema:Offer"&gt;
          &lt;div rel="schema:url" resource="https://example.com/trinket_offer"&gt;&lt;/div&gt;
          &lt;div property="schema:itemCondition" content="https://schema.org/NewCondition"&gt;&lt;/div&gt;
          &lt;div property="schema:availability" content="https://schema.org/InStock"&gt;&lt;/div&gt;
          &lt;div property="schema:price" content="39.99"&gt;&lt;/div&gt;
          &lt;div property="schema:priceCurrency" content="USD"&gt;&lt;/div&gt;
          &lt;div property="schema:priceValidUntil" datatype="xsd:date" content="2024-11-20"&gt;&lt;/div&gt;
          &lt;div rel="schema:shippingDetails"&gt;
            &lt;div typeof="schema:OfferShippingDetails"&gt;
              &lt;div rel="schema:shippingRate"&gt;
                &lt;div typeof="schema:MonetaryAmount"&gt;
                  &lt;div property="schema:value" content="3.49"&gt;&lt;/div&gt;
                  &lt;div property="schema:currency" content="USD"&gt;&lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
              &lt;div rel="schema:shippingDestination"&gt;
                &lt;div typeof="schema:DefinedRegion"&gt;
                  &lt;div property="schema:addressCountry" content="US"&gt;&lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
              &lt;div rel="schema:deliveryTime"&gt;
                &lt;div typeof="schema:ShippingDeliveryTime"&gt;
                  &lt;div rel="schema:handlingTime"&gt;
                    &lt;div typeof="schema:QuantitativeValue"&gt;
                      &lt;div property="schema:minValue" content="0"&gt;&lt;/div&gt;
                      &lt;div property="schema:maxValue" content="1"&gt;&lt;/div&gt;
                      &lt;div property="schema:unitCode" content="DAY"&gt;&lt;/div&gt;
                    &lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div rel="schema:transitTime"&gt;
                    &lt;div typeof="schema:QuantitativeValue"&gt;
                      &lt;div property="schema:minValue" content="1"&gt;&lt;/div&gt;
                      &lt;div property="schema:maxValue" content="5"&gt;&lt;/div&gt;
                      &lt;div property="schema:unitCode" content="DAY"&gt;&lt;/div&gt;
                    &lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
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
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Nice trinket&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;div typeof="schema:Product"&gt;
      &lt;div property="schema:sku" content="trinket-12345"&gt;&lt;/div&gt;
      &lt;div property="schema:gtin14" content="00012345600012"&gt;&lt;/div&gt;
      &lt;div property="schema:name" content="Nice trinket"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/16x9/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/4x3/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div rel="schema:image" resource="https://example.com/photos/1x1/trinket.jpg"&gt;&lt;/div&gt;
      &lt;div property="schema:description" content="Trinket with clean lines"&gt;&lt;/div&gt;
      &lt;div rel="schema:brand"&gt;
        &lt;div typeof="schema:Brand"&gt;
          &lt;div property="schema:name" content="MyBrand"&gt;&lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;div rel="schema:offers"&gt;
        &lt;div typeof="schema:Offer"&gt;
          &lt;div rel="schema:url" resource="https://example.com/trinket_offer"&gt;&lt;/div&gt;
          &lt;div property="schema:itemCondition" content="https://schema.org/NewCondition"&gt;&lt;/div&gt;
          &lt;div property="schema:availability" content="https://schema.org/InStock"&gt;&lt;/div&gt;
          &lt;div property="schema:price" content="39.99"&gt;&lt;/div&gt;
          &lt;div property="schema:priceCurrency" content="USD"&gt;&lt;/div&gt;
          &lt;div property="schema:priceValidUntil" datatype="xsd:date" content="2024-11-20"&gt;&lt;/div&gt;
          &lt;div rel="schema:shippingDetails"&gt;
            &lt;div typeof="schema:OfferShippingDetails"&gt;
              &lt;div rel="schema:shippingRate"&gt;
                &lt;div typeof="schema:MonetaryAmount"&gt;
                  &lt;div property="schema:value" content="3.49"&gt;&lt;/div&gt;
                  &lt;div property="schema:currency" content="USD"&gt;&lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
              &lt;div rel="schema:shippingDestination"&gt;
                &lt;div typeof="schema:DefinedRegion"&gt;
                  &lt;div property="schema:addressCountry" content="US"&gt;&lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
              &lt;div rel="schema:deliveryTime"&gt;
                &lt;div typeof="schema:ShippingDeliveryTime"&gt;
                  &lt;div rel="schema:handlingTime"&gt;
                    &lt;div typeof="schema:QuantitativeValue"&gt;
                      &lt;div property="schema:minValue" content="0"&gt;&lt;/div&gt;
                      &lt;div property="schema:maxValue" content="1"&gt;&lt;/div&gt;
                      &lt;div property="schema:unitCode" content="DAY"&gt;&lt;/div&gt;
                    &lt;/div&gt;
                  &lt;/div&gt;
                  &lt;div rel="schema:transitTime"&gt;
                    &lt;div typeof="schema:QuantitativeValue"&gt;
                      &lt;div property="schema:minValue" content="1"&gt;&lt;/div&gt;
                      &lt;div property="schema:maxValue" content="5"&gt;&lt;/div&gt;
                      &lt;div property="schema:unitCode" content="DAY"&gt;&lt;/div&gt;
                    &lt;/div&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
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
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata_1">Microdata</h4>
<form><input/><textarea> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Nice trinket&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="sku" content="trinket-12345" /&gt;
      &lt;meta itemprop="gtin14" content="00012345600012" /&gt;
      &lt;meta itemprop="name" content="Nice trinket" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/16x9/trinket.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/4x3/trinket.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/1x1/trinket.jpg" /&gt;
      &lt;meta itemprop="description" content="Trinket with clean lines" /&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="MyBrand" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/Offer" itemscope&gt;
        &lt;link itemprop="url" href="https://www.example.com/trinket_offer" /&gt;
        &lt;meta itemprop="itemCondition" content="https://schema.org/NewCondition" /&gt;
        &lt;meta itemprop="availability" content="https://schema.org/InStock" /&gt;
        &lt;meta itemprop="price" content="39.99" /&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
        &lt;meta itemprop="priceValidUntil" content="2024-11-20" /&gt;
        &lt;div itemprop="shippingDetails" itemtype="https://schema.org/OfferShippingDetails" itemscope&gt;
          &lt;div itemprop="shippingRate" itemtype="https://schema.org/MonetaryAmount" itemscope&gt;
            &lt;meta itemprop="value" content="3.49" /&gt;
            &lt;meta itemprop="currency" content="USD" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="shippingDestination" itemtype="https://schema.org/DefinedRegion" itemscope&gt;
            &lt;meta itemprop="addressCountry" content="US" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="deliveryTime" itemtype="https://schema.org/ShippingDeliveryTime" itemscope&gt;
            &lt;div itemprop="handlingTime" itemtype="https://schema.org/QuantitativeValue" itemscope&gt;
              &lt;meta itemprop="minValue" content="0" /&gt;
              &lt;meta itemprop="maxValue" content="1" /&gt;
              &lt;meta itemprop="unitCode" content="DAY" /&gt;
            &lt;/div&gt;
            &lt;div itemprop="transitTime" itemtype="https://schema.org/QuantitativeValue" itemscope&gt;
              &lt;meta itemprop="minValue" content="1" /&gt;
              &lt;meta itemprop="maxValue" content="5" /&gt;
              &lt;meta itemprop="unitCode" content="DAY" /&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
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
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre> &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Nice trinket&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div&gt;
    &lt;div itemtype="https://schema.org/Product" itemscope&gt;
      &lt;meta itemprop="sku" content="trinket-12345" /&gt;
      &lt;meta itemprop="gtin14" content="00012345600012" /&gt;
      &lt;meta itemprop="name" content="Nice trinket" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/16x9/trinket.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/4x3/trinket.jpg" /&gt;
      &lt;link itemprop="image" href="https://example.com/photos/1x1/trinket.jpg" /&gt;
      &lt;meta itemprop="description" content="Trinket with clean lines" /&gt;
      &lt;div itemprop="brand" itemtype="https://schema.org/Brand" itemscope&gt;
        &lt;meta itemprop="name" content="MyBrand" /&gt;
      &lt;/div&gt;
      &lt;div itemprop="offers" itemtype="https://schema.org/Offer" itemscope&gt;
        &lt;link itemprop="url" href="https://www.example.com/trinket_offer" /&gt;
        &lt;meta itemprop="itemCondition" content="https://schema.org/NewCondition" /&gt;
        &lt;meta itemprop="availability" content="https://schema.org/InStock" /&gt;
        &lt;meta itemprop="price" content="39.99" /&gt;
        &lt;meta itemprop="priceCurrency" content="USD" /&gt;
        &lt;meta itemprop="priceValidUntil" content="2024-11-20" /&gt;
        &lt;div itemprop="shippingDetails" itemtype="https://schema.org/OfferShippingDetails" itemscope&gt;
          &lt;div itemprop="shippingRate" itemtype="https://schema.org/MonetaryAmount" itemscope&gt;
            &lt;meta itemprop="value" content="3.49" /&gt;
            &lt;meta itemprop="currency" content="USD" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="shippingDestination" itemtype="https://schema.org/DefinedRegion" itemscope&gt;
            &lt;meta itemprop="addressCountry" content="US" /&gt;
          &lt;/div&gt;
          &lt;div itemprop="deliveryTime" itemtype="https://schema.org/ShippingDeliveryTime" itemscope&gt;
            &lt;div itemprop="handlingTime" itemtype="https://schema.org/QuantitativeValue" itemscope&gt;
              &lt;meta itemprop="minValue" content="0" /&gt;
              &lt;meta itemprop="maxValue" content="1" /&gt;
              &lt;meta itemprop="unitCode" content="DAY" /&gt;
            &lt;/div&gt;
            &lt;div itemprop="transitTime" itemtype="https://schema.org/QuantitativeValue" itemscope&gt;
              &lt;meta itemprop="minValue" content="1" /&gt;
              &lt;meta itemprop="maxValue" content="5" /&gt;
              &lt;meta itemprop="unitCode" content="DAY" /&gt;
            &lt;/div&gt;
          &lt;/div&gt;
        &lt;/div&gt;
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
      &lt;div itemprop="aggregateRating" itemtype="https://schema.org/AggregateRating" itemscope&gt;
        &lt;meta itemprop="reviewCount" content="89" /&gt;
        &lt;meta itemprop="ratingValue" content="4.4" /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="free-shipping-example">Free shipping</h3>

<p>Here's an example of providing free shipping to buyers in the US state of New York.</p>

<devsite-code><pre>"shippingDetails": {
  "@type": "OfferShippingDetails",
  "shippingRate": {
    "@type": "MonetaryAmount",
    "value": "0",
    "currency": "USD"
  },
  "shippingDestination": [
    {
      "@type": "DefinedRegion",
      "addressCountry": "US",
      "addressRegion": ["NY"]
    }
  ]
}</pre></devsite-code>

<h3 id="product-with-returns-example">Return details</h3>

<p>Here is an example of a product page with return details. The markup matches a return policy
  that requires products sold in Switzerland to be returned by mail within 60 days and charges a return fee
  of 3.49 Swiss Francs.</p>

<aside>
<p>
      If you have a standard return policy that applies to most or all of your products, we recommend nesting
      the <code>MerchantReturnPolicy</code> markup under the <code>Organization</code>
      type, as documented under <a href="https://developers.google.com/search/docs/appearance/structured-data/return-policy">merchant return policies</a>.
      Product-level return policies should only be used to override a standard merchant-level return policy or when there is no
      standard return policy as product-level return policies support only a subset of the properties available for merchant-level return policies.
    </p>
</aside>

<devsite-code><pre>    {
      "@context": "https://schema.org/",
      "@type": "Product",
      "sku": "trinket-12345",
      "gtin14": "00012345600012",
      "image": [
        "https://example.com/photos/16x9/trinket.jpg",
        "https://example.com/photos/4x3/trinket.jpg",
        "https://example.com/photos/1x1/trinket.jpg"
      ],
      "name": "Nice trinket",
      "description": "Trinket with clean lines",
      "brand": {
        "@type": "Brand",
        "name": "MyBrand"
      },
      "offers": {
        "@type": "Offer",
        "url": "https://www.example.com/trinket_offer",
        "itemCondition": "https://schema.org/NewCondition",
        "availability": "https://schema.org/InStock",
        "priceSpecification": {
          "@type": "PriceSpecification",
          "price": 39.99,
          "priceCurrency": "CHF"
        },
        <strong>"hasMerchantReturnPolicy": {
          "@type": "MerchantReturnPolicy",
          "applicableCountry": "CH",
          "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
          "merchantReturnDays": 60,
          "returnMethod": "https://schema.org/ReturnByMail",
          "returnFees": "https://schema.org/ReturnShippingFees",
          "returnShippingFeesAmount": {
            "@type": "MonetaryAmount",
            "value": 3.49,
            "currency": "CHF"
          }
        }</strong>
      }
    }
  </pre></devsite-code>

<h3 id="certification-example">Certifications</h3>

<p>The following examples illustrate how to specify certification information using structured data.
  The first example specifies the German CO2 emissions class "D" for a vehicle.</p>

<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Product",
  "sku": "1234-5678",
  "image": "https://www.example.com/vehicle.jpg",
  "name": "Big Car",
  "description": "Passenger vehicle with combustion engine",
  "gtin14": "00012345600012",
  "mpn": "WH1234",
  "brand": {
    "@type": "Brand",
    "name": "ExampleCarBrand"
  },
  <strong>"hasCertification": {
    "@type": "Certification",
    "issuedBy": {
      "@type": "Organization",
      "name": "BMWK"
    },
    "name": "Vehicle_CO2_Class",
    "certificationRating": {
      "@type": "Rating",
      "ratingValue": "D"
    }
  },</strong>
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/vehicle",
    "itemCondition": "https://schema.org/NewCondition",
    "availability": "https://schema.org/InStock",
    "price": 17999.00,
    "priceCurrency": "EUR"
  }
}</pre></devsite-code>

<p>The second example specifies an EPREL energy efficiency label for an LED:</p>

<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Product",
  "sku": "1234-5678",
  "image": "https://www.example.com/led.jpg",
  "name": "LED",
  "description": "Dimmable LED",
  "gtin14": "00012345600012",
  "mpn": "WH1234",
  "brand": {
    "@type": "Brand",
    "name": "ExampleLightingBrand"
  },
  <strong>"hasCertification": {
    "@type": "Certification",
    "issuedBy": {
      "@type": "Organization",
      "name": "European_Commission"
    },
    "name": "EPREL",
    "certificationIdentification": "123456"
  },</strong>
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/led",
    "itemCondition": "https://schema.org/NewCondition",
    "availability": "https://schema.org/InStock",
    "price": 2.30,
    "priceCurrency": "EUR"
  }
}</pre></devsite-code>

<h3 id="3d-model-example">3D model</h3>

<p>This example shows how to link a 3D model to a product with the <code>subjectOf</code> property
  and the <code>3DModel</code> type.</p>

<devsite-code><pre>{
  "@context": "https://schema.org/",
  "@type": "Product",
  "sku": "1234-5678",
  "image": "https://www.example.com/sofa.jpg",
  "name": "Water heater",
  "description": "White 3-Seat Sofa",
  "gtin14": "00012345600012",
  "mpn": "S1234W3",
  "brand": {
    "@type": "Brand",
    "name": "ExampleSofaBrand"
  },
  <strong>"subjectOf": {
    "@type": "3DModel",
    "encoding": {
      "@type": "MediaObject",
      "contentUrl": "https://example.com/sofa.gltf"
    }
  },</strong>
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/whitechaiselongue",
    "itemCondition": "https://schema.org/NewCondition",
    "availability": "https://schema.org/InStock",
    "price": 1299.00,
    "priceCurrency": "USD"
  }
}</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>For your <code>Product</code> markup to be eligible for merchant listing experiences, you must follow these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
<li><a href="https://support.google.com/merchants/answer/12073010">Free listings guidelines</a> (for merchant listing experiences)</li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Only pages where a shopper can purchase a product are eligible for
    merchant listing experiences, not pages with links to other sites that sell the product.
    Google may attempt to verify merchant listing product data before showing the information
    in search results.
  </li>
<li>Product rich results only support pages that focus on a single product (or multiple variants
    of the same product). For example, "shoes in our shop" is not a specific product.
    This includes product variants where <a href="https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites#how-google-understands-urls-for-product-variants">each product variant has a distinct URL</a>.
    We recommend focusing on adding markup to product pages instead of pages that list products or a category of products.
  </li>
<li>For details about how to mark up product variants, refer to <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.</li>
<li>When offering products for sale in multiple currencies, have a distinct URL per currency.
    For example, if a product is available for sale in Canadian and US dollars, use two
    distinct URLs, one per currency.
  </li>
<li><a href="https://schema.org/Car"><code>Car</code></a>
    isn't supported automatically as a subtype of Product. For now, include
    both <a href="https://schema.org/Car"><code>Car</code></a> and
    <a href="https://schema.org/Product"><code>Product</code></a> types if you want to
    attach ratings to it and be eligible for the Search feature. For example in JSON-LD:
    <devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": ["Product", "Car"],
  ...
}
    </pre></devsite-code>
<li>If you're a merchant optimizing for all types of shopping results, we recommend putting
    <code>Product</code> structured data in the initial HTML for best results.</li>
<li><b>For JavaScript-generated <code>Product</code> markup</b>: Be aware that <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">dynamically-generated markup</a>
    can make Shopping crawls less frequent and less reliable, which can be an issue for
    fast-changing content like product availability and price. If you're using JavaScript to
    generate <code>Product</code> markup, make sure your server has enough computing resources to
    handle increased traffic from Google.</li>
</li>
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

<h3 id="product-information">Product information</h3>

<h4 id="product-properties"><code>Product</code></h4>

<p>The full definition of <code>Product</code> is available at
  <a href="https://schema.org/Product">schema.org/Product</a>. When you mark up
  your content for product information, use the following properties of the
  <code>Product</code> type:
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the product.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td>
<p>Repeated <code><a href="https://schema.org/ImageObject">ImageObject</a></code> or
                <code><a href="https://schema.org/URL">URL</a></code></p>
<p>The URL of a product photo. Pictures clearly showing the product (for example, against
                a white background) are preferred.</p>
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
<td><code>offers</code></td>
<td>
<p><code><a href="https://schema.org/Offer">Offer</a></code></p>
<p>A nested <code>Offer</code> to sell the product.</p>
<p>Product snippets accept an <a href="https://developers.google.com#offer-properties"><code>Offer</code></a>
                or <code>AggregateOffer</code>
                but merchant listings require an <a href="https://developers.google.com#offer-properties"><code>Offer</code></a>
                as the merchant has to be the seller of the product in order to be eligible
                for merchant listing experiences.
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
<td><code>aggregateRating</code></td>
<td>
<p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code></p>
<p>A nested <code>aggregateRating</code> of the product. Follow the
                <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet guidelines</a>
                and the list of required and recommended
                <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregated-rating-type-definition"><code>AggregateRating</code> properties</a>.</p>
</td>
</tr>
<tr>
<td><code>audience</code></td>
<td>
<p><code><a href="https://schema.org/PeopleAudience">PeopleAudience</a></code></p>
<p>Optional information about the suggested audience for the product, such as the
                suggested gender and age group. Only the <code>PeopleAudience</code> type is supported.
                See the list of <a href="https://developers.google.com#people-audience-properties"><code>PeopleAudience</code> properties</a>
                supported by Google.</p>
</td>
</tr>
<tr>
<td><code>brand.name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Include the brand of the product in the
                <code><a href="https://schema.org/PeopleAudience">name</a></code>
                property of the
                <code><a href="https://schema.org/Brand">Brand</a></code>
                type if known. Include at most one brand name.</p>
</td>
</tr>
<tr>
<td><code>color</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The color or color combination of the product (for example, "red" or "yellow/sky blue").
                See also the
                <a href="https://support.google.com/merchants/answer/6324487">Color attribute</a>
                in Google Merchant Center Help.</p>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The product description. While the product description is not mandatory, it is strongly recommended to
                provide a description of the product in this property.</p>
</td>
</tr>
<tr>
<td><code>gtin | gtin8 | gtin12 | gtin13 | gtin14 | isbn</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Include all applicable global identifiers; these are described at
                <a href="https://schema.org/Product">schema.org/Product</a>.
                While you can use the generic <code>gtin</code> property for all GTINs, we recommend that you
                use the most specific GTIN that applies to your product, as this is the most accurate
                representation of the product. Make sure the GTIN value is in the numerical form; we don't
                support the URL form for GTINs.</p>
<p><code>isbn</code> is only a valid property on
              <code><a href="https://schema.org/Book">Book</a></code>. For
              best results, use ISBN-13 format. To use <code>Book</code> correctly, co-type with the
              <code>Product</code>. This will let you
              use properties of both types on the node. For example:</p>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": ["Product", "Book"],
  ...
}
              </pre></devsite-code>
</td>
</tr>
<tr>
<td><code>hasAdultConsideration</code></td>
<td><p><code><a href="https://schema.org/AdultOrientedEnumeration">AdultOrientedEnumeration</a></code></p>
<p>Indicates that the product is designated as adult-oriented for example, because it
              contains nudity or sexual content. If you sell products that are considered adult-oriented according to Google's
              <a href="https://support.google.com/merchants/answer/12073010#res">adult-oriented content policy</a>,
              you must use this property to label them as adult-oriented. While these products
              are eligible to be shown in Shopping ads and free listings, they are subject to age- and
              country-based restrictions. Labelling them ensures that Google can apply these
              restrictions and show appropriate and legally compliant content to people shopping online.
              While schema.org defines multiple values for <code>AdultOrientedEnumeration</code>,
              Google Search only supports the value <code>https://schema.org/SexualContentConsideration</code> for this property.</p>
</td>
</tr>
<tr>
<td><code>hasCertification</code></td>
<td><p><code><a href="https://schema.org/Certification">Certification</a></code></p>
<p>Certifications, such as energy efficiency ratings, associated with a product. Up to
              10 certifications can be specified. This property is particularly relevant in
              European countries. See also the list of <a href="https://developers.google.com#certification-properties"><code>Certification</code> properties</a>
              supported by Google.</p>
<aside>
<b>Backwards compatibility</b>: Upon the initial launch of merchant listing, we recommended
                  the <code>hasEnergyConsumptionDetails</code> property. While we continue to support the
                  earlier markup pattern, we recommend using the new <code>hasCertification</code> property
                  instead, if possible, with the required <a href="https://developers.google.com#certification-properties"><code>Certification</code> properties</a>
                  supported by Google. Here's an example that shows the original markup style:
                <devsite-code><pre>"hasEnergyConsumptionDetails": {
  <strong>"@type": "EnergyConsumptionDetails",</strong>
  "hasEnergyEfficiencyCategory": "https://schema.org/EUEnergyEfficiencyCategoryC",
  "energyEfficiencyScaleMin": "https://schema.org/EUEnergyEfficiencyCategoryF",
  "energyEfficiencyScaleMax": "https://schema.org/EUEnergyEfficiencyCategoryA1Plus"
}</pre></devsite-code>
</aside>
</td>
</tr>
<tr>
<td><code>inProductGroupWithID</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The ID of a product group that this product variant belongs to. See also
                <a href="https://support.google.com/merchants/answer/6324507"><code>Item Group Id</code></a>
                in Google Merchant Center Help. Specify at most one value.</p>
                For details on how to add markup for product variants, refer to
              <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.
            </td>
</tr>
<tr>
<td><code>isVariantOf</code></td>
<td>
<p><code><a href="https://schema.org/ProductGroup">ProductGroup</a></code></p>
<p>A product group that this product variant belongs to, if applicable. For details on
                how to add markup for product variants, refer to
                <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.
              </p>
</td>
</tr>
<tr>
<td><code>material</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The material or material combination the product is made from, such as "Leather"
                or "Cotton/Polyester". See also
                <code><a href="https://support.google.com/merchants/answer/6324410">Material</a></code>
                in Google Merchant Center help.</p>
</td>
</tr>
<tr>
<td><code>mpn</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The manufacturer part number. This property uniquely identifies the product
                for a given manufacturer.</p>
</td>
</tr>
<tr>
<td><code>pattern</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The pattern of the product, such as "polka dots" or "striped". See also
                <code><a href="https://support.google.com/merchants/answer/6324483">Pattern</a></code>
                on the Google Merchant Center Product Data Specification page.</p>
</td>
</tr>
<tr>
<td><code>review</code></td>
<td>
<p><code><a href="https://schema.org/Review">Review</a></code></p>
<p>A nested <code>Review</code> of the product. Follow the
                <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
                  guidelines</a> and the list of required and recommended
                <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">review properties</a>.
                See also the list of additional <a href="https://developers.google.com#/search/docs/appearance/structured-data/product-snippet#review-properties"><code>Review</code> properties</a>
                specific to the <code>Product</code> schema.org type.</p>
<p>If you add a review for the product, the reviewer's name must be a valid name for a <code>Person</code> or
                <code>Team</code>.</p>
<p><b>Not recommended</b>: 50% off on Black Friday</p>
<p><b>Recommended</b>: "James Smith" or "CNET Reviewers"</p>
</td>
</tr>
<tr>
<td><code>size</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/SizeSpecification">SizeSpecification</a></code></p>
<p>The size of the product, such as "XL" or "medium". See also <code>size</code> in the
                <a href="https://support.google.com/merchants/answer/7052112">Google Merchant Center Product Data Specification page</a>.
                See the list of <a href="https://developers.google.com#size-specification-properties"><code>SizeSpecification</code> properties</a>
                supported by Google. Specify at most one value.</p>
</td>
</tr>
<tr>
<td><code>sku</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The merchant-specific identifier for the product. Specify at most one value.</p>
<ul>
<li>The <code>sku</code> value must use unicode characters that are valid for interchange.</li>
<li>The <code>sku</code> value must not contain any whitespace characters (as defined by
                  the <a href="https://en.wikipedia.org/wiki/Unicode_character_property#Whitespace">Unicode whitespace property</a>).</li>
<li>We recommend that the <code>sku</code> value only contain ASCII characters.</li>
</ul>
</td>
</tr>
<tr>
<td><code>subjectOf</code></td>
<td>
<p><code><a href="https://schema.org/3DModel">3DModel</a></code></p>
<p>A 3D model for the product, if applicable. See the list of <a href="https://developers.google.com#3d-model-properties"><code>3DModel</code> properties</a> properties supported by Google. Specify at most one <code>3DModel</code> value.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="3d-model-properties"><code>3DModel</code></h4>

<p>
    The full definition of <code>3DModel</code> is available at
    <code><a href="https://schema.org/3DModel">schema.org/3DModel</a></code>.
  </p>

<p>Use the following properties to link to a 3D model. Currently only models in <a href="https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html">glTF</a> format are supported.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>encoding</code></td>
<td>
<p><code><a href="https://schema.org/MediaObject">MediaObject</a></code></p>
<p>The media for the 3D model.</p>
</td>
</tr>
<tr>
<td><code>encoding.contentUrl</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The link to a 3D model definition file in <a href="https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html">glTF</a> format. The file must have a <code>.gltf</code> or <code>.glb</code> suffix.</p>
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
<p>The current, active offer price of a product. Follow the
            <a href="https://schema.org/price">schema.org usage
              guidelines</a>.</p>
<p>
            Here's an example of the <code>price</code> property:
          </p>
<devsite-code><pre>"offers": {
  "@type": "Offer",
  <strong>"price": 39.99,</strong>
  "priceCurrency": "USD"
}
          </pre></devsite-code>
<p>
            Unlike product snippets, merchant listing experiences require a price greater than zero.
          </p>
<p>
            The active price is required but may be nested inside a
            <code>priceSpecification</code> property instead of being provided at the
            <code>Offer</code> level.
          </p>
<aside>
      If you use both the <code>offers.price</code> and <code>offers.priceSpecification</code>
      properties to encode an active price, Google will use the price provided through
      the <code>offers.price</code> property and ignore the <code>offers.priceSpecification</code>
      property.
    </aside>
</td>
</tr>
<tr>
<td><code>priceCurrency</code> or <code>priceSpecification.priceCurrency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency used to describe the product price, in three-letter
            <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.</p>
<p>
<code>priceCurrency</code> is required if <code>price</code> is specified, otherwise
            <code>priceSpecification.priceCurrency</code> is required if
            <code>priceSpecification.price</code> is specified.
          </p>
</td>
</tr>
<tr>
<td><code>priceSpecification</code></td>
<td>
<p><code><a href="https://schema.org/UnitPriceSpecification">UnitPriceSpecification</a></code></p>
<p>The active price can also be specified using <code>price</code>
          and <code>priceCurrency</code> inside a <code>priceSpecification</code> property.</p>
<aside>
      If you use both the <code>offers.price</code> and <code>offers.priceSpecification</code>
      properties to encode an active price, Google will use the price provided through
      the <code>offers.price</code> property and ignore the <code>offers.priceSpecification</code>
      property.
    </aside>
<p>The <code>priceSpecification</code> property allows the specification of complex prices
            by using <code>UnitPriceSpecification</code> objects. See the list of supported
            <a href="https://developers.google.com#unit-price-specification-properties"><code>UnitPriceSpecification</code></a>
            properties and the <a href="https://developers.google.com#pricing-examples">pricing examples</a> of how to mark up
            various kinds of prices.</p>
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
<p>The possible product availability options. The short names without the URL prefix
            are also supported (for example <code>BackOrder</code>).</p>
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
<p>
            Don't specify more than one value.
          </p>
</td>
</tr>
<tr>
<td><code>hasMerchantReturnPolicy</code></td>
<td>
<p><code><a href="https://schema.org/MerchantReturnPolicy">MerchantReturnPolicy</a></code></p>
<p>Nested information about the return policies associated with an <code>Offer</code>.
            Add the <a href="https://developers.google.com#merchant-return-policy-properties">required and recommended
              <code>MerchantReturnPolicy</code> properties</a> for individual offers.</p>
<aside>
            We recommend you provide a global return policy for your business under <code>Organization</code> markup instead,
            as documented under the <a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization documentation</a> and
            the <a href="https://developers.google.com/search/docs/appearance/structured-data/return-policy">Merchant return policy documentation</a>.
            Only if some of your products have specific return policies for which you need to override your
            global return policy, or if you don't provide standard return policy for your business, use
            this property under <code>Offer</code>. Note that the
            properties supported for offer-level return policies are a subset of the properties
            supported for organization-level return policies.
            To unambiguously reference your global return policy (located on a different page) from an <code>Offer</code>,
            using only the <code>@id</code> keyword. For example:
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "Offer",
  "hasMerchantReturnPolicy": {
    "@id": "https://example.com/returns#policy"
  }
}</pre></devsite-code>
</aside>
</td>
</tr>
<tr>
<td><code>itemCondition</code></td>
<td>
<p><code><a href="https://schema.org/OfferItemCondition">OfferItemCondition</a></code></p>
<p>Condition of the item offered for sale. The short names without the URL prefix
            are also supported (for example <code>NewCondition</code>).</p>
<ul>
<li><code>https://schema.org/NewCondition</code>: The item is new.</li>
<li><code>https://schema.org/RefurbishedCondition</code>: The item has been refurbished.</li>
<li><code>https://schema.org/UsedCondition</code>: The item is used (it is not new).</li>
</ul>
<p>
            Don't specify more than one value.
          </p>
</td>
</tr>
<tr>
<td><code>shippingDetails</code></td>
<td>
<p><code><a href="https://schema.org/OfferShippingDetails">OfferShippingDetails</a></code></p>
<p>Nested information about the shipping policy associated with an
            <code>Offer</code>. If you decide to add <code>shippingDetails</code>, add
            the <a href="https://developers.google.com#offer-shipping-details-properties">required and recommended
              <code>OfferShippingDetails</code> properties</a>.</p>
<aside>
            We recommend you provide a global shipping policy for your business under <code>Organization</code> markup instead,
            as documented under the <a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization documentation</a> and
            the <a href="https://developers.google.com/search/docs/appearance/structured-data/shipping-policy">Merchant shipping policy documentation</a>.
            Only if some of your products have specific shipping policies for which you need to override your
            global shipping policy, or if you don't provide a standard shipping policy for your business, use
            this property under <code>Offer</code>. Note that the
            properties supported for offer-level shipping policies are a subset of the properties
            supported for organization-level shipping policies.
            To unambiguously reference your global shipping policy (located on a different page) from an <code>Offer</code>, use only
            the <code>hasShippingService</code> property under the <code>OfferShippingDetails</code> type
            using only the <code>@id</code> keyword. For example:
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "Offer",
  "shippingDetails": {
    "@type": "OfferShippingDetails",
    "hasShippingService": {
      "@id": "https://example.com/shipping#policy"
    }
  }
}</pre></devsite-code>
</aside>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A URL of the product web page from which a shopper can purchase the product.
            This URL may be the preferred URL for the current page with all variant options
            appropriately selected. The URL can be omitted. Don't provide multiple URLs.</p>
<p>For details on how to add markup for product variants, refer to
            <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data documentation</a>.
          </p>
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
<tr>
<td><code>priceCurrency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency used to describe the product price, in three-letter
                <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.
                See also the <code>priceCurrency</code> property of <code>Offer</code>.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>membershipPointsEarned</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<aside><b>Beta</b>: This property is in beta, and you may not see an
                effect in Google Search right away.</aside>
<p>The (whole) number of points that members of a particular loyalty program earn with
              this purchase. Use this property only together with <code>validForMemberTier</code>.
              See the fourth example in <a href="https://developers.google.com#member-price-example">member price examples</a>
              and the article <a href="https://support.google.com/merchants/answer/12922446">Loyalty program</a> in Google Merchant Center Help.</p>
              Refer to
              <a href="https://developers.google.com/search/docs/appearance/structured-data/loyalty-program">loyalty program markup</a> for
                information on how to define member programs and tiers for your organization.
            </td>
</tr>
<tr>
<td><code>priceType</code></td>
<td>
<p>
<code><a href="https://schema.org/PriceTypeEnumeration">PriceTypeEnumeration</a></code>
</p>
<p>
                The presence of this property marks the full, original listing price of a product,
                if applicable. Only use this property if you want Google to show sale pricing for
                your product. You must set the <code>priceType</code> to
                the <code>https://schema.org/StrikethroughPrice</code> value (no other values are
                supported).
              </p>
<p>
                If you use the <code>priceType</code> property to designate a list price,
                you must also provide a current sale price with the <a href="https://developers.google.com#price"><code>price</code></a> or
                <a href="https://developers.google.com#pricespecification"><code>priceSpecification</code></a> property on
                the <code>Offer</code> object. Don't mark the current sale price with
                the <code>priceType</code> property. See the <a href="https://developers.google.com#sale-pricing-example">sale
                price examples</a>.
              </p>
</td>
</tr>
<tr>
<td><code>referenceQuantity</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code>
              (for unit pricing)</p>
<p>The quantity of the product offered for the given price. See the
              example <a href="https://developers.google.com#unit-pricing-example">Pricing with unit pricing measures</a> and the
              article <a href="https://support.google.com/merchants/answer/6324455">Unit pricing measure</a> in Google Merchant Center Help for a
              detailed discussion of unit pricing.</p>
</td>
</tr>
<tr>
<td><code>validForMemberTier</code></td>
<td>
<p>
<code><a href="https://schema.org/MemberProgramTier">MemberProgramTier</a></code>
</p>
<p>
                The presence of this property indicates that this price is valid for members of a
                particular loyalty program. You can specify multiple member tiers if
                the price is the same for them and multiple price specifications with this property
                if the price is different for different member tiers.
              </p>
<p>
                If you use the <code>validForMemberTier</code> property to designate a member price,
                you must also provide a current regular price with
                the <a href="https://developers.google.com#price"><code>price</code></a> or
                <a href="https://developers.google.com#pricespecification"><code>priceSpecification</code></a> property on
                the <code>Offer</code> object. See the <a href="https://developers.google.com#member-price-example">member price
                examples</a>.
              </p>
<p>
                  The loyalty programs and tiers that you offer for your business should either be
                  defined in your Merchant Center account or using the <code>MemberProgram</code> structured
                  data type nested under <code>Organization</code> structured data on a separate page
                  that defines your Organization's administrative details and policies. See
                  <a href="https://developers.google.com/search/docs/appearance/structured-data/loyalty-program">loyalty program markup</a> for
                  information on how to define the member programs and tiers for your organization.
              </p>
<p>Here's an example of the <code>validForMemberTier</code> property referencing a member
                program and tier defined in Merchant Center:
              </p>
<devsite-code><pre>"validForMemberTier": {
  "@type": "MemberProgramTier",
  "name": "silver",
  "isTierOf": {
    "@type": "MemberProgram",
    "name": "member-plus"
  }
}</pre></devsite-code>
<p>Here's an example of the <code>validForMemberTier</code> property referencing
              <code>MemberProgramTier</code> structured data nested under
              <code>MemberProgram</code> structured data, which is in turn nested under a <code>Organization</code> structured
              data type on a separate page. The <code>MemberProgramTier</code> instance is
              identified by the <code>@id</code> property specifying the unique resource identifier (URI) of its definition:
              <code>https://www.example.com/com/member-plus#tier_silver</code>:
            </p>
<devsite-code><pre>"validForMemberTier": {
  "@type": "MemberProgramTier",
  "@id": "https://www.example.com/com/member-plus#tier_silver"
}</pre></devsite-code>
<aside>
              This property is still in Beta. Off-page <code>MemberProgramTier</code>
              structured data might not show up in Google Search right away.
            </aside>
</td>
</tr>
</tbody>
</table>

<p>
        If both <code>priceType</code> and <code>validForMemberTier</code> are used, the price
        specification is ignored.
      </p>

<h4 id="unit-pricing-quantitative-value-properties"><code>QuantitativeValue</code> (for unit pricing)</h4>

<p>
        This section talks about using <code>QuantitativeValue</code> for
        the <code>referenceQuantity</code> property of a unit pricing specification.
        (<code>QuantitativeValue</code> is also used for shipping durations, but with different
        rules.) The full definition of <code>QuantitativeValue</code> is available at
        <code><a href="https://schema.org/QuantitativeValue">schema.org/QuantitativeValue</a></code>.
      </p>

<p>
<code>QuantitativeValue</code> can be used for pricing that is based on a unit measure, such
        as buying flooring per square meter, or liquids per half gallon. See the example
        <a href="https://developers.google.com#unit-pricing-example">Pricing with unit pricing measures</a> and the article
        <a href="https://support.google.com/merchants/answer/6324455">Unit pricing measure</a>
        in Google Merchant Center Help for a detailed discussion on unit
        pricing.
      </p>

<p>
        Use the following properties to capture unit pricing details.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>unitCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>
                The unit of measurement. Either the UN/CEFACT codes or their human-readable
                equivalents as listed in Google Merchant Center Help
                <a href="https://support.google.com/merchants/answer/6324455">Unit pricing measure</a>
                are supported (except <code>sheet</code> and <code>item</code>; these two codes are
                only supported by Merchant Center feeds).
              </p>
</td>
</tr>
<tr>
<td><code>value</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The numeric value of the unit sold.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>valueReference</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code></p>
<p>The base quantity in which the product is priced.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="size-specification-properties"><code>SizeSpecification</code></h4>

<p>
    The <code>SizeSpecification</code> type is used to indicate the size of a product.
    The full definition of the type is available at
    <code><a href="https://schema.org/SizeSpecification">schema.org/SizeSpecification</a></code>.
  </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A human readable name for the size, such as "XL". See the
                <a href="https://support.google.com/merchants/answer/6324492">size attribute</a>
                in Google Merchant Center Help for more details.</p>
</td>
</tr>
<tr>
<td><code>sizeGroup</code></td>
<td>
<p><code><a href="https://schema.org/WearableSizeGroupEnumeration">WearableSizeGroupEnumeration</a></code> or <code><a href="https://schema.org/Text">Text</a></code></p>
<p>The suggested size group for the product, if applicable. The interpretation of
                the group is defined by the <code>sizeGroup</code> property.
                At most two size groups can be provided. Supported values are:</p>
<ul>
<li><code>https://schema.org/WearableSizeGroupRegular</code>: The item size is "regular".</li>
<li><code>https://schema.org/WearableSizeGroupPetite</code>: The item size is "petite".</li>
<li><code>https://schema.org/WearableSizeGroupPlus</code>: The item size is "plus".</li>
<li><code>https://schema.org/WearableSizeGroupTall</code>: The item size is "tall".</li>
<li><code>https://schema.org/WearableSizeGroupBig</code>: The item size is "big".</li>
<li><code>https://schema.org/WearableSizeGroupMaternity</code>: The item size is "maternity".</li>
</ul>
<p>The short names without the URL prefix are also supported (for example, <code>WearableSizeGroupRegular</code>).</p>
<p>See also <a href="https://support.google.com/merchants/answer/6324497"><code>size_type</code></a>
                in Google Merchant Center Help and
                <a href="https://support.google.com/merchants/answer/6386198">Supported structured data types and values</a>
                in Google Merchant Center Help for more information about supported size systems.
                Google understands the text values for <code>size_type</code> as well
                (<code>regular</code>, <code>petite</code>, <code>plus</code>, <code>tall</code>,
                <code>big</code>, and <code>maternity</code>), but other search engines may not,
                so it is recommended to use the standard <code>schema.org</code> enumeration values.</p>
</td>
</tr>
<tr>
<td><code>sizeSystem</code></td>
<td>
<p><code><a href="https://schema.org/WearableSizeSystemEnumeration">WearableSizeSystemEnumeration</a></code> or <code><a href="https://schema.org/Text">Text</a></code></p>
<p>The size system for the product, if applicable. Supported values are:</p>
<ul>
<li><code>https://schema.org/WearableSizeSystemAU</code>: The size system in Australia.</li>
<li><code>https://schema.org/WearableSizeSystemBR</code>: The size system in Brazil.</li>
<li><code>https://schema.org/WearableSizeSystemCN</code>: The size system in China.</li>
<li><code>https://schema.org/WearableSizeSystemDE</code>: The size system in Germany.</li>
<li><code>https://schema.org/WearableSizeSystemEurope</code>: The size system in Europe.</li>
<li><code>https://schema.org/WearableSizeSystemFR</code>: The size system in France.</li>
<li><code>https://schema.org/WearableSizeSystemIT</code>: The size system in Italy.</li>
<li><code>https://schema.org/WearableSizeSystemJP</code>: The size system in Japan.</li>
<li><code>https://schema.org/WearableSizeSystemMX</code>: The size system in Mexico.</li>
<li><code>https://schema.org/WearableSizeSystemUK</code>: The size system in the United Kingdom.</li>
<li><code>https://schema.org/WearableSizeSystemUS</code>: The size system in the United States.</li>
</ul>
<p>The short names without the URL prefix are also supported (for example, <code>WearableSizeSystemAU</code>).</p>
<p>See also <a href="https://support.google.com/merchants/answer/6324502"><code>size_system</code></a>
                in Google Merchant Center Help.
                Google understands the text values for <code>size_system</code> as well
                (for example, <code>UR</code>, <code>BR</code>, <code>CN</code>, <code>DE</code>, <code>EU</code>), but other search engines may not,
                so it is recommended to use the standard <code>schema.org</code> enumeration values.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="people-audience-properties"><code>PeopleAudience</code></h4>

<p>
    The full definition of <code>PeopleAudience</code> is available at
    <code><a href="https://schema.org/PeopleAudience">schema.org/PeopleAudience</a></code>.
  </p>

<p>Use the following properties when indicating the recommended audience for a product.
        See also <a href="https://support.google.com/merchants/answer/6386198">Supported structured data attributes and values</a>
        in Google Merchant Center Help.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>suggestedGender</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/GenderType">GenderType</a></code></p>
<p>The suggested gender the product is suitable for. Must be one of the following values:</p>
<ul>
<li><code>https://schema.org/Male</code></li>
<li><code>https://schema.org/Female</code></li>
<li><code>Unisex</code>: This (case-insensitive) value is not in the schema.org standard and must not have a <code>https://schema.org/</code> prefix.</li>
</ul>
<p>See <a href="https://support.google.com/merchants/answer/6324479"><code>Gender</code></a> in
                Google Merchant Center Help for more details.</p>
<p>Note that Google will complete <code>GenderType</code> values without schema.org prefix,
                therefore raw <code>male</code> and <code>female</code> values are also accepted.</p>
</td>
</tr>
<tr>
<td><code>suggestedMaxAge</code> (or <code>suggestedAge.maxValue</code>)</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The suggested maximum age for the product, in years. Google maps the maximum
                suggested ages for products onto the following fixed set of numerical values:</p>
<ul>
<li><code>0.25</code>: For newborns</li>
<li><code>1.0</code>: For infants</li>
<li><code>5.0</code>: For toddlers</li>
<li><code>13.0</code>: For kids</li>
</ul>
<aside>For adults, you don't need to provide the <code>suggestedMaxAge</code>
                (or <code>suggestedAge.maxValue</code>)
                property.</aside>
</td>
</tr>
<tr>
<td><code>suggestedMinAge</code> (or <code>suggestedAge.minValue</code>)</td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The suggested minimum age for the product, in years. Google maps the minimum suggested ages for
                products onto the following fixed set of numerical values:</p>
<ul>
<li><code>0</code>: For newborns</li>
<li><code>0.25</code>: For infants</li>
<li><code>1.0</code>: For toddlers</li>
<li><code>5.0</code>: For kids</li>
<li><code>13.0</code>: For adults</li>
</ul>
</td>
</tr>
</tbody>
</table>

<h4 id="certification-properties"><code>Certification</code></h4>

<p>The full definition of <code>Certification</code> is available at <code><a href="https://schema.org/Certification">schema.org/Certification</a></code>.</p>

<p>Use the following properties to specify the certification.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>issuedBy</code></td>
<td>
<p><code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The authority or certification body responsible for issuing the certification. Use the property <code>name</code> to specify the organization. At this time, we support the following names:</p>
<ul>
<li><code>EC</code> or <code>European_Commission</code> for energy labels in the EU</li>
<li><code>ADEME</code> for French CO2 emissions classes for vehicles</li>
<li><code>BMWK</code> for German CO2 emissions classes for vehicles</li>
</ul>
</td></tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the certification. At this time, we support the following values:</p>
<ul>
<li><code>EPREL</code>, which represents energy efficiency certifications in the EU European Registry for Energy Labeling (EPREL) database.</li>
<li><code>Vehicle_CO2_Class</code> for the overall CO2 class of a vehicle</li>
<li><code>Vehicle_CO2_Class_Discharged_Battery</code> for the CO2 class of a vehicle with a discharged battery</li>
</ul>
</td>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>certificationIdentification</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The code of the certification. For example, for the EPREL certificate with the link
                <code>https://example.com/product/dishwashers2019/123456</code> the code is
                <code>123456.</code> The code is required for European Energy Labels.</p>
<aside>If you're a merchant serving customers in NO, CH, or the UK and
                you don't have EPREL codes, you can use the <a href="https://developers.google.com#certification-rating"><code>certificationRating</code> property</a>
                instead of the <code>certificationIdentification</code> property.</aside>
</td>
</tr>
<tr>
<td><code>certificationRating</code></td>
<td>
<p><code><a href="https://schema.org/Rating">Rating</a></code></p>
<p>The value of the certification. This property is ignored for certifications that
                have the <code>certificationIdentification</code> property (for example, an EPREL
                code). You can use the <code>certificationRating</code> property to provide the CO2
                Emissions class that's required when listing vehicles in certain countries, or the
                energy efficiency rating when an EPREL code is not available. The following
                properties can be nested in the <code>certificationRating</code> property:</p>
<ul>
<li><code>ratingValue</code></li>
<li><code>bestRating</code></li>
<li><code>worstRating</code></li>
</ul>
<p>The <code>ratingValue</code> property is required when the <code>certificationRating</code>
                property is used. For EU energy efficiency ratings, the <code>bestRating</code> and
                <code>worstRating</code> properties are also required.</p>
<p>Here's an example of the <code>certificationRating</code> property with nested
                properties that specify an EU energy efficiency rating:</p>
<devsite-code><pre>hasCertification": {
  "@type": "Certification",
  "issuedBy": {
    "@type": "Organization",
    "name": "European_Commission"
  }
  "name": "EPREL",
  "url": "https://eprel.ec.europa.eu/screen/product/ovens/53553",
  "certificationIdentification": "53553",
  "certificationRating": {
    "@type": "Rating",
    "ratingValue": "A+",
    "bestRating": "A++",
    "worstRating": "D"
  }
}</pre></devsite-code>
<p>Here's an example of the <code>certificationRating</code> property with nested
                properties that specify a CO2 emissions class:</p>
<devsite-code><pre>"hasCertification": {
  "@type": "Certification",
  "issuedBy": {
    "@type": "Organization",
    "name": "ADEME"
  }
  "name": "Vehicle_CO2_Class",
  "certificationRating": {
    "@type": "Rating",
    "ratingValue": "E",
    "bestRating": "A",
    "worstRating": "G"
  }
}</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<h3 id="shipping">Shipping</h3>

<h4 id="offer-shipping-details-properties"><code>OfferShippingDetails</code></h4>

<p>
<code>OfferShippingDetails</code> enables people to see shipping costs and
        estimated delivery timeframes based on their location and your company's shipping policies.
        To make your products eligible for the shipping details enhancement, add the following
        <code>OfferShippingDetails</code> properties to your product pages in addition to
        <code>Product</code> structured data.
      </p>

<p>
        Sometimes merchants might have multiple options for users to select when shipping a product to
        a destination (for example, Express Overnight, Rushed 2-day, and Standard). You can indicate
        each of these by using multiple <code>shippingDetails</code> properties, each with different
        combinations of the <code>shippingRate</code> and <code>deliveryTime</code> properties.
      </p>

<p>
        While <code>OfferShippingDetails</code> isn't required, the following properties are required if you want your shipping details to be eligible for the shipping details enhancement.
      </p>

<p>
        The full definition of <code>OfferShippingDetails</code> is available at
        <a href="https://schema.org/OfferShippingDetails">schema.org/OfferShippingDetails</a>.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>deliveryTime</code></td>
<td>
<p><code><a href="https://schema.org/ShippingDeliveryTime">ShippingDeliveryTime</a></code></p>
<p>The total delay between the receipt of the order and the goods reaching the final
                customer. The following properties can be nested in the <code>deliveryTime</code>
                property:</p>
<ul>
<li><code>handlingTime</code></li>
<li><code>transitTime</code></li>
</ul>
<p>Don't provide more than one <code>deliveryTime</code>.
                See also the list of <a href="https://developers.google.com#shipping-delivery-time-properties"><code>ShippingDeliveryTime</code> properties</a>
                supported by Google.</p>
</td>
</tr>
<tr>
<td><code>shippingDestination</code></td>
<td>
<p><code><a href="https://schema.org/DefinedRegion">DefinedRegion</a></code></p>
<p>Indicates shipping destinations. Specify the
                <code>shippingDestination.addressCountry</code> information.
                See also the list of <a href="https://developers.google.com#defined-region-properties"><code>DefinedRegion</code> properties</a>
                supported by Google.</p>
</td>
</tr>
<tr>
<td><code>shippingRate</code></td>
<td>
<p><code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code></p>
<p>Information about the cost of shipping to the specified destination.
                At least one of <code>shippingRate.value</code> or <code>shippingRate.maxValue</code>
                must be specified, along with <code>shippingRate.currency</code>.</p>
<p>You can only specify one
                <code>shippingRate</code> per <code>OfferShippingDetails</code>
                property. To indicate multiple rates for your product, specify multiple
                <code>OfferShippingDetail</code> properties.</p>
</td>
</tr>
<tr>
<td><code>shippingRate.currency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency of the shipping cost, in 3-letter
                <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.
                The currency must be the same as the currency of the offer.</p>
</td>
</tr>
<tr>
<td><code>shippingRate.value</code> or <code>shippingRate.maxValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The cost of shipping to the <code>shippingDestination</code>.
                If a string is used to provide the value, don't
                include currency symbols, thousands separators, or spaces.</p>
<p>To specify free shipping, set the value to <code>0</code>.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="defined-region-properties"><code>DefinedRegion</code></h4>

<p>
<code>DefinedRegion</code> is used to create custom areas so that accurate shipping costs
        and transit times can be set across multiple shipping services. This is currently only
        supported for a restricted set of countries, as documented in
        <a href="https://support.google.com/merchants/answer/7410946">Set up regions</a>
        in Google Merchant Center Help.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>addressCountry</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The two-letter country code, in <a href="https://en.wikipedia.org/wiki/ISO_3166-1">ISO 3166-1 alpha-2</a>
                format.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td>Choose either <code>addressRegion</code> or <code>postalCode</code></td>
<td>
<p>Identifies the region for the customer delivery area. If omitted,
                the whole country is the defined region. Multiple regions can be listed,
                but you cannot mix different ways of specifying the regions in one
                <code>DefinedRegion</code> instance.</p>
</td>
</tr>
<tr>
<td><code>addressRegion</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>If you include this property, the region must be a 2- or 3-digit ISO 3166-2
                subdivision code, without country prefix. Currently, Google Search only supports
                the US, Australia, and Japan. Examples: "NY" (for US, state of New York),
                "NSW" (for Australia, state of New South Wales), or "03" (for Japan,
                Iwate prefecture).</p>
<p>Do not provide both a region and postal code information.</p>
</td>
</tr>
<tr>
<td><code>postalCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The postal code. For example, 94043. Currently postal codes are supported for
                Australia, Canada, and the US.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-delivery-time-properties"><code>ShippingDeliveryTime</code></h4>

<p>
<code><a href="https://schema.org/ShippingDeliveryTime">ShippingDeliveryTime</a></code>
        is used to share the total delay between the receipt of an order and the goods reaching
        the final customer.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>handlingTime</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code> (for shipping times)</p>
<p>The typical delay between the receipt of the order and the goods leaving the
                warehouse.</p>
</td>
</tr>
<tr>
<td><code>transitTime</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code> (for shipping times)</p>
<p>The typical delay between when the order has been sent for delivery and when
                the goods reach the final customer.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-quantitative-value-properties"><code>QuantitativeValue</code> (for shipping times)</h4>

<p>
<code>QuantitativeValue</code> is used here to represent shipping times. A minimum and
        maximum number of days must be specified. (<code>QuantitativeValue</code> is also used
        for unity pricing, with different validation rules for properties.)
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>maxValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The maximum number of days. The value must be a non-negative, whole number.</p>
</td>
</tr>
<tr>
<td><code>minValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The minimum number of days. The value must be a non-negative, whole number.</p>
</td>
</tr>
<tr>
<td><code>unitCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The units of the minimum/maximum values. The value must be <code>DAY</code> or <code>d</code>.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="returns">Returns</h3>

<h4 id="merchant-return-policy-properties"><code>MerchantReturnPolicy</code></h4>

<p>Use the following properties to make your merchant listing eligible to show return policy information,
              including return fees and the window of time to return a product. </p>

<aside>
                If you provide both <a href="https://developers.google.com/search/docs/appearance/structured-data/return-policy">organization-level</a>
                and product-level return policy markup, Google defaults to the product-level return policy.
              </aside>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>applicableCountry</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The country code that the return policy applies to, using the two-letter
                        <a href="https://en.wikipedia.org/wiki/ISO_3166-1">ISO 3166-1 alpha-2</a>
                        country code formatting. You can specify up to 50 countries.</p>
</td>
</tr>
<tr>
<td><code>returnPolicyCategory</code></td>
<td>
<p><code><a href="https://schema.org/MerchantReturnEnumeration">MerchantReturnEnumeration</a></code></p>
<p>The type of return policy. Use one of the following values:</p>
<ul>
<li><code>https://schema.org/MerchantReturnFiniteReturnWindow</code>: There's a set number of days to return a product.</li>
<li><code>https://schema.org/MerchantReturnNotPermitted</code>: Returns aren't permitted.</li>
<li><code>https://schema.org/MerchantReturnUnlimitedWindow</code>: There's an unlimited amount of time to return a product.</li>
</ul>
<p>
                        If you use <code>MerchantReturnFiniteReturnWindow</code>, the
                        <a href="https://developers.google.com#merchant-return-days"><code>merchantReturnDays</code></a> property is required.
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
<td><code>merchantReturnDays</code></td>
<td>
<p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of days from the delivery date that a product can be returned. This
                      property is required if you set the <a href="https://developers.google.com#return-policy-category"><code>returnPolicyCategory</code></a> to <code>MerchantReturnFiniteReturnWindow</code>.</p>
</td>
</tr>
<tr>
<td><code>returnFees</code></td>
<td>
<p><code><a href="https://schema.org/ReturnFeesEnumeration">ReturnFeesEnumeration</a></code></p>
<p>The type of return fees. Use one of the following supported values:</p>
<ul>
<li><code>https://schema.org/FreeReturn</code>: There's no charge to the consumer to
                        return the product. If used, don't include the <a href="https://developers.google.com#return-shipping-fees-amount"><code>returnShippingFeesAmount</code></a>
                        property.</li>
<li><code>https://schema.org/ReturnFeesCustomerResponsibility</code>: The consumer
                        needs to handle and pay for the return shipping themselves. If used, don't include
                        the <a href="https://developers.google.com#return-shipping-fees-amount"><code>returnShippingFeesAmount</code></a>
                        property.</li>
<li><code>https://schema.org/ReturnShippingFees</code>: There's a shipping fee
                        charged by the merchant to the consumer to return the product. Specify the
                        (non-zero) shipping fee using the
                        <a href="https://developers.google.com#return-shipping-fees-amount"><code>returnShippingFeesAmount</code></a> property.</li>
</ul>
</td>
</tr>
<tr>
<td><code>returnMethod</code></td>
<td>
<p><code><a href="https://schema.org/ReturnMethodEnumeration">ReturnMethodEnumeration</a></code></p>
<p>The type of return method offered. This is only recommended if you set the
                      <code>returnPolicyCategory</code> to either <code>MerchantReturnFiniteReturnWindow</code>
                       or <code>MerchantReturnUnlimitedWindow</code>. Use one or more of the following values:</p>
<ul>
<li><code>https://schema.org/ReturnAtKiosk</code>: The item can be returned at a kiosk.</li>
<li><code>https://schema.org/ReturnByMail</code>: The item can be returned by mail.</li>
<li><code>https://schema.org/ReturnInStore</code>: The item can be returned in a store.</li>
</ul>
</td>
</tr>
<tr>
<td><code>returnShippingFeesAmount</code></td>
<td>
<p><code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code></p>
<p>The cost of shipping for returning a product. This property is only required if there's a
                       non-zero shipping fee to be paid by the consumer to the merchant to return a product, in which case <a href="https://developers.google.com#return-fees"><code>returnFees</code></a> must be set to <code>https://schema.org/ReturnShippingFees</code>.
                       If the return is free, <a href="https://developers.google.com#return-fees"><code>returnFees</code></a> must be set to <code>https://schema.org/FreeReturn</code>.
                       If the consumer needs to handle, and pay for, the return shipping cost, <a href="https://developers.google.com#return-fees"><code>returnFees</code></a> must be set to <code>https://schema.org/ReturnFeesCustomerResponsibility</code>.
                    </p>
</td>
</tr>
</tbody>
</table>

<h2 id="alternative-approach-shipping-settings">Alternative approaches to configuring shipping and
return settings with Google</h2>

<p>
  Retailer shipping and return policies can get complicated and may change frequently. If you're having
  trouble indicating and keeping your shipping and return details up-to-date with markup
  and have a Google Merchant Center account, consider configuring your
  <a href="https://support.google.com/merchants/answer/6069284">shipping settings</a>
  and
  <a href="https://support.google.com/merchants/answer/10220642">return policies</a>
  in Google Merchant Center Help. You can alternatively configure account-level
  <a href="https://support.google.com/webmasters/answer/14907594">shipping and return policies in Search Console</a>,
  which get automatically added to Merchant Center.
</p>

<h3 id="precedence">Combining multiple shipping and return configurations</h3>

<p>
  If you define shipping or return policies in multiple places, Google uses the following order of precedence (from strongest to weakest):
</p>

<ul>
<li>Product-level <a href="https://support.google.com/merchants/answer/188477">feeds submitted in Merchant Center</a></li>
<li><a href="https://developers.google.com/shopping-content/guides/free-listings-return-settings">Settings in the Content API for Shopping</a></li>
<li>Settings in Merchant Center or Search Console</li>
<li>Product-level merchant listing markup</li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization-level markup</a></li>
</ul>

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
