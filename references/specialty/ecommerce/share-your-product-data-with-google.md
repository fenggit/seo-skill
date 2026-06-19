---
source: "https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google"
title: "Share your product data with Google"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Share your product data with Google

> Source: https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      To increase eligibility for
      <a href="https://developers.google.com/search/docs/specialty/ecommerce/where-ecommerce-data-can-appear-on-google">richer appearances and on more surfaces across Google</a>
      that can bring more relevant traffic to your site, share your ecommerce product data with
      Google. To take advantage of these benefits, Google recommends that you do the following:
    </p>

<ul>
<li>
<b>Include structured data in your site's product pages</b>.
        Learn more about the benefits of
        <a href="https://developers.google.com#add-structured-data">adding structured data to your web pages</a>.
      </li>
<li>
<b>Tell Google directly which products you want to show on Google</b>
        by uploading a feed to
        <a href="https://support.google.com/merchants/answer/188924">Google Merchant Center</a>.
        Google Merchant Center is a Google service that has a deeper understanding of commerce data.
        Learn more about the <a href="https://developers.google.com#upload-product-data">benefits of Google Merchant Center</a>.
      </li>
</ul>

<h2 id="add-structured-data">
      Add product structured data to web pages
    </h2>

<p>
      Where feasible, add structured data to your product pages. While structured data isn't
      required to appear in Google Search results, it can help Google understand your page better
      and display it as a rich result. For example:
    </p>

<ul>
<li>
        Structured data increases eligibility for
        <a href="https://developers.google.com/search/docs/appearance/structured-data/product">Product rich results</a>.
      </li>
<li>
        Structured data can improve the accuracy of Google's understanding of content such as price,
        discount, and shipping costs on a page (this can also help the accuracy of Google Merchant
        Center verification of product feeds against your site).
      </li>
</ul>

<p>
      Ready to start implementing? Check out
      <a href="https://developers.google.com/search/docs/specialty/ecommerce/include-structured-data-relevant-to-ecommerce">Include structured data relevant to ecommerce</a>
      for more information.
    </p>

<p>
      Google may at times use other approaches to extract data from pages. If you want to explicitly
      tell Google not to use content on a page to form a snippet, add a
      <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#data-nosnippet-attr"><code>data-nosnippet</code> attribute</a>
      to that HTML element.
    </p>

<h2 id="upload-product-data">
      Upload data to Google Merchant Center
    </h2>

<p>
      While uploading product data to Google Merchant Center isn't mandatory to appear in Google
      search results, it can enhance Google's understanding of your products. Participation in Google
      Merchant Center is mandatory for some Google surfaces, such as listings in the
      Google Shopping tab.
    </p>

<aside><b>What is Product Data?</b> Product data describes various attributes of
      products, such as its title, description, color, pricing, and availability.</aside>

<p>
      For smaller sites that are updated less frequently, you can use an
      <a href="https://support.google.com/merchants/answer/7538732">automated feed to build your product data</a>
      from crawled web content (structured data can help improve the accuracy of data extraction).
      This approach can also be useful to get started with less effort.
    </p>

<p>
      For larger sites or sites with frequently changing content, periodically
      <a href="https://support.google.com/merchants/answer/188477">upload new data feed files</a>
      to Google Merchant Center (or for immediate updates use the
      <a href="https://developers.google.com/shopping-content/guides/quickstart">Content API</a>).
      This gives you greater control over your data in Google. Benefits of uploading feed files include:
    </p>

<ul>
<li>
<b>Increase confidence Google knows all of your products</b>.
        Web crawling is not guaranteed to find all products on your site.
      </li>
<li>
<b>Gain greater control over the timing of updates</b>.
        Google does not guarantee how long it takes before changes on your site will be processed through crawling. Feeds
        can be used for weekly, daily, or even hourly updates, at your time of choice. The Content
        API allows immediate content updates, which is particularly useful for stock level updates.
      </li>
<li>
<b>Share data that's not present on your website</b>.
        You may decide some information is not appropriate to include on your web site, such as
        physical store level inventory data. Feeds and the Content API let you share this data with
        Google without it being present on your website.
      </li>
</ul>

<p>
      Learn more about how to
      <a href="https://support.google.com/merchants/answer/188924">Sign up for Google Merchant Center</a>.
    </p>

<h2 id="how-google-uses-structured-data-and-google-merchant-center-data">How Google uses structured data and Google Merchant Center data</h2>

<p>
      The following are examples of how Google uses structured data embedded in web pages and Google Merchant Center data
      for different experiences. Note that experiences may vary by country, device, and other
      factors.
    </p>

<table>
<tbody>
<tr><th>Experience</th><th>Structured Data</th><th>Google Merchant Center</th></tr>
<tr>
<td><b>Product rich results in Google Search</b></td>
<td>Google Search uses <a href="https://developers.google.com/search/docs/appearance/structured-data/product">Product structured data</a> to display product rich results.</td>
<td>Google Search may use Google Merchant Center data to display product rich results.</td>
</tr>
<tr>
<td><b>Google Images results with product annotations</b></td>
<td>Google Images uses <a href="https://developers.google.com/search/docs/appearance/structured-data/product">Product structured data</a> to display product annotations on images.</td>
<td>Google Images uses images listed in Google Merchant Center.</td>
</tr>
<tr>
<td><b>Google Shopping tab</b></td>
<td>Adding structured data can help Google Merchant Center in some cases (for example, during data verification).</td>
<td>Participation in Google Merchant Center is required to appear in the Google Shopping tab.</td>
</tr>
<tr>
<td><b>Google Lens image search results</b></td>
<td>Google Lens uses <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies#images">image structured data properties</a> where available.</td>
<td>Google Images uses images listed in Google Merchant Center.</td>
</tr>
</tbody>
</table>

<h2 id="resolving-update-delay-issues">
      Resolving update delay issues
    </h2>

<p>
      When Google combines data from your website and Google Merchant Center feeds, it can lead to
      data inconsistency issues due to lag. For example, if a product sells out, your website would
      typically immediately mark it as unavailable for purchase, but Google Merchant
      Center may not be updated until some time later, especially if you're using feeds.
    </p>

<p>
      To avoid this potential conflict in pricing and stock availability data (a common cause of
      synchronization issues), tell Google Merchant Center
      <a href="https://support.google.com/merchants/answer/3246284">to automatically update its copy of your product data</a>
      based on the website contents, when such a discrepancy is noticed.
    </p>

<p>
      To learn more about how Googlebot and Google Merchant Center work together, see
      <a href="https://www.youtube.com/watch?v=UQtdv_hoGuM">How to get your products into Search</a>
      from the Search Central Lightning talk series.
    </p>

<devsite-hats-survey></devsite-hats-survey>
