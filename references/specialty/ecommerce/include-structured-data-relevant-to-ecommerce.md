---
source: "https://developers.google.com/search/docs/specialty/ecommerce/include-structured-data-relevant-to-ecommerce"
title: "Include structured data relevant to ecommerce"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Include structured data relevant to ecommerce

> Source: https://developers.google.com/search/docs/specialty/ecommerce/include-structured-data-relevant-to-ecommerce
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Google
  <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">crawls and indexes</a>
  your ecommerce website as it does other websites,
  applying algorithms to understand your content and its intent. Structured data is a
  standardized machine-readable format for providing information about a page.
  This can improve the accuracy of Google's understanding of your content.
</p>

<p>
  Structured data in general is not specific to ecommerce, although some structured data types
  are. The following resources are useful to learn more about structured data for your ecommerce website.
</p>

<ul>
<li>
    For an introduction to how Google uses structured data, see
    <a href="https://developers.google.com/search/docs/guides/intro-structured-data">Understand how structured data works</a>.
  </li>
<li>
    To understand the breadth of structured data (also called schema markup) for an ecommerce website, see
    <a href="https://schema.org/">schema.org</a>. Google supports many, but not
    all of, the types of structured data defined by schema.org.
  </li>
</ul>

<aside>
<b>Using a Content Management System (CMS)?</b>
  If you are using an ecommerce platform, it may be easier to use an integrated
  platform extension or plugin to add structured data for you.
</aside>

<p>
  The following types of structured data are particularly relevant for ecommerce websites. Remember that
  shoppers may be at different stages in their shopping journey and looking for more than just
  product pages.
</p>

<table>
<tbody>
<tr>
<th>
        Ecommerce structured data types
      </th>
</tr>
<tr>
<td>
<h4 id="breadcrumblist">
<a href="https://developers.google.com/search/docs/appearance/structured-data/breadcrumb"><code>BreadcrumbList</code></a>
</h4>
<p>
          To help Google understand the hierarchy of pages on your site, see the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/breadcrumb">breadcrumb markup documentation</a>.
          This can help Google display a more meaningful breadcrumb trail in search results.
        </p>
</td>
<td>
<img alt="Example of a breadcrumb list using structured data" src="https://developers.google.com/static/search/docs/images/breadcrumb.png"/>
</td>
</tr>
<tr>
<td>
<h4 id="localbusiness">
<a href="https://developers.google.com/search/docs/appearance/structured-data/local-business"><code>LocalBusiness</code></a>
</h4>
<p>
          If you have a physical store, tell Google more about your business on your business information pages, such as
          your store's location and opening hours, with
          <a href="https://developers.google.com/search/docs/appearance/structured-data/local-business"><code>LocalBusiness</code></a>
          structured data.
        </p>
<p>
          You may also want to:
        </p>
<ul>
<li>
            Register your business directly with
            <a href="https://www.google.com/business/">Google My Business</a>.
          </li>
<li>
            Register
            <a href="https://support.google.com/business/answer/4542487">your physical store locations and store codes</a>
            for use by Google Merchant Center.
          </li>
<li>
            Follow the
            <a href="https://support.google.com/merchants/answer/6363310">Merchant Center guidelines</a>
            for more advice such as sharing return policies on your site.
          </li>
</ul>
</td>
<td>
<img alt="Example of local business listing using structured data" src="https://developers.google.com/static/search/docs/images/local-business01.png"/>
</td>
</tr>
<tr>
<td>
<h4 id="organization">
<a href="https://developers.google.com/search/docs/appearance/structured-data/organization"><code>Organization</code></a>
</h4>
<p>
          To tell Google more about your business details, such as your logo, contact information, business identifiers,
          and return policies for your business as a whole, see the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/organization"><code>Organization</code> structured data documentation</a>.
        </p>
</td>
<td>
<img alt="illustration of a knowledge panel showing organization information" src="https://developers.google.com/static/search/docs/images/organization.png"/>
</td>
</tr>
<tr>
<td>
<h4 id="product-and-productgroup">
<a href="https://developers.google.com/search/docs/appearance/structured-data/product"><code>Product</code></a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants"><code>ProductGroup</code></a>
</h4>
<p>
          To tell Google more about your products, see the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/product"><code>Product</code> structured data documentation</a>
          (and <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants">product variants</a>,
          if applicable). See also
          <a href="https://support.google.com/merchants/answer/7331077">Set up structured data for Merchant Center</a>
          in the Google Merchant Center documentation for improved participation in
          shopping related experiences on Google surfaces.
        </p>
</td>
<td>
<img alt="shopping knowledge panel in search results" src="https://developers.google.com/static/search/docs/images/shopping-knowledge-panel.png"/>
</td>
</tr>
<tr>
<td>
<h4 id="review">
<a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet"><code>Review</code></a>
</h4>
<p>
          To assist Google understand product reviews on your site and when they are appropriate, see
          <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet">Review snippet</a>.
        </p>
</td>
<td>
<img alt="Example of a review snippet in search results" src="https://developers.google.com/static/search/docs/images/reviews04.png"/>
</td>
</tr>
<tr>
<td>
<h4 id="videoobject">
<a href="https://developers.google.com/search/docs/appearance/structured-data/video"><code>VideoObject</code></a>
</h4>
<p>
          If your website includes pages that are primarily about individual videos, appropriately marking up
          prerecorded videos (such as on a product page) or livestream events can help Google
          present the videos appropriately in Google Search results. See our
          <a href="https://developers.google.com/search/docs/appearance/structured-data/video">video schema markup documentation</a>
          for more information.
        </p>
</td>
<td>
<img alt="Examples of video listings using structured data" src="https://developers.google.com/static/search/docs/images/video-on-google.png"/>
</td>
</tr>
</tbody>
</table>

<devsite-hats-survey></devsite-hats-survey>
