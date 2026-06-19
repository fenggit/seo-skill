---
source: "https://developers.google.com/search/docs/appearance/structured-data/shipping-policy"
title: "Merchant shipping policy ( ShippingService ) structured data"
last_updated: "2026-01-07 UTC"
fetched_at: "2026-06-19"
---

# Merchant shipping policy ( ShippingService ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/shipping-policy
> Last updated: 2026-01-07 UTC
> Fetched: 2026-06-19

<img alt="shopping knowledge panel with shipping information in search results" src="https://developers.google.com/static/search/docs/images/shipping-policy.png"/>

<p>
  Many merchants have shipping policies that outline the process of shipping purchased products for customers.
  When you add <code>ShippingService</code> structured data to your site, Google Search can use this information to
  display shipping information alongside your products and in knowledge panels in Search results.
  <code>ShippingService</code> lets you specify details such as shipping costs and delivery times depending on product characteristics such as product weight, dimensions, or delivery location.
</p>

<p>
  A standard shipping policy for your business that applies to most or all products you sell can be specified using
  the <code>ShippingService</code> structured data type nested under the <code>Organization</code>
  structured data type using the <code>hasShippingService</code> property.
</p>

<aside>
  If you need to override your standard shipping policy for a specific product, specify
  one or more instances of the <code>OfferShippingDetails</code> type,
  which is nested under the <code>Offer</code> type using the <code>shippingDetails</code> property. For
  more information on shipping policies for individual products, refer to the
  <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#merchant-shipping-policy-properties">Merchant listing</a>
  documentation. Shipping policies for individual products specified under <code>Offer</code> support
  a more limited set of properties than those described here for shipping policies specified under
  <code>Organization</code>.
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

<p>This example shows for the US and Canada there is free 2-day shipping for orders over $29.99,
  otherwise 3-day shipping for $3.49. For Mexico, there is no shipping for orders under $50,
  otherwise there is 4-day shipping with a 10% shipping cost.
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Our shipping policy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
      {
        "@context": "https://schema.org",
        "@type": "https://schema.org/Organization",
        "hasShippingService": {
            "@type": "ShippingService",
            "@id": "#us_ca_mx_standard_shipping",
            "name": "Standard shipping policies for US, Canada and Mexico",
            "description": "US and Canada: Free 2-day shipping for orders over $29.99,
                            otherwise 3-day shipping for $3.49.
                            Mexico: No shipping to Mexico for orders under $50,
                            otherwise 10% shipping cost and 4-day shipping.",
            "fulfillmentType": "FulfillmentTypeDelivery",
            "handlingTime": {
              "@type": "ServicePeriod",
              "cutoffTime": "14:30:00-07:00",
              "duration": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 1,
                "unitCode": "DAY"
              },
              "businessDays": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
              ]
            },
            "shippingConditions": [
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 0,
                  "maxValue": 29.99,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": 3.49,
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 1,
                    "maxValue": 2,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 30,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": 0,
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 1,
                    "maxValue": 1,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 0,
                  "maxValue": 49.99,
                  "currency": "USD"
                },
                "doesNotShip": true
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 50,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "ShippingRateSettings",
                  "orderPercentage": 0.10
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 2,
                    "maxValue": 3,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              }
           ]
        }
        // Other Organization-level properties
        // ...
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>  &lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Our shipping policy&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
      {
        "@context": "https://schema.org",
        "@type": "https://schema.org/Organization",
        "hasShippingService": {
            "@type": "ShippingService",
            "@id": "#us_ca_mx_standard_shipping",
            "name": "Standard shipping policies for US, Canada and Mexico",
            "description": "US and Canada: Free 2-day shipping for orders over $29.99,
                            otherwise 3-day shipping for $3.49.
                            Mexico: No shipping to Mexico for orders under $50,
                            otherwise 10% shipping cost and 4-day shipping.",
            "fulfillmentType": "FulfillmentTypeDelivery",
            "handlingTime": {
              "@type": "ServicePeriod",
              "cutoffTime": "14:30:00-07:00",
              "duration": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 1,
                "unitCode": "DAY"
              },
              "businessDays": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
              ]
            },
            "shippingConditions": [
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 0,
                  "maxValue": 29.99,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": 3.49,
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 1,
                    "maxValue": 2,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 30,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": 0,
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 1,
                    "maxValue": 1,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 0,
                  "maxValue": 49.99,
                  "currency": "USD"
                },
                "doesNotShip": true
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": 50,
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "ShippingRateSettings",
                  "orderPercentage": 0.10
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": 2,
                    "maxValue": 3,
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              }
           ]
        }
        // Other Organization-level properties
        // ...
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>For your shipping policy markup to be eligible for usage in Google Search, you must follow
  these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>
  We recommend placing shipping policy information on a single page on your site that describes the
  shipping policy of your business. You don't need to include it on every page of your site. Include the <code>ShippingService</code> structured data type
  under the <code>Organization</code> structured data type. For more information, see <a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization markup</a>.
</li>
<li>
  If you have a non-standard shipping policy for a specific product, specify the <code>OfferShippingDetails</code> structured data type directly under
  the <code>Offer</code> structured data type. Note that the properties supported for offer-level
  shipping policies are a subset of the properties supported for organization-level shipping policies.
  See <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing">merchant listing markup</a> for the subset of properties that are supported for product-level shipping policies.
</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your structured data to be eligible for usage in
  Google Search. You can also include recommended properties to add more information about your
  shipping policies, which could provide a better user experience.</p>

<h3 id="merchant-shipping-policy-properties"><code>ShippingService</code> (nested under <code>Organization</code>
  using the <code>hasShippingService</code> property)</h3>

<p>Use the following properties to describe the standard shipping services for your business.
  <table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>shippingConditions</code></td>
<td>
<p><code><a href="https://schema.org/ShippingConditions">ShippingConditions</a></code></p>
<p>
              Specify the shipping cost and/or delivery times that apply for a particular set of conditions, for example,
              a product weight range, product dimensions, order value, or delivery location. A <code>ShippingService</code> can have
              multiple <code>shippingConditions</code>. If more than one <code>ShippingConditions</code> applies to a product,
              we'll use the lowest shipping cost for the product for the given situation and display that rate and the associated
              shipping speed to customers. If the shipping cost is the same, we'll use the shipping information with the
              fastest shipping speed.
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
<td><code>name</code></td>
<td>
<p>
<code><a href="https://schema.org/Text">Text</a></code>
</p>
<p>A unique name for your shipping service, if applicable. For example, "Standard Shipping".</p>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td>
<p>
<code><a href="https://schema.org/Text">Text</a></code>
</p>
<p>A description of your shipping service, if applicable. This is typically more comprehensive than the name.</p>
</td>
</tr>
<tr>
<td><code>fulfillmentType</code></td>
<td>
<p><code><a href="https://schema.org/FulfillmentTypeEnumeration">FulfillmentTypeEnumeration</a></code></p>
<p>How the product is delivered to the customer for this shipping service, if applicable.</p>
<ul>
<li><code>https://schema.org/FulfillmentTypeDelivery</code>: This service ships the product to the customer's address (this is the default if this property is not specified).</li>
<li><code>https://schema.org/FulfillmentTypeCollectionPoint</code>: The product is shipped to a collection point for customer pickup.</li>
</ul>
</td>
</tr>
<tr>
<td><code>handlingTime</code></td>
<td>
<p><code><a href="https://schema.org/ServicePeriod">ServicePeriod</a></code></p>
<p>Optional information about handling times (for example, in a warehouse) after receiving an order, if applicable.</p>
             See also the list of <a href="https://developers.google.com#shipping-service-handling-time-properties"><code>ServicePeriod</code></a>
             properties under the <code>ShippingService</code> type supported by Google.</td></tr></tbody></table></p>

<tr>
<td><code>validForMemberTier</code></td>
<td>
<p>
<code><a href="https://schema.org/MemberProgramTier">MemberProgramTier</a></code>
</p>
<p>
              The loyalty program and tier that this shipping service is valid for, if applicable.
              You can specify multiple member tiers if the shipping settings are the same for all of
              the tiers.
            </p>
<p>
              If you use the <code>validForMemberTier</code> property to designate member shipping benefits,
              you must also provide at least one regular (non-member) shipping service.
            </p>
<p>
                The loyalty programs and tiers that you offer for your business can either be
                defined in your Merchant Center account or using the <code>MemberProgram</code> structured
                data type nested under <code>Organization</code> structured data on a separate page
                that defines your organization's administrative details and policies. See
                <a href="https://developers.google.com/search/docs/appearance/structured-data/loyalty-program">loyalty program markup</a> for
                information on how to define the member programs and tiers for your organization.
            </p>
<p>Here's an example of the <code>validForMemberTier</code> property referencing a member
              program (<em>member-plus</em>) and tier (<em>silver</em>) defined in Merchant Center:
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
  "@id": "https://www.example.com/com/member-plus#tier_silver"
}</pre></devsite-code>
<aside>
            This property is still in beta. Off-page <code>MemberProgramTier</code>
            structured data might not show up in Google Search right away.
          </aside>
</td>
</tr>

<h4 id="shipping-service-handling-time-properties"><code>ServicePeriod</code> (for handling times)</h4>

<aside>
            The <code>ServicePeriod</code> type is also used to specify transit times. When specifying
            transit times, the <code>cutoffTime</code> property is not used. For more information, see
           <a href="https://developers.google.com#shipping-service-transit-time-properties"><code>ServicePeriod</code> for
            transit times</a>.
          </aside>

<p>
        To specify shipping handling times, use the <code>ServicePeriod</code> type.
      </p>

<p>Here's an example of a <code>ServicePeriod</code> type where orders are processed Monday through Friday,
        with a cutoff time of 10:30 PM Eastern Standard Time. The duration of the handling time is between 0 and 2 days
        (where a handling time of 0 means orders are processed the same day if received before the cutoff time).
      </p>

<devsite-code><pre>"handlingTime": {
  "@type": "ServicePeriod",
  "businessDays": [
    "https://schema.org/Monday",
    "https://schema.org/Tuesday",
    "https://schema.org/Wednesday",
    "https://schema.org/Thursday",
    "https://schema.org/Friday"
  ],
  "cutoffTime": "22:30:00-05:00",
  "duration": {
    "@type": "QuantitativeValue",
    "minValue": 0,
    "maxValue": 2,
    "unitCode": "DAY"
  }
}</pre></devsite-code>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>businessDays</code></td>
<td>
<p><code><a href="https://schema.org/DayOfWeek">DayOfWeek</a></code></p>
<p>The days of the week when received orders are processed, if applicable.</p>
</td>
</tr>
<tr>
<td><code>cutoffTime</code></td>
<td>
<p><code><a href="https://schema.org/Time">Time</a></code></p>
<p>The time after which orders received on a day are not processed that same day, if applicable.
                For orders processed after cutoff time, one day gets added to the delivery time estimate.
                The time is indicated using the ISO-8601 time format, for example "23:30:00-05:00"
                represents 6:30 pm Eastern Standard Time (EST) which is 5 hours behind Coordinated
                Universal Time (UTC).</p>
</td>
</tr>
<tr>
<td><code>duration</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code></p>
<p>The delay between the receipt of an order and the goods leaving the warehouse, if applicable.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="handling-time-quantitative-value-properties"><code>QuantitativeValue</code> (for shipping handling times)</h4>

<p>
        Use the <code>QuantitativeValue</code> type to represent minimum and maximum order handling times.
        You must provide either <code>value</code> (for a fixed handling time) or <code>maxValue</code>
        (for an upper bound for handling time) together with the <code>unitCode</code>. <code>minValue</code> can optionally be provided to specify a lower bound for handling time.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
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
<p>The minimum number of days, if applicable. The value must be a non-negative, whole number.</p>
</td>
</tr>
<tr>
<td><code>unitCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The units of the minimum/maximum values. The value must be <code>DAY</code> or <code>d</code>.</p>
</td>
</tr>
<tr>
<td><code>value</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The exact number of handling days, if known. The value must be a non-negative, whole number.
                If provided, <code>minValue</code> and <code>maxValue</code> must not be specified.
              </p>
</td>
</tr>
</tbody>
</table>

<h3 id="merchant-shipping-conditions-properties"><code>ShippingConditions</code> (nested under <code>ShippingService</code>
  using the <code>shippingConditions</code> property)</h3>

<p>Use the following properties to describe the conditions and associated costs and transit times for a shipping service.</p>

<p>If no shipping destination is specified, the shipping conditions are applicable to all shipping destinations worldwide.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>doesNotShip</code></td>
<td>
<p><code><a href="https://schema.org/Boolean">Boolean</a></code></p>
<p>If applicable, set this to <code>true</code> if shipping from a location in the specified <code>shippingOrigin</code>
            to a location in the specified <code>shippingDestination</code> isn't available for orders with the specified
            combination of <code>weight</code>, <code>numItems</code>, and <code>orderValue</code> conditions.</p>
</td>
</tr>
<tr>
<td><code>numItems</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code></p>
<p>The range of the number of products in the order for this shipping conditions object, if applicable.
            See also the list of <a href="https://developers.google.com#shipping-quantitative-value-properties"><code>QuantitativeValue</code></a> properties
            related to the <code>ShippingConditions</code> type supported by Google.</p>
</td>
</tr>
<tr>
<td><code>orderValue</code></td>
<td>
<p><code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code></p>
<p>The range of the cost of the order for this shipping conditions object, if applicable.
            See also the list of <a href="https://developers.google.com#shipping-conditions-monetary-amount-properties"><code>MonetaryAmount</code></a>
            properties related to the <code>ShippingConditions</code> type supported by Google.</p>
</td>
</tr>
<tr>
<td><code>shippingDestination</code></td>
<td>
<p>
<code><a href="https://schema.org/DefinedRegion">DefinedRegion</a></code>
</p>
<p>Indicates shipping destination, if applicable. See the list of <a href="https://developers.google.com#defined-region-properties"><code>DefinedRegion</code></a>
            properties under the <code>shippingDestination</code> property supported by Google.</p>
</td>
</tr>
<tr>
<td><code>shippingOrigin</code></td>
<td>
<p>
<code><a href="https://schema.org/DefinedRegion">DefinedRegion</a></code>
</p>
<p>Indicates shipping origin, if applicable. See the list of <a href="https://developers.google.com#defined-region-properties"><code>DefinedRegion</code></a>
            properties under the <code>shippingOrigin</code> property supported by Google.</p>
</td>
</tr>
<tr>
<td><code>seasonalOverride</code></td>
<td>
<p><code><a href="https://schema.org/OpeningHoursSpecification">OpeningHoursSpecification</a></code></p>
<p>If applicable, use this property to specify a limited time period for which this shipping conditions object is valid.
                See also the list of <a href="https://developers.google.com#shipping-seasonal-override-properties"><code>OpeningHoursSpecification</code></a>
                properties supported for the <code>ShippingConditions</code> type by Google.</p>
</td>
</tr>
<tr>
<td><code>shippingRate</code></td>
<td>
<p><code><a href="https://schema.org/ShippingRateSettings">ShippingRateSettings</a></code> or
                <code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code>
</p>
<p>If applicable, use this property to specify the shipping cost for
                shipments from a location in the specified <code>shippingOrigin</code> to a location
                in the specified <code>shippingDestination</code> for orders with the
                specified combination of <code>weight</code>, <code>numItems</code>, and <code>orderValue</code> conditions.
                See also the list of <a href="https://developers.google.com#shipping-rate-settings-properties"><code>ShippingRateSettings</code>
</a> properties and <a href="https://developers.google.com#shipping-monetary-amount-properties"><code>MonetaryAmount</code>
</a> properties supported for the <code>ShippingConditions</code> type by Google. This property
                should only be specified if <code>doesNotShip</code> is absent or set to <code>false</code>.</p>
</td>
</tr>
<tr>
<td><code>transitTime</code></td>
<td>
<p><code><a href="https://schema.org/ServicePeriod">ServicePeriod</a></code></p>
<p>If applicable, use to specify the expected transit time between leaving the shipping origin (typically a warehouse)
                and arriving at the shipping destination (typically the customer). Applies to
                shipments from a location in the specified <code>shippingOrigin</code> property to a location
                in the specified <code>shippingDestination</code> property for orders with the
                specified combination of <code>weight</code>, <code>numItems</code>, and <code>orderValue</code> conditions.
                See also the list of <a href="https://developers.google.com#shipping-service-transit-time-properties"><code>ServicePeriod</code></a>
                properties supported by Google. This property should only be specified if the <code>doesNotShip</code> property
                is absent or set to <code>false</code>.</p>
</td>
</tr>
<tr>
<td><code>weight</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code></p>
<p>The package's weight range for this shipping conditions object, if applicable.
              See also the list of <a href="https://developers.google.com#shipping-quantitative-value-properties"><code>QuantitativeValue</code></a>
              properties related to the <code>ShippingConditions</code> type supported by Google.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="defined-region-properties"><code>DefinedRegion</code></h4>

<p>
        Use the <code>DefinedRegion</code> type to create custom areas so that accurate shipping costs
        and transit times can be set across multiple shipping services.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>addressCountry</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The two-letter country code, in <a href="https://en.wikipedia.org/wiki/ISO_3166-1">
                 ISO 3166-1 alpha-2</a> format.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>addressRegion</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The country-specific region code, if applicable. The region must be a 2- or 3-character ISO 3166-2
                subdivision code, without country prefix. Google Search only supports
                the US, Australia, and Japan. Examples: <code>NY</code> (for US, state of New York),
                <code>NSW</code> (for Australia, state of New South Wales), or <code>03</code>
                (for Japan, Iwate prefecture).</p>
<p>Don't provide both a region and postal code information.</p>
</td>
</tr>
<tr>
<td><code>postalCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The country-specific postal code, if applicable. For example, <code>94043</code>. Postal codes are supported for
                Australia, Canada, and the US.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-service-transit-time-properties"><code>ServicePeriod</code> (for transit times)</h4>

<p>
        Use the <code>ServicePeriod</code> type to represent ranges of transit times for an order.
          <aside>
            You can also use the <code>ServicePeriod</code> type to specify handling times. For more
            information on handling times, see
           <a href="https://developers.google.com#shipping-service-handling-time-properties"><code>ServicePeriod</code></a>.
          </aside>
        Example:
<devsite-code><pre>"transitTime": {
  "@type": "ServicePeriod",
  "businessDays": [
    "https://schema.org/Monday",
    "https://schema.org/Tuesday",
    "https://schema.org/Wednesday",
    "https://schema.org/Thursday",
    "https://schema.org/Friday"
  ],
  "duration": {
    "@type": "QuantitativeValue",
    "minValue": 0,
    "maxValue": 2,
    "unitCode": "DAY"
  }
}</pre></devsite-code>
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>businessDays</code></td>
<td>
<p><code><a href="https://schema.org/DayOfWeek">DayOfWeek</a></code></p>
<p>The days of the week when an order is an active transit, if applicable. If your organization's
                business days are Monday through Saturday, you don't need to add this property.
            </p></td>
</tr>
<tr>
<td><code>duration</code></td>
<td>
<p><code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code></p>
<p>The number of business days in transit, if applicable.
                See also the list of <a href="https://developers.google.com#shipping-quantitative-value-properties"><code>QuantitativeValue</code></a> properties
                for transit times supported by Google.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="transit-time-quantitative-value-properties"><code>QuantitativeValue</code> (for shipping transit times)</h4>

<p>
        Use the <code>QuantitativeValue</code> type to represent minimum and maximum order transit times.
        You must provide either <code>value</code> (for a fixed transit time) or <code>maxValue</code>
        (for an upper bound for transit time) together with the <code>unitCode</code>. <code>minValue</code>
        can optionally be provided to specify a lower bound for transit time.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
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
<p>The minimum number of days, if applicable. The value must be a non-negative, whole number.</p>
</td>
</tr>
<tr>
<td><code>unitCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The transit time unit. The value must be <code>DAY</code> or <code>d</code>.</p>
</td>
</tr>
<tr>
<td><code>value</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The exact number of transit days, if known. The value must be a non-negative, whole number.
                If provided, <code>minValue</code> and <code>maxValue</code> must not be specified.
              </p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-quantitative-value-properties"><code>QuantitativeValue</code> (in the context of shipping packing dimensions)</h4>

<p>
        In the context of <code>ShippingConditions</code>, use the <code>QuantitativeValue</code> type
        to represent ranges of values of shipping packing dimensions (<code>weight</code> and <code>numItems</code>) for which a particular
        shipping rate and transit time apply.
        Either the <code>minValue</code> or <code>maxValue</code> property must be provided. The <code>minValue</code>
        property defaults to 0 and the <code>maxValue</code> property defaults to infinity when not provided.
        <aside>
          You can also use the <code>QuantitativeValue</code> type to specify handling times under
          the <code>ShippingService</code> type as well as transit times under the <code>ShippingConditions</code> type.
          For more information, see <a href="https://developers.google.com#handling-time-quantitative-value-properties">
<code>QuantitativeValue</code> for handling times</a> and
          <a href="https://developers.google.com#transit-time-quantitative-value-properties">
<code>QuantitativeValue</code> for transit times</a>.
          </aside>
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>maxValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The maximum number for the dimension (<code>weight</code> or <code>numItems</code>), if applicable.
                 Defaults to infinity when not provided.
              </p>
</td>
</tr>
<tr>
<td><code>minValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The minimum number for the dimension (<code>weight</code> or <code>numItems</code>), if applicable.
                Must be less than <code>maxValue</code>. Defaults to 0 when not provided.</p>
</td>
</tr>
<tr>
<td><code>unitCode</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A unit relevant to the dimension (<code>weight</code> or <code>numItems</code>), if applicable.
                in UN/CEFACT Common Code (three characters) format:
                <ul>
<li>For weight units, the value must be <code>LBR</code> (pound) or <code>KGM</code> (kilogram)</li>
<li>For number of items, <code>unitCode</code> can be omitted. Alternatively, you can use UN/CEFACT Common Code name <code>H87</code>.</li>
</ul>
</p></td>
</tr>
</tbody>
</table>

<h4 id="shipping-conditions-monetary-amount-properties"><code>MonetaryAmount</code> (in the context of shipping conditions)</h4>

<p>
        In the context of shipping conditions, use the <code>MonetaryAmount</code> type to represent
        ranges of order values for which a particular shipping rate and delivery time apply.
        Either the <code>minValue</code> or <code>maxValue</code> property must be provided. When
        not provided, the <code>minValue</code> property defaults to 0 and the <code>maxValue</code>
        property defaults to infinity. Note that you can also use the <code>MonetaryAmount</code> type
        in a different format to
        <a href="https://developers.google.com#shipping-monetary-amount-properties">specify shipping costs</a>.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>currency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency code for the order value in <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.</p>
</td>
</tr>
<tr>
<td><code>maxValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The maximum value of the order. Defaults to infinity when not provided.</p>
</td>
</tr>
<tr>
<td><code>minValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The minimum value of the order. Defaults to 0 when not provided.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-monetary-amount-properties"><code>MonetaryAmount</code> (in the context of shipping rate)</h4>

<p>
        In the context of shipping rates, use the <code>MonetaryAmount</code> type to specify a specific or maximum
        shipping rate for a given shipping condition. You can use the <code>MonetaryAmount</code>
        type as a simpler alternative to the more complex <code>ShippingRateSettings</code> and
        it can be used when you just need to specify a
        specific or maximum shipping rate. Either the <code>maxValue</code> or <code>value</code> property must be provided together
        with the <code>currency</code> property.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>currency</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The currency code for the shipping cost in <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO 4217</a> format.</p>
</td>
</tr>
<tr>
<td><code>maxValue</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The maximum shipping cost for the given shipping condition. If you specify the
                <code>maxValue</code> property, don't specify the <code>value</code> property.</p>
</td>
</tr>
<tr>
<td><code>value</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The fixed shipping cost for the given shipping condition. For free shipping, use <code>0</code> as the value.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-rate-settings-properties"><code>ShippingRateSettings</code> (in the context of shipping rate)</h4>

<p>
        In the context of shipping rates, use the <code>ShippingRateSettings</code> type to specify the
        shipping rate for a given shipping condition as a percentage of the order value or weight of
        the ordered goods. Either the <code>orderPercentage</code> or <code>weightPercentage</code> property must
        be provided when using the <code>ShippingRateSettings</code> type.
        <aside>
          The <code>MonetaryAmount</code> type is a simpler alternative to
          the more complex <code>ShippingRateSettings</code> type, and can be used when you just need to
          specify a fixed shipping rate.
        </aside>
</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>orderPercentage</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The shipping cost for the given shipping condition as a fraction of the order value.
                 Use a value between <code>0</code> and <code>1</code>.</p>
</td>
</tr>
<tr>
<td><code>weightPercentage</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The shipping cost for the given shipping condition as a fraction of the weight of the shipped goods.
                 Use a value between <code>0</code> and <code>1</code>.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="shipping-opening-hours-properties"><code>OpeningHoursSpecification</code> (in the context of seasonal shipping overrides)</h4>

<p>
        In the context of shipping conditions, use the <code>OpeningHoursSpecification</code> type to
        represent when the condition is valid, for example due to seasonal holidays. At least one of
        the <code>validFrom</code> and <code>validThrough</code> properties must be provided when using
        the <code>OpeningHoursSpecification</code> type.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>validFrom</code></td>
<td>
<p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The first date when the shipping condition is valid, in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a> format.</p>
</td>
</tr>
<tr>
<td><code>validThrough</code></td>
<td>
<p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The last date when the shipping condition is valid, in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a> format.</p>
</td>
</tr>
</tbody>
</table>

<h2 id="alternative-approach-returns-settings">
    Alternative approach to configuring shipping settings with Google
  </h2>

<p>
    Retailer shipping policies can get complicated and may change frequently. If you're having
    trouble indicating and keeping your shipping details up-to-date with markup
    and have a Google Merchant Center account, consider configuring your
    <a href="https://support.google.com/merchants/answer/12577710">delivery settings</a>
    in Google Merchant Center. You can alternatively configure account-level
    <a href="https://support.google.com/webmasters/answer/14907594">shipping policies in Search Console</a>,
    which get automatically added to Merchant Center.
  </p>

<h3 id="precedence">Combining multiple shipping configurations</h3>

<p>
    If you're combining various shipping configurations, keep in mind how
    you can override your policy information based on the order of precedence. For example, if you provide both
    shipping policy markup on your site and shipping policy settings in Search Console, Google will only use the information provided in
    Search Console.
  </p>

<p>
    Google uses the following order of precedence (from strongest to weakest):
  </p>

<ul>
<li>Content API for Shopping (<a href="https://developers.google.com/shopping-content/guides/how-tos/account-level-tax-shipping">account level shipping settings</a>)</li>
<li>Settings in <a href="https://support.google.com/merchants/answer/12577710">Merchant Center</a> or <a href="https://support.google.com/webmasters/answer/14907594">Search Console</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing">Product-level merchant listing markup</a></li>
<li>Organization-level markup</li>
</ul>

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
