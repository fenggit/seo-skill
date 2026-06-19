---
source: "https://developers.google.com/search/docs/appearance/structured-data/loyalty-program"
title: "Loyalty program ( MemberProgram ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Loyalty program ( MemberProgram ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/loyalty-program
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="shopping knowledge panel with loyalty price in search results" src="https://developers.google.com/static/search/docs/images/loyalty-program.png"/>

<p>
  Many merchants have loyalty programs that offer members special benefits, such as special prices and
  loyalty points. When you add <code>MemberProgram</code> structured data to your site, Google Search can
  use this information to display loyalty benefits with your products and knowledge panels in Search results.
</p>

<p>
  The loyalty programs that you offer for your business can be specified using
  the <code>MemberProgram</code> structured data type nested under the <code>Organization</code>
  structured data type.
  To specify the loyalty benefits (such as loyalty prices and points earned) for your individual products, separately
  add <code>UnitPriceSpecification</code> markup under your <code>Offer</code> structured data markup as described under
  <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#unit-price-specification-properties">merchant listings</a>.
</p>

<h2 id="feature-availability">Feature availability</h2>

<p>
  Loyalty program information is available in Google Search results in Australia, Brazil, Canada,
  France, Germany, Mexico, the UK, and the US, on both desktop and mobile.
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
  Here's an example of a <code>MemberProgram</code> structured data markup for a loyalty program with two membership tiers.
</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;About Us&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "OnlineStore",
      "hasMemberProgram": {
        "@type": "MemberProgram",
        "name": "Membership Plus",
        "description": "For frequent shoppers this is our top-rated loyalty program",
        "url": "https://www.example.com/membership-plus",
        "hasTiers": [
          {
            "@type": "MemberProgramTier",
            "@id": "#plus-tier-silver",
            "name": "silver",
            "url": "https://www.example.com/membership-plus-silver",
            "hasTierBenefit": [
              "https://schema.org/TierBenefitLoyaltyPoints"
            ],
            "membershipPointsEarned": 5
          },
          {
            "@type": "MemberProgramTier",
            "@id": "#plus-tier-gold",
            "name": "gold",
            "url": "https://www.example.com/membership-plus-gold",
            "hasTierRequirement":
            {
              "@type": "CreditCard",
              "name": "Example platinum card plus"
            },
            "hasTierBenefit": [
              "https://schema.org/TierBenefitLoyaltyPrice",
              "https://schema.org/TierBenefitLoyaltyPoints"
            ],
            "membershipPointsEarned": 10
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

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;About Us&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "OnlineStore",
      "hasMemberProgram": {
        "@type": "MemberProgram",
        "name": "Membership Plus",
        "description": "For frequent shoppers this is our top-rated loyalty program",
        "url": "https://www.example.com/membership-plus",
        "hasTiers": [
          {
            "@type": "MemberProgramTier",
            "@id": "#plus-tier-silver",
            "name": "silver",
            "url": "https://www.example.com/membership-plus-silver",
            "hasTierBenefit": [
              "https://schema.org/TierBenefitLoyaltyPoints"
            ],
            "membershipPointsEarned": 5
          },
          {
            "@type": "MemberProgramTier",
            "@id": "#plus-tier-gold",
            "name": "gold",
            "url": "https://www.example.com/membership-plus-gold",
            "hasTierRequirement":
            {
              "@type": "CreditCard",
              "name": "Example platinum card plus"
            },
            "hasTierBenefit": [
              "https://schema.org/TierBenefitLoyaltyPrice",
              "https://schema.org/TierBenefitLoyaltyPoints"
            ],
            "membershipPointsEarned": 10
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

<p>For your loyalty program markup to be eligible for usage in Google Search, you must follow
  these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>
  Nest the <code>MemberProgram</code> markup under the <code>Organization</code> type on the page where you
  specify the administrative details and policies of your business.
  Refer to the <a href="https://developers.google.com/search/docs/appearance/structured-data/organization">Organization markup</a> documentation for more information.
</li>
<li>
  To specify the loyalty benefits (such as loyalty prices and points earned) for your individual products,
  add the <code>UnitPriceSpecification</code> markup defined for
  <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#unit-price-specification-properties">merchant listings</a>.
  The <code>MemberProgram</code> markup you define for your business works together with
  <code>validForMemberTier</code> and <code>MembershipPointsEarned</code> structured data to define
  the loyalty benefits for your customers when buying your products.
</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your structured data to be eligible for usage in
  Google Search. You can also include the recommended properties to add more information about your
  loyalty programs, which could provide a better user experience.</p>

<h3 id="member-program-properties"><code>MemberProgram</code></h3>

<p>Use the following properties to describe one or more loyalty programs and one or more
  tiers per loyalty program for your business.The full definition of <code>MemberProgram</code> is
  available at <a href="https://schema.org/MemberProgram">schema.org/MemberProgram</a>.
  </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>description</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The description of the loyalty program, describing the primary benefits for members.</p>
</td>
</tr>
<tr>
<td><code>hasTiers</code></td>
<td>
<p>Repeated <code><a href="https://schema.org/MemberProgramTier">MemberProgramTier</a></code></p>
<p>Defines a tier under a loyalty program. A loyalty program must have at least one tier.
                See the list of <a href="https://developers.google.com#memberprogram-tier-properties"><code>MemberProgramTier</code> properties</a>
                supported by Google.</p>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the loyalty program.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tbody>
<tr>
<td><code>url</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A URL of the web page where a shopper can sign up for this loyalty program.
                Don't provide multiple URLs. If not provided, the URL of the page
                containing the <code>MemberProgram</code> structured data will be assumed.</p>
</td>
</tr>
</tbody>
</table>

<h4 id="memberprogram-tier-properties"><code>MemberProgramTier</code></h4>

<p>
<code>MemberProgramTier</code> is used to define a tier under a <code>MemberProgram</code>.
        A loyalty program can have multiple tiers. For example, bronze, silver, and gold.
      </p>

<p>
        The full definition of <code>MemberProgramTier</code> is available at
        <a href="https://schema.org/MemberProgramTier">schema.org/MemberProgramTier</a>.
      </p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>hasTierBenefit</code></td>
<td>
<p>Repeated <code><a href="https://schema.org/TierBenefitEnumeration">TierBenefitEnumeration</a></code></p>
<p>Benefit for members of this member tier. A member tier can have multiple benefits. The short names without the URL prefix
                are also supported (for example <code>TierBenefitLoyaltyPoints</code>).</p>
<ul>
<li><code>https://schema.org/TierBenefitLoyaltyPoints</code>: The benefit is earning loyalty points. Also specify <code>membershipPointsEarned</code>.</li>
<li><code>https://schema.org/TierBenefitLoyaltyPrice</code>: The benefit is a member's only price.</li>
</ul>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the membership tier.</p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Recommended properties</th></tr></thead>
<tr>
<td><code>hasTierRequirement</code></td>
<td>
<p>
<code><a href="https://schema.org/CreditCard">CreditCard</a></code>, or
              <code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code>, or
              <code><a href="https://schema.org/UnitPriceSpecification">UnitPriceSpecification</a></code>, or
              <code><a href="https://schema.org/Text">Text</a></code>
</p>
<p>The requirement to join a member tier. If not specified, anyone can join the tier for free. For a non-free tier, specify
              a value of the type representing the requirement to join the tier.
            </p>
<ul>
<li><code>https://schema.org/CreditCard</code>: Specify the credit card that the user needs to sign up for to join the tier.
                For example:
<devsite-code><pre>  "hasTierRequirement": {
    "@type": "CreditCard",
    "name": "Capital Two cashback rewards platinum card"
  }</pre></devsite-code>
</li>
<li><code>https://schema.org/MonetaryAmount</code>: Specify the minimum amount of spending required to join the tier.
                For example, for a $250 minimum spending, specify:
<devsite-code><pre>  "hasTierRequirement": {
    "@type": "MonetaryAmount",
    "value": 250,
    "currency": "USD"
  }</pre></devsite-code>
</li>
<li><code>https://schema.org/UnitPriceSpecification</code>: Specify the periodic fee a consumer needs to pay for membership in the tier.
                For example, for a 12 month membership, billed once a month at 9.99€, specify:
<devsite-code><pre>  "hasTierRequirement": {
    "@type": "UnitPriceSpecification",
    "price": 9.99,
    "priceCurrency": "EUR",
    "billingDuration": 12,
    "billingIncrement": 1,
    "unitCode": "MON"
  }</pre></devsite-code>
</li>
<li><code>https://schema.org/Text</code>: Describe any other requirement to join the tier. For example:
<devsite-code><pre>"hasTierRequirement": "Purchase a share in our coop and volunteer a minimum of 1 day a month to keep operating costs low."</pre></devsite-code>
</li>
</ul>
</td>
</tr>
<tr>
<td><code>membershipPointsEarned</code></td>
<td>
<p><code><a href="https://schema.org/membershipPointsEarned">QuantitativeValue</a></code></p>
<p>The number of loyalty points earned by the consumer per currency unit spent when <code>hasTierBenefit</code> is equal to <code>https://schema.org/TierBenefitLoyaltyPoints</code>.
            </p>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A URL of the web page where a shopper can sign up for this specific member tier.
              Don't provide multiple URLs.</p>
</td>
</tr>
</table>

<h2 id="alternative-approach-loyalty-settings">
    Using Merchant Center to configure loyalty programs with Google
  </h2>

<p>
    Loyalty programs can be difficult to configure and keep up-to-date with markup. If you have a
    Google Merchant Center account, you can alternatively consider configuring your loyalty
    program directly in Google Merchant Center instead of using markup. Refer to the
    <a href="https://support.google.com/merchants/answer/12827255">Merchant help center article about loyalty program</a>
    for more information.
  </p>

<p>
    If you provide both markup and Merchant Center loyalty programs, Google will use the Merchant
    Center settings.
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
