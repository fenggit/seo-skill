---
source: "https://developers.google.com/search/docs/crawling-indexing/pause-online-business"
title: "Temporarily pause or disable a website"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Temporarily pause or disable a website

> Source: https://developers.google.com/search/docs/crawling-indexing/pause-online-business
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
    If you're unable to fulfill orders or many of your products out of stock, you may be considering
    temporarily closing your online business. If the situation is temporary, meaning you expect to
    be able to sell products in the coming weeks or months, we recommend that you take action that
    preserves as much of your site's standing in Search as possible. This guide explains how you
    can safely pause your online business.
  </p>

<h2 id="limit-site">
    Limit your site's functionality (recommended)
  </h2>

<p>
    If your situation is temporary and you plan to reopen your online business, we recommend that
    you keep your site online and limit the functionality. This is the recommended approach since
    it minimizes any negative effects on your site's presence in Search. People can still find your
    products, read reviews, or add wishlists so they can purchase at a later time. We recommend doing the
    following:
  </p>

<ul>
<li><b>Disable the cart functionality</b>: Disabling the cart functionality is the
      simplest approach, and doesn't change anything for your site's visibility in Search.</li>
<li><b>Display a banner or popup</b>: A banner or popup div on all pages including the
      landing page quickly makes the status clear to users. Mention any known and unusual delays,
      shipping times, pick-up or delivery options, so that users continue with the right
      expectations.
      To prevent the content in the banner or popup from being shown in a snippet in Search results,
      use the <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#data-nosnippet-attr"><code>data-nosnippet</code> HTML attribute</a>.
      Make sure to follow our
      <a href="https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials">guidelines
      on popups and banners</a>.</li>
<li><b>Update your structured data</b>: If your site uses structured data (for example,
      <a href="https://developers.google.com/search/docs/appearance/structured-data/product"><code>Product</code></a>,
      <a href="https://developers.google.com/search/docs/appearance/structured-data/book"><code>Book</code></a>,
      <a href="https://developers.google.com/search/docs/appearance/structured-data/event"><code>Event</code></a>), make sure to adjust it appropriately
      (reflecting the current product availability, or changing events to cancelled). If your business has a
      physical storefront, update <a href="https://developers.google.com/search/docs/appearance/structured-data/local-business">Local Business
      structured data</a> to reflect current opening hours.</li>
<li><b>Check your Merchant Center feed</b>: If you use Merchant Center, follow the
      <a href="https://support.google.com/merchants/answer/6324448">best practices for the
        availability attribute</a>.</li>
<li><b>Tell Google about your updates</b>: To ask Google to recrawl a
      limited number of pages (for example, the home page), use <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">Search Console</a>. For a larger number of pages (for example, all of your product
      pages), <a href="https://developers.google.com/search/docs/guides/submit-URLs">use sitemaps</a>.</li>
</ul>

<h2 id="disable-site">Not recommended: Disable the whole website
  </h2>

<aside><b>Warning</b>:  Google's systems are designed to be robust and
    to help websites recover from temporary issues. However, removing a site completely from
    Google's index is a significant change that can take quite some time to recover from. There's
    no fixed time for a recovery from a complete removal, and there's no mechanism to speed that
    up. This is why we strongly recommend limiting functionality instead of removing the site from
    Search.</aside>

<p>
    You may decide to disable the whole website. This is an extreme measure that should only be
    taken for a very short period of time (a few days at most), as it will otherwise have
    <b>significant effects</b> on the website in Search, even when implemented properly.
  </p>

<p>
    Make sure that you consider the following side effects of disabling your entire site:
  </p>

<ul>
<li>Your customers won't know what's happening with your
        business if they can't find your business online at all.</li>
<li>Your customers can't find or read first-hand information
        about your business and its   example, reviews, specs, repair guides, or manuals won't be
        findable. Third-party information may not be as correct or comprehensive as what you can
        provide. This often also affects future purchase decisions. </li>
<li>Knowledge Panels may lose information, like contact
        phone numbers and your site's logo.</li>
<li>Search Console verification will fail, and you will lose
        all access to information about your business in Search. Aggregate reports in Search Console
        will lose data as pages are
        dropped from the index.</li>
<li>Ramping back up after a prolonged period of time will be
        significantly harder if your website needs to be reindexed first. Additionally, it's
        uncertain how long this would take, and whether the site would appear similarly in Search
        afterwards.</li>
</ul>

<p>If you decide that you need to do this (again, <b>not recommended</b>), here are
      some options:</p>

<ul>
<li>If you need to urgently disable the site for 1-2 days, then return an informational
        error page with a <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503"><code>503</code>
        HTTP response status code</a> instead of all content. Make sure to follow the
        <a href="https://developers.google.com#best-practices-disabling-site">best practices for disabling a site</a>.</li>
<li>If you need to disable the site for a longer time, then provide an indexable home page as
        a placeholder for users to find in Search by using the <code>200</code> HTTP status code.</li>
<li>If you quickly need to hide your site in Search while you consider the options, you can
        <a href="https://support.google.com/webmasters/answer/9689846">temporarily remove a website from Search</a>.</li>
</ul>

<h3 id="best-practices-disabling-site">
      Best practices for disabling a site
    </h3>

<aside><b>Warning</b>: Keep in mind that it's not possible for
      Google's systems to refresh titles, descriptions, metadata, or structured data included on a
      website if a page returns a <code>503</code> HTTP response status code.</aside>

<p>
    While we don't recommend disabling your site, here are some best practices if you decide to do
    this:
  </p>

<ul>
<li>
Continue to allow crawling through the robots.txt file. <b>Don't return a <code>503</code> HTTP
      response status code for the robots.txt file because this blocks all crawling</b>.
    </li>
<li>
Confirm a <code>503</code> HTTP response status code locally by using
      <a href="https://curl.haxx.se/docs/manpage.html">curl</a> or a similar tool. For example:
    <devsite-code><pre>
curl -I -X GET "https://www.example.com/"
HTTP/1.1 503 Service Unavailable
Mime-Version: 1.0
Content-Type: text/html
(...)</pre></devsite-code>
</li>
<li>
To minimize the server-side and client-side load of a <code>503</code> error page, follow these best practices:
    <ul>
<li>Use the <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Retry-After"><code>retry-after</code>
        HTTP header</a> with a best effort date or duration.</li>
<li>Use static HTML.</li>
<li>Minimize off-page resources; use inline CSS stylesheets and base-64-encoded images.</li>
</ul>
</li>
<li>Give your users clear guidance on future steps within the content of the error page. This
      could include:
    <ul>
<li>Links to more information</li>
<li>The date when you expect the website to be online again, or when the information will be
        updated</li>
<li>How to contact customer service</li>
</ul>
</li>
<li>Don't disallow all crawling in the robots.txt file. Returning a valid robots.txt file that
      disallows all crawling may remove the website's content, and potentially its URLs, from Google
      Search.</li>
<li>Don't block the website by returning <code>403</code>, <code>404</code>, <code>410</code> HTTP status codes, or with a
      <code>noindex</code> robots <code>meta</code> tag or x-robots-tag HTTP header. This will remove the
      website's URLs from Google Search.</li>
<li>Don't use the temporary website removal tool in Search Console for closures. Doing so will
      make it impossible for users to find your website so that they can learn its status. Also,
      potential resellers or affiliates of your business's products may continue to be shown in
      Search.</li>
<li>Don't block your robots.txt file with a <code>503</code> HTTP response status code.</li>
</ul>

<div>
<h2 id="faqs">
      FAQs
    </h2>
<div>
<devsite-expandable>
<h3 id="what-if-i-only-close-the-site-for-a-few-weeks">
          What if I only close the site for a few weeks?
        </h3>
<div>
<div>
<p>
              Completely closing a site even for just a few weeks can have negative consequences on
              Google's indexing of your site. We recommend <a href="https://developers.google.com#limit-site">limiting the site
              functionality</a> instead. Keep in mind that users may also want to find information
              about your products, your services, and your company, even if you're currently not
              selling anything.
            </p>
</div>
</div>
</devsite-expandable>
</div>
<div>
<devsite-expandable>
<h3 id="what-if-i-want-to-exclude-all-non-essential-products">
          What if I want to exclude all non-essential products?
        </h3>
<div>
<div>
<p>
              That's fine. Make sure that people can't buy the non-essential products by
              <a href="https://developers.google.com#limit-site">limiting the site functionality</a>.
            </p>
</div>
</div>
</devsite-expandable>
</div>
<div>
<devsite-expandable>
<h3 id="can-i-ask-google-to-crawl-less-while-my-site-is-temporarily-closed">
          Can I ask Google to crawl less while my site is temporarily closed?
        </h3>
<div>
<div>
<p>
              Yes, you can <a href="https://developers.google.com/search/docs/guides/reduce-crawl-rate">reduce the Googlebot
              crawl rate</a>, though it's not recommended for most cases. This may have some impact
              on the freshness of your results in Search. For example, it may take longer for Search
              to reflect that all of your products are currently not available. On the other hand,
              if Googlebot's crawling causes critical server resource issues, this is a valid
              approach. We recommend setting a reminder for yourself to reset the crawl rate once
              you're ready to go back in business.
            </p>
</div>
</div>
</devsite-expandable>
</div>
<div>
<devsite-expandable>
<h3 id="how-do-i-get-a-page-indexed-or-updated-quickly">
          How do I get a page indexed or updated quickly?
        </h3>
<div>
<div>
<p>
              To ask Google to recrawl a limited number of pages (for example, the home page), use
              <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">Search Console</a>.
              For a larger number of pages (for example, all of your product pages),
              <a href="https://developers.google.com/search/docs/guides/submit-URLs">use sitemaps</a>.
            </p>
</div>
</div>
</devsite-expandable>
</div>
<div>
<devsite-expandable>
<h3 id="what-if-i-block-a-specific-region-from-accessing-my-site">
          What if I block a specific region from accessing my site?
        </h3>
<div>
<div>
<p>
              Google generally crawls from the US. If you block the US, Google Search won't be able
              to access your site at all. We don't recommend that you block an entire region from
              temporarily accessing your site; instead, we recommend <a href="https://developers.google.com#limit-site">limiting
              the site functionality</a> for that region.
            </p>
</div>
</div>
</devsite-expandable>
</div>
<div>
<devsite-expandable>
<h3 id="should-i-use-the-removals-tool-to-remove-out-of-stock-products">
          Should I use the <a href="https://support.google.com/webmasters/answer/9689846">Removals Tool</a>
          to remove out-of-stock products?
        </h3>
<div>
<div>
<p>
              No. If you do this, customers won't be able to find first-hand information about your
              products on Search, and there might still be third-party information for the product
              that may be incorrect or incomplete. It's better to still allow that page, and mark it
              out of stock. That way people can still understand what's going on, even if they can't
              purchase the item. If you remove the product from Search, people don't know why it's gone.
            </p>
</div>
</div>
</devsite-expandable>
</div>
</div>

<devsite-hats-survey></devsite-hats-survey>
