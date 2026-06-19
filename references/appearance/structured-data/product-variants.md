---
source: "https://developers.google.com/search/docs/appearance/structured-data/product-variants"
title: "Product variant structured data ( ProductGroup , Product )"
last_updated: "2026-05-20 UTC"
fetched_at: "2026-06-19"
---

# Product variant structured data ( ProductGroup , Product )

> Source: https://developers.google.com/search/docs/appearance/structured-data/product-variants
> Last updated: 2026-05-20 UTC
> Fetched: 2026-06-19

<img alt="product variants in search results" src="https://developers.google.com/static/search/docs/images/product-variants.png"/>

<p>
  Many types of products such as apparel, shoes, furniture, electronic devices, and luggage are sold
  in different variations (for example various sizes, colors, materials, or patterns). To help Google
  better understand which products are variations of the same parent product, use the <code>ProductGroup</code> class with
  associated properties <code>variesBy</code>, <code>hasVariant</code>, and <code>productGroupID</code>
  to group such variants together, in addition to <a href="https://developers.google.com/search/docs/appearance/structured-data/product"><code>Product</code> structured data</a>.
  Adding this markup also makes your products eligible for display with variant information in
  merchant listing experiences.
</p>

<p>
<code>ProductGroup</code> also lets you specify common product-properties for all variants, such as
  brand and review information, as well as the variant-determining properties, which
  can reduce the duplication of information.
</p>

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
  In general, there are two main design approaches that ecommerce websites use for product variants.
  This section describes how to set up product variant markup, depending on your
  website's design approach:
</p>

<ul>
<li><a href="https://developers.google.com#single-page-website">Single page</a>, where all variants are selectable on
  a single page without page reloads (usually through query parameters)</li>
<li><a href="https://developers.google.com#multi-page-website">Multi page</a>, where variants of the same product are
    accessible on different pages</li>
</ul>

<h3 id="single-page-website">Single-page website</h3>

<p>The single-page website examples use a website with the following assumptions:</p>

<ul>
<li>When no variants are selected, the main product page is returned by the following URL:
    <code>https://www.example.com/coat</code></li>
<li>The same page is returned with a specific, preselected variant using the following URLs:
    <ul>
<li><code>https://www.example.com/coat?size=small&amp;color=green</code></li>
<li><code>https://www.example.com/coat?size=small&amp;color=lightblue</code></li>
<li><code>https://www.example.com/coat?size=large&amp;color=lightblue</code></li>
</ul>
</li>
<li>When the user selects a different variant on the page (using dropdowns for color and size), the
    image, price, and availability information change dynamically on the page without a page
    reload. The markup on the page doesn't change dynamically as the user selects different variants.
  </li>
</ul>

<h4 id="single-page-example-1">Single page example: variants nested under <code>ProductGroup</code></h4>

<p>In this example, the variants are nested under the top-level <code>ProductGroup</code> entity
  using the <code>hasVariant</code> property:</p>

<ul>
<li>The <code>ProductGroup</code> and three <code>Offer</code> entities (under the <code>Product</code>
    properties) all have distinct URLs. Alternatively, the URLs could have also been provided under
    <code>Product</code>.</li>
<li>A common title and description are specified at the <code>ProductGroup</code> level.
    Variant-specific titles and descriptions are specified at the <code>Product</code> level.</li>
<li>Other common variant properties (such as brand, pattern, material, and audience information) are also specified at the
    <code>ProductGroup</code> level.</li>
<li>The <code>ProductGroup</code> specifies the variant-identifying properties using the
    <code>variesBy</code> property.</li>
<li>The <code>ProductGroup</code> specifies the parent sku using <code>productGroupID</code>
     (which doesn't need to be repeated under the <code>Product</code> properties using
     <code>inProductGroupWithID</code>).</li>
</ul>

<p>
  We recommend this approach because it's the most compact and natural representation of a product
  group and its variants.
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "url": "https://www.example.com/coat",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "sku": "44E01-M11000",
            "gtin14": "98766051104214",
            "image": "https://www.example.com/coat_small_green.jpg",
            "name": "Small green coat",
            "description": "Small wool green coat for the winter season",
            "color": "Green",
            "size": "small",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=small&amp;color=green",
              "priceCurrency": "USD",
              "price": 39.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/InStock",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          },
          {
            "@type": "Product",
            "sku": "44E01-K11000",
            "gtin14": "98766051104207",
            "image": "https://www.example.com/coat_small_lightblue.jpg",
            "name": "Small light blue coat",
            "description": "Small wool light blue coat for the winter season",
            "color": "light blue",
            "size": "small",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=small&amp;color=lightblue",
              "priceCurrency": "USD",
              "price": 39.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/InStock",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          },
          {
            "@type": "Product",
            "sku": "44E01-X1100000",
            "gtin14": "98766051104399",
            "image": "https://www.example.com/coat_large_lightblue.jpg",
            "name": "Large light blue coat",
            "description": "Large wool light blue coat for the winter season",
            "color": "light blue",
            "size": "large",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=large&amp;color=lightblue",
              "priceCurrency": "USD",
              "price": 49.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/BackOrder",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          }
        ]
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": 2.99,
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
      },
      {
        "@context": "http://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "url": "https://www.example.com/coat",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "sku": "44E01-M11000",
            "gtin14": "98766051104214",
            "image": "https://www.example.com/coat_small_green.jpg",
            "name": "Small green coat",
            "description": "Small wool green coat for the winter season",
            "color": "Green",
            "size": "small",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=small&amp;color=green",
              "priceCurrency": "USD",
              "price": 39.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/InStock",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          },
          {
            "@type": "Product",
            "sku": "44E01-K11000",
            "gtin14": "98766051104207",
            "image": "https://www.example.com/coat_small_lightblue.jpg",
            "name": "Small light blue coat",
            "description": "Small wool light blue coat for the winter season",
            "color": "light blue",
            "size": "small",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=small&amp;color=lightblue",
              "priceCurrency": "USD",
              "price": 39.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/InStock",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          },
          {
            "@type": "Product",
            "sku": "44E01-X1100000",
            "gtin14": "98766051104399",
            "image": "https://www.example.com/coat_large_lightblue.jpg",
            "name": "Large light blue coat",
            "description": "Large wool light blue coat for the winter season",
            "color": "light blue",
            "size": "large",
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat?size=large&amp;color=lightblue",
              "priceCurrency": "USD",
              "price": 49.99,
              "itemCondition": "https://schema.org/NewCondition",
              "availability": "https://schema.org/BackOrder",
              "shippingDetails": { "@id": "#shipping_policy" },
              "hasMerchantReturnPolicy": { "@id": "#return_policy" }
            }
          }
        ]
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": 2.99,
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
      },
      {
        "@context": "http://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h4 id="single-page-example-2">Single page example: variants separate from <code>ProductGroup</code></h4>

<p>This structure is similar to the previous example except the variants are defined separate (unnested) from
  the <code>ProductGroup</code>. This approach might be easier for some content management systems (CMSes) to
  generate.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "url": "https://www.example.com/coat",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Small green coat",
        "description": "Small wool green coat for the winter season",
        "image": "https://www.example.com/coat_small_green.jpg",
        "size": "small",
        "color": "green",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=small&amp;color=green",
          "price": 39.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Small dark blue coat",
        "description": "Small wool light blue coat for the winter season",
        "image": "https://www.example.com/coat_small_lightblue.jpg",
        "size": "small",
        "color": "light blue",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=small&amp;color=lightblue",
          "price": 39.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Large light blue coat",
        "description": "Large wool light blue coat for the winter season",
        "image": "https://www.example.com/coat_large_lightblue.jpg",
        "size": "large",
        "color": "light blue",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=large&amp;color=lightblue",
          "price": 49.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "url": "https://www.example.com/coat",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Small green coat",
        "description": "Small wool green coat for the winter season",
        "image": "https://www.example.com/coat_small_green.jpg",
        "size": "small",
        "color": "green",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=small&amp;color=green",
          "price": 39.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Small dark blue coat",
        "description": "Small wool light blue coat for the winter season",
        "image": "https://www.example.com/coat_small_lightblue.jpg",
        "size": "small",
        "color": "light blue",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=small&amp;color=lightblue",
          "price": 39.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "name": "Large light blue coat",
        "description": "Large wool light blue coat for the winter season",
        "image": "https://www.example.com/coat_large_lightblue.jpg",
        "size": "large",
        "color": "light blue",
        // ... other Product-level properties
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat?size=large&amp;color=lightblue",
          "price": 49.99,
          "priceCurrency": "USD"
          // ... other offer-level properties
        }
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="multi-page-website">Multi-page website</h3>

<p>The multi-page website markup examples use a website with the following assumptions:</p>

<ul>
<li>The light blue variants are available at the following URLs for small and large sizes:
    <ul>
<li><code>https://www.example.com/coat/lightblue?size=small</code></li>
<li><code>https://www.example.com/coat/lightblue?size=large</code></li>
</ul>
</li>
<li>The green variant is available only in size small at <code>https://www.example.com/coat/green?size=small</code>.</li>
<li>Both pages allow "jumping" to the other page (meaning, the page reloads) through a color selector in the UI.</li>
<li>The site splits the equivalent markup from the single page examples across the two pages.</li>
</ul>

<p>Notice that there's no <code>ProductGroup</code> definition on only one page which gets
  referenced from another page. This is because the <code>ProductGroup</code> needs to reference common
  attributes of the variants, such as brand, material, and age group. This also means that the full
  <code>ProductGroup</code> definition needs to be repeated on each of the variant pages.</p>

<h4 id="multi-page-example-1">Multi-page example: variants nested under <code>ProductGroup</code></h4>

<p>
  This is the equivalent of the <a href="https://developers.google.com#single-page-example-1">first single-page example</a>, with
  the variant <code>Product</code> properties nested under the top-level <code>ProductGroup</code>
  using the<code>hasVariant</code> property. The <code>ProductGroup</code> definition is duplicated
  on both pages. Note the following:</p>

<ul>
<li><code>ProductGroup</code> doesn't have a canonical URL, as there isn't a single URL representing
    the <code>ProductGroup</code>.</li>
<li>The <code>ProductGroup</code> on each page has a full definition of the variants on the page
    as well as a variant with only the <code>url</code> property to link to the variants on the
    other page, which helps Google find your variants.</li>
</ul>

<devsite-selector>
<section>
<h3 id="page-1:-light-blue-variants">Page 1: Light blue variants</h3>
<p>The following example shows structured data on the first page for the light blue variants:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, light blue color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "name": "Small light blue coat",
            "description": "Small wool light blue coat for the winter season",
            "image": "https://www.example.com/coat_small_lightblue.jpg",
            "size": "small",
            "color": "light blue",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/lightblue?size=small",
              "price": 39.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          {
            "@type": "Product",
            "name": "Large light blue coat",
            "description": "Large wool light blue coat for the winter season",
            "image": "https://www.example.com/coat_large_lightblue.jpg",
            "size": "large",
            "color": "light blue",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/lightblue?size=large",
              "price": 49.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          { "url": "https://www.example.com/coat/green?size=small" }
        ]
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, light blue color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "name": "Small light blue coat",
            "description": "Small wool light blue coat for the winter season",
            "image": "https://www.example.com/coat_small_lightblue.jpg",
            "size": "small",
            "color": "light blue",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/lightblue?size=small",
              "price": 39.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          {
            "@type": "Product",
            "name": "Large light blue coat",
            "description": "Large wool light blue coat for the winter season",
            "image": "https://www.example.com/coat_large_lightblue.jpg",
            "size": "large",
            "color": "light blue",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/lightblue?size=large",
              "price": 49.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          { "url": "https://www.example.com/coat/green?size=small" }
        ]
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="page-2:-green-variant">Page 2: Green variant</h3>
<p>The following example shows structured data on the second page for the green variant:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, green color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "name": "Small green coat",
            "description": "Small wool green coat for the winter season",
            "image": "https://www.example.com/coat_green.jpg",
            "color": "green",
            "size": "small",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/green?size=small",
              "price": 39.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          { "url": "https://www.example.com/coat/lightblue?size=small" },
          { "url": "https://www.example.com/coat/lightblue?size=large" }
        ]
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, green color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        // ... other ProductGroup-level properties
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "productGroupID": "44E01",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ],
        "hasVariant": [
          {
            "@type": "Product",
            "name": "Small green coat",
            "description": "Small wool green coat for the winter season",
            "image": "https://www.example.com/coat_green.jpg",
            "color": "green",
            "size": "small",
            // ... other Product-level properties
            "offers": {
              "@type": "Offer",
              "url": "https://www.example.com/coat/green?size=small",
              "price": 39.99,
              "priceCurrency": "USD"
              // ... other offer-level properties
            }
          },
          { "url": "https://www.example.com/coat/lightblue?size=small" },
          { "url": "https://www.example.com/coat/lightblue?size=large" }
        ]
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</devsite-selector>

<h4 id="multi-page-example-2">Multi-page example: variants separate from <code>ProductGroup</code></h4>

<p>This structure is similar to the previous multi-page example, except the variants are defined
  separately (unnested) from the <code>ProductGroup</code>. This approach might be easier for some
  CMSes to generate.</p>

<devsite-selector>
<section>
<h3 id="page-1:-light-blue-variants_1">Page 1: Light blue variants</h3>
<p>The following example shows structured data on the first page for the light blue variants:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, lightblue color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-K11000",
        "gtin14": "98766051104207",
        "image": "https://www.example.com/coat_lightblue.jpg",
        "name": "Small light blue coat",
        "description": "Small wool light blue coat for the winter season",
        "color": "light blue",
        "size": "small",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/lightblue?size=small",
          "priceCurrency": "USD",
          "price": 39.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/InStock",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-X1100000",
        "gtin14": "98766051104399",
        "image": "https://www.example.com/coat_lightblue.jpg",
        "name": "Large light blue coat",
        "description": "Large wool light blue coat for the winter season",
        "color": "light blue",
        "size": "large",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/lightblue?size=large",
          "priceCurrency": "USD",
          "price": 49.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/BackOrder",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/green?size=small"
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": 2.99,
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
      },
      {
        "@context": "https://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, lightblue color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-K11000",
        "gtin14": "98766051104207",
        "image": "https://www.example.com/coat_lightblue.jpg",
        "name": "Small light blue coat",
        "description": "Small wool light blue coat for the winter season",
        "color": "light blue",
        "size": "small",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/lightblue?size=small",
          "priceCurrency": "USD",
          "price": 39.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/InStock",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-X1100000",
        "gtin14": "98766051104399",
        "image": "https://www.example.com/coat_lightblue.jpg",
        "name": "Large light blue coat",
        "description": "Large wool light blue coat for the winter season",
        "color": "light blue",
        "size": "large",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/lightblue?size=large",
          "priceCurrency": "USD",
          "price": 49.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/BackOrder",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/green?size=small"
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": 2.99,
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
      },
      {
        "@context": "https://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h3 id="page-2:-green-variant_1">Page 2: Green variant</h3>
<p>The following example shows structured data on the second page for the green variant:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, green color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "@id": "#small_green",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-M11000",
        "gtin14": "98766051104214",
        "image": "https://www.example.com/coat_green.jpg",
        "name": "Small green coat",
        "description": "Small wool green coat for the winter season",
        "color": "green",
        "size": "small",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/green?size=small",
          "priceCurrency": "USD",
          "price": 39.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/InStock",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/lightblue?size=small"
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/lightblue?size=large"
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": "2.99",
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
      },
      {
        "@context": "https://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Wool winter coat, green color&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    [
      {
        "@context": "https://schema.org/",
        "@type": "ProductGroup",
        "@id": "#coat_parent",
        "name": "Wool winter coat",
        "description": "Wool coat, new for the coming winter season",
        "brand": {
          "@type": "Brand",
          "name": "Good brand"
        },
        "audience": {
          "@type": "PeopleAudience",
          "suggestedGender": "unisex",
          "suggestedAge": {
            "@type": "QuantitativeValue",
            "minValue": 13,
            "unitCode": "ANN"
          }
        },
        "productGroupID": "44E01",
        "pattern": "striped",
        "material": "wool",
        "variesBy": [
          "https://schema.org/size",
          "https://schema.org/color"
        ]
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "@id": "#small_green",
        "isVariantOf": { "@id": "#coat_parent" },
        "sku": "44E01-M11000",
        "gtin14": "98766051104214",
        "image": "https://www.example.com/coat_green.jpg",
        "name": "Small green coat",
        "description": "Small wool green coat for the winter season",
        "color": "green",
        "size": "small",
        "offers": {
          "@type": "Offer",
          "url": "https://www.example.com/coat/green?size=small",
          "priceCurrency": "USD",
          "price": 39.99,
          "itemCondition": "https://schema.org/NewCondition",
          "availability": "https://schema.org/InStock",
          "shippingDetails": { "@id": "#shipping_policy" },
          "hasMerchantReturnPolicy": { "@id": "#return_policy" }
        }
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/lightblue?size=small"
      },
      {
        "@context": "https://schema.org",
        "@type": "Product",
        "isVariantOf": { "@id": "#coat_parent" },
        "url": "https://www.example.com/coat/lightblue?size=large"
      },
      {
        "@context": "https://schema.org/",
        "@type": "OfferShippingDetails",
        "@id": "#shipping_policy",
        "shippingRate": {
          "@type": "MonetaryAmount",
          "value": "2.99",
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
      },
      {
        "@context": "https://schema.org/",
        "@type": "MerchantReturnPolicy",
        "@id": "#return_policy",
        "applicableCountry": "US",
        "returnPolicyCountry": "US",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 60,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
      }
    ]
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</devsite-selector>

<h2 id="guidelines">Guidelines</h2>

<p>For your product variant markup to be eligible for usage in Google Search, you must follow
  these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://support.google.com/merchants/answer/12073010">Free listings guidelines</a> (for merchant listing experiences)</li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Each variant must have a unique ID in its corresponding structured data markup (for example,
    using the <code>sku</code> or <code>gtin</code> properties).</li>
<li>Each product group must have a unique ID in its corresponding structured data markup, specified
   with the <code>inProductGroupWithID</code> property in variant <code>Product</code> properties or
   the <code>productGroupID</code> property in the <code>ProductGroup</code> property.</li>
<li>Be sure to add <code>Product</code> structured data in addition to the product variant properties,
    following the list of <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#structured-data-type-definitions">required properties
    for merchant listings</a> (or <a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet#structured-data-type-definitions">product snippets</a>).
  </li>
<li>For <a href="https://developers.google.com#single-page-website">single-page sites</a>, there must be only one distinct
    canonical URL for the overall <code>ProductGroup</code> that all variants belong to. Typically
    this is the base URL that leads to a page without a variant pre-selected, for example: <code>https://www.example.com/winter_coat</code>.
  <aside>For <a href="https://developers.google.com#multi-page-website">multi-page sites</a>, this doesn't apply since there is no single canonical URL representing the <code>ProductGroup</code> property
    (since the variants are distributed across equally important pages).</aside>
</li>
<li>For <a href="https://developers.google.com#multi-page-website">multi-page sites</a>, each page must have full and
    self-contained markup for the entities defined on that page (meaning, off-page entities shouldn't
    be necessary to fully understand the markup on the page
    itself).</li>
<li>The site must have the ability to preselect each variant directly with a distinct URL (using URL query parameters),
    for example <code>https://www.example.com/winter_coat/size=small&amp;color=green</code>. This allows Google to crawl and
    identity each variant. Preselecting each variant includes showing the right image, price,
    and availability, as well as allowing the user to add the variant to the cart.</li>
<li>If you're a merchant optimizing for all types of shopping results, we recommend putting
    <code>Product</code> structured data in the initial HTML for best results.</li>
<li><b>For JavaScript-generated <code>Product</code> markup</b>: Be aware that <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">dynamically-generated markup</a>
    can make Shopping crawls less frequent and less reliable, which can be an issue for
    fast-changing content like product availability and price. If you're using JavaScript to
    generate <code>Product</code> markup, make sure your server has enough computing resources to
    handle increased traffic from Google.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your structured data to be eligible for usage in
  Google Search. You can also include the recommended properties to add more information about your
  product variants, which could provide a better user experience.</p>

<h3 id="productgroup"><code>ProductGroup</code></h3>

<p>Google recognizes the following properties of <code>ProductGroup</code>. The full definition
  of <code>ProductGroup</code> is available at
  <a href="https://schema.org/ProductGroup">schema.org/ProductGroup</a>. When you mark up
  your content with product variant information, use the following properties of the
  <code>ProductGroup</code> property.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the <code>ProductGroup</code> (for example, "Wool winter coat"). Make sure that
        the name of the variants in each <code>Product</code> item is more specific
        (for example, "Wool winter coat - green, size small", based on the variant-identifying properties.
        See the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#name">Product documentation</a> for details.
      </p>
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
<td><p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code>
</p>
<p>A nested <code>aggregateRating</code> of the <code>ProductGroup</code> (which is representative
        of all variants), if applicable. Follow the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet guidelines</a>
           and the list of required and recommended
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregated-rating-type-definition"><code>AggregateRating</code> properties</a>.</p>
</td>
</tr>
<tr>
<td><code>brand</code></td>
<td><p><code><a href="https://schema.org/Brand">Brand</a></code>
</p>
<p>Brand information about the <code>ProductGroup</code> (same across all variants), if applicable.
        See the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#brand">Product documentation</a>
        for details on <code>brand</code>.
      </p>
</td>
</tr>
<tr>
<td><code>brand.name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code>
</p>
<p>The name of the brand of the <code>ProductGroup</code> (same across all variants). If you're
        already adding the brand at the <code>ProductGroup</code> level, you don't need to add it
        again at the <code>Product</code> level.
        See the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#brand">Product documentation</a>
        for details on <code>brand</code>.
      </p>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code> or
           <code><a href="https://schema.org/TextObject">TextObject</a></code>
</p>
<p>The description of the <code>ProductGroup</code>. For example, "Wool winter coat for cold
        weather climates". Make sure that the variant description is more specific and ideally uses
        words that identify the variant (such as color, size, material).
      </p>
<aside>In addition to the description of the <code>ProductGroup</code>, we
        recommend also adding a description of each variant at the <code>Product</code>
        level. See the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#description">Product documentation</a>
        for details.</aside>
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
<td><code>hasVariant</code></td>
<td><p><code><a href="https://schema.org/Product">Product</a></code></p>
<p>A nested <code>Product</code> property that is one of the variants of the
        <code>ProductGroup</code> property, if applicable. A <code>ProductGroup</code> typically has multiple
        nested variant <code>Product</code> properties.</p>
<p>Alternatively, a variant <code>Product</code> property can reference back to its parent
        <code>ProductGroup</code> using the <code>isVariantOf</code> property on the <code>Product</code>
        property.
      </p>
</td>
</tr>
<tr>
<td><code>productGroupID</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The identifier of the product group (also known as the <i>parent sku</i>). This identifier must be
        provided for the <code>ProductGroup</code> property or, alternatively, using <code>inProductGroupWithID</code>
        property for variants of the <code>ProductGroup</code> property. If you provide the identifier
        for both the <code>ProductGroup</code> property and its variant <code>Product</code>
        properties, they must match.
      </p>
</td>
</tr>
<tr>
<td><code>review</code></td>
<td><p><code><a href="https://schema.org/Review">Review</a></code>
</p>
<p>A nested <code>review</code> of the <code>ProductGroup</code>, if applicable. Follow the
        <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet guidelines</a>
        and the list of required and recommended
        <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">review properties</a>.
      </p>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code>
</p>
<p><b>For <a href="https://developers.google.com#single-page-website">single-page websites</a> only</b>: The URL (without variant
        selectors) where the <code>ProductGroup</code> property is located, if applicable. Don't use this property
        for multi-page websites.
      </p>
</td>
</tr>
<tr>
<td><code>variesBy</code></td>
<td><p><code><a href="https://schema.org/DefinedTerm">DefinedTerm</a></code></p>
<p>Aspects by which the variants in the <code>ProductGroup</code>
        vary, (for example, size or color), if applicable. Reference these variant-identifying properties through
        their full Schema.org URL (for example,
      <code>https://schema.org/color</code>). The following properties are supported:
      </p>
<ul>
<li><code>https://schema.org/color</code></li>
<li><code>https://schema.org/size</code></li>
<li><code>https://schema.org/suggestedAge</code></li>
<li><code>https://schema.org/suggestedGender</code></li>
<li><code>https://schema.org/material</code></li>
<li><code>https://schema.org/pattern</code></li>
</ul>
</td>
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
