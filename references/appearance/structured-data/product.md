---
source: "https://developers.google.com/search/docs/appearance/structured-data/product"
title: "Introduction to Product structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Introduction to Product structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/product
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  When you add structured data to your product pages, your product information can appear in richer
  ways in Google Search results (including
  <a href="https://images.google.com/">Google Images</a> and
  <a href="https://lens.google/">Google Lens</a>). For example, users can see price,
  availability, review ratings, shipping information, and more right in search results.
</p>

<h2 id="decide">Deciding which markup to use</h2>

<p>There are two main classes of product structured data. Follow the requirements for the type that best
  suits your use case:
</p>

<ul>
<li>
<b><a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet">Product snippets</a></b>:
     For product pages where people can't directly purchase the product. This markup has more options
     for specifying review information, like
     <a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet#pros-cons-example">pros and cons</a> on an editorial product review page.
  </li>
<li>
<b><a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing">Merchant listings</a></b>:
     For pages where customers can purchase products from you. This markup has more options for
     specifying detailed product information, like <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#size-specification-properties">apparel sizing</a>,
     <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#shipping">shipping details</a>,
     and <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#returns">return policy</a>
     information.
  </li>
</ul>

<p>
  Note that there is some overlap between the two product features. In general, adding the <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#product-information">required product information properties</a>
  for merchant listings means that your product pages can also be eligible for product snippets.
  Both features have their own enhancements, so be sure to review both when deciding which markup
  makes sense in the context of your site (the more properties you can add, the more enhancements
  your page can be eligible for).
</p>

<aside>
<b>Do you offer variants of your products?</b> Adding <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variant structured data</a>
  can help Google better understand which products are variations of the same parent product. Both
  product snippets and merchant listings support product variants.
</aside>

<p>In addition to structured data for the individual products that you sell, we also recommend you add
  structured data defining the policies of your ecommerce business, nested under <code>Organization</code> markup:</p>

<ul>
<li><b><a href="https://developers.google.com/search/docs/appearance/structured-data/return-policy">Merchant return policy</a></b>:
    Specify the return policy (or policies) for your business.</li>
<li><b><a href="https://developers.google.com/search/docs/appearance/structured-data/loyalty-program">Loyalty Program</a></b>:
    Specify the loyalty program that you offer.</li>
</ul>

<h2 id="shopping-experiences">How shopping experiences can appear on Google Search</h2>

<p>
  Here's how shopping experiences can appear in Google Search results.
  This list is not exhaustive—Google Search is constantly exploring new and better ways
  to help people find what they're looking for, and the experiences may change over time.
</p>

<table>
<tbody>
<tr>
<td>
<h5 id="product-snippet">Product snippet</h5>
<p>A <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result">text result</a>
            that includes additional product information such as ratings, review information, price,
            and availability
          </p>
</td>
<td>
<img alt="product snippet presentation in search results" src="https://developers.google.com/static/search/docs/images/product-snippet.png"/>
</td>
</tr>
<tr>
<td>
<h5 id="popular-products">Popular products</h5>
<p>
            Visually rich presentation of products for sale
          </p>
</td>
<td>
<img alt="popular products presentation in search results" src="https://developers.google.com/static/search/docs/images/popular-products.png"/>
</td>
</tr>
<tr>
<td>
<h5 id="shopping-knowledge-panel">Shopping knowledge panel</h5>
<p>
            Detailed product information with a list of sellers (using details such as
            product identifiers)
          </p>
</td>
<td>
<img alt="shopping knowledge panel presentation in search results" src="https://developers.google.com/static/search/docs/images/shopping-knowledge-panel.png"/>
</td>
</tr>
<tr>
<td>
<h5 id="google-images">Google Images</h5>
<p>
            Annotated images of products available for sale
          </p>
</td>
<td>
<img alt="Google Images presentation in search results" src="https://developers.google.com/static/search/docs/images/google-images.png"/>
</td>
</tr>
</tbody>
</table>

<h3 id="result-enhancements">Result enhancements</h3>

<p>
  Search result enhancements are shown at the discretion of each experience, and may
  change over time. For this reason, it is recommended to provide as much rich product information
  as available, without concern for the exact experiences that will use it.
  Here are some examples of how product rich results may be enhanced:
</p>

<ul>
<li><b>Ratings</b>: Enhance the appearance of your search result by providing <a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet#product-reviews">customer reviews and ratings</a>.</li>
<li><b>Pros and Cons</b>: Identify <a href="https://developers.google.com/search/docs/appearance/structured-data/product-snippet#pros-cons">pros and cons</a>
    in your product review description so they can be highlighted in search results.</li>
<li><b>Shipping</b>: Share <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#shipping">shipping costs</a>,
    especially free shipping, so shoppers understand the total cost.</li>
<li><b>Availability</b>: Provide <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#availability">availability</a>
    data to help customers know when you have a product in stock.</li>
<li><b>Price drop</b>: Price drops are computed by Google by observing price
    changes for the product over time. Price drops are not guaranteed to be shown.</li>
<li><b>Returns</b>: Share <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#returns">return information</a>,
    such as your return policy, fees involved in
    returns, and how many days customers have to return a product.</li>
</ul>

<h2 id="providing-product-data-to-google-search">Providing product data to Google Search</h2>

<p>
  To provide rich product data to Google Search you can add
  <code>Product</code> structured data to your web pages, upload data feeds with Google Merchant
  Center and opt into free listings within the Merchant Center console, or both. The Search Central
  documentation focuses on structured data on web pages.
</p>

<p>
  Providing both structured data on web pages and a Merchant Center feed maximizes
  your eligibility to experiences and helps Google correctly understand and verify your data.
  Some experiences combine data from structured data and Google Merchant Center feeds if
  both are available. For example, product snippets may use pricing data from your
  merchant feed if it's not present in the structured data on the page. The
  <a href="https://support.google.com/merchants/answer/7052112">Google Merchant Center feed documentation</a>
  includes additional recommendations and requirements for feed attributes.
</p>

<p>
  In addition to Google Search, learn more about eligibility to the
  <a href="https://support.google.com/merchants/answer/9826670">Google Shopping tab</a>
  by reading the
  <a href="https://support.google.com/merchants/answer/9199328">data and eligibility requirements in Google Merchant Center</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
