---
source: "https://developers.google.com/search/docs/specialty/ecommerce/how-to-launch-an-ecommerce-website"
title: "How to launch a new ecommerce website"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# How to launch a new ecommerce website

> Source: https://developers.google.com/search/docs/specialty/ecommerce/how-to-launch-an-ecommerce-website
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      To make sure Google can find your ecommerce website at launch, we recommend doing the
      following to register your new site with Google:
    </p>

<ol>
<li>
<a href="https://support.google.com/webmasters/answer/9008080">Verify your site ownership with Google</a>.
      </li>
<li>
<p><a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">Ask Google to index your site</a>:</p>
<ul>
<li>
<b>Small number of URLs:</b>
            Use the <a href="https://support.google.com/webmasters/answer/9012289">URL inspection tool</a>.
          </li>
<li>
<b>Large number of URLs:</b>
            Provide a <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">sitemap</a>.
          </li>
</ul>
</li>
<li>
<a href="https://support.google.com/webmasters/answer/7440203">Track how Google Search is indexing your site</a>.
        Google Merchant Center may verify and cross-check content with the Google Search index. To
        avoid false verification warnings, make sure that your site is indexed in Google Search and
        products are available for purchase. You can use the
        <a href="https://support.google.com/webmasters/answer/7440203">Page Indexing report</a>
        to check the progress of indexing.
      </li>
<li>
        If you also have a physical store,
        <a href="https://developers.google.com/search/docs/appearance/establish-business-details">establish your business details with Google</a>.
      </li>
<li>
<a href="https://support.google.com/merchants/answer/188924?ref_topic=7294166">Sign up for Google Merchant Center</a>
        to provide additional information such as descriptions of your products and deals.
      </li>
</ol>

<aside><b>Note</b>:
      To enable your site to appear in experiences such as the Google Shopping tab, you must
      <a href="https://support.google.com/merchants/answer/188924?ref_topic=7294166">sign up for Google Merchant Center</a>.
      Signup may also make your products eligible for other rich features, such as adding a product badge on images in Google Images.
    </aside>

<p>
      In addition, you may have marketing considerations when launching your site. Learn more about
      the pros and cons of the different approaches in terms of making your site available to Google
      as soon as you launch.
    </p>

<ul>
<li>
<a href="https://developers.google.com#grand-reveal">Grand reveal</a>:
        Make your entire site live to the public and Google at the same time.
      </li>
<li>
<a href="https://developers.google.com#home page-launch">Home page launch</a>:
        Initially make only the home page of the site available to the public and Google.
      </li>
<li>
<a href="https://developers.google.com#products-unavailable">Launch without product availability</a>:
        Launch the full site to the public and Google, with products marked as "out of stock".
      </li>
<li>
<a href="https://developers.google.com#soft-launch">Soft launch</a>:
        Launch the full site live early, with a separate marketing event for the "official" launch.
      </li>
</ul>

<h2 id="grand-reveal">
      Grand reveal
    </h2>

<p>
      One approach is to keep your whole ecommerce website inaccessible to the public and search engines before
      launch. For example, requiring a password to access pages on the site will block Google from
      accessing your site, but allow testers to access your site and make sure the site works well
      before it's opened to the public. You can then have a "grand reveal" at a time of your
      choosing, synchronized with other marketing activities.
    </p>

<p>
<b>Action</b>:
      Immediately after launch, follow the steps to
      <a href="https://developers.google.com#steps">launching an ecommerce site</a>.
      This will minimize the delay before your site is available on Google Search.
    </p>

<table>
<tbody>
<tr>
<td>
<b>Pros</b>
<p>
              None of your content is known ahead of launch, which may be important for your
              marketing campaign.
            </p>
</td>
<td>
<b>Cons</b>
<p>
              It can take longer for your site to get visibility in Google Search results and the
              Google Shopping tab.
            </p>
</td>
</tr>
</tbody>
</table>

<h2 id="home page-launch">
      Home page launch
    </h2>

<p>
      You can launch your site with only the home page accessible to Google. The home page might be
      a placeholder announcing your ecommerce website is coming soon with text describing your store.
    </p>

<p>
<b>Action</b>:
      <a href="https://support.google.com/webmasters/answer/9008080">Verify your site ownership</a>
      in advance, then proceed with the
      <a href="https://developers.google.com#steps">rest of the steps</a>
      once your products are available on your site.
    </p>

<table>
<tbody>
<tr>
<td>
<b>Pros</b>
<p>
              This approach allows you to register your store, drive awareness of your domain name,
              and start allowing others to link to your site. It also means when you launch, your
              store name can be found on Google Search, even if your products aren't available yet.
            </p>
</td>
<td>
<b>Cons</b>
<p>
              The detailed information won't be available in Google Search and the Shopping tab until
              your entire site is launched and Google is able to crawl and index it.
            </p>
</td>
</tr>
</tbody>
</table>

<h2 id="products-unavailable">
      Launch without product availability
    </h2>

<p>
      You can choose to launch the full site, but disable the ability to make a purchase until you
      are ready to fulfill orders. For example, you could mark products as out of stock. This will
      allow all of your site content, including products, to be indexed. Consider including a
      message on each page indicating the official launch date of the site.
    </p>

<aside><b>Caution</b>:
      Don't disable add-to-cart functionality as a way to stopping users from purchasing products.
      Google may use add-to-cart as a part of verifying the final price details, including tax and
      shipping costs.
    </aside>

<p>
<b>Actions</b>:
      <a href="https://developers.google.com#steps">Do all of the steps to launching your ecommerce site</a>, but provide product
      data to Google Merchant Center with stock marked as unavailable for purchase using the
      <a href="https://support.google.com/merchants/answer/6324486"><code>excluded_destination</code> attribute</a>.
      This allows any product data loading verification issues to be identified earlier,
      without your products appearing as available in destinations such as Google Shopping.
    </p>

<table>
<tbody>
<tr>
<td>
<b>Pros</b>
<p>
              Your content is indexed as soon as you launch your site.
            </p>
</td>
<td>
<b>Cons</b>
<p>
              Your site will seem live to customers, but they will be unable to place orders. We
              recommend that you make it clear to shoppers that the site has not yet been fully
              launched to avoid unhappy customers, as they cannot complete a purchase transaction.
            </p>
</td>
</tr>
</tbody>
</table>

<h2 id="soft-launch">
      Soft Launch
    </h2>

<p>
      Another approach is to enable all aspects of the site as soon as they are production ready.
      You could then hold a marketing launch at a later time. This could be turned into a "sneak
      peek" event, making shoppers feel special that they discovered the site before it is
      officially live.
    </p>

<p>
<b>Actions</b>:
      <a href="https://developers.google.com#steps">Do all of the steps to launching an ecommerce site</a> as soon as the site goes live.
    </p>

<table>
<tbody>
<tr>
<td>
<b>Pros</b>
<p>
              This approach has the advantage of simplicity. The site is also fully live, allowing
              real user testing at lower traffic levels.
            </p>
</td>
<td>
<b>Cons</b>
<p>
              Your site may be promoted or referenced by users on social media, drawing attention to
              your site before your planned launch.
            </p>
</td>
</tr>
</tbody>
</table>

<devsite-hats-survey></devsite-hats-survey>
