---
source: "https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes"
title: "Changing your hosting"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Changing your hosting

> Source: https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Follow this guide to minimize the impact of changing your site's hosting infrastructure on
  the site's performance in Google Search. A change in hosting infrastructure means switching
  hosting providers or moving to a content distribution network (CDN). This guide is only for
  migrations that don't affect the user-visible URL.
</p>

<aside>
<b>Changing the URLs?</b> If you're making visible URL changes, start with
  <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes">Site moves with URL changes</a>.
</aside>

<h2 id="overview">Overview</h2>

<ol>
<li>
<b><a href="https://developers.google.com#hosting-infrastructure">Prepare the new hosting infrastructure</a></b>.
    Upload your content to the new servers or configure your CDN and your origin servers, and
    test it.
  </li>
<li>
<b><a href="https://developers.google.com#start-site-move">Start the site move</a></b>. Change the DNS settings of your
    domain name to point to the new hosting infrastructure. This step is the actual site move
    step that starts the process of sending your traffic to the new infrastructure.
  </li>
<li>
<b><a href="https://developers.google.com#monitor">Monitor traffic</a></b>. Keep tabs on the traffic served by the old
    and new hosting.
  </li>
<li>
<b><a href="https://developers.google.com#shut-down-old-hosting">Shut down</a></b>. Shut down the old hosting
    infrastructure when you're confident that all users, including Googlebot, are receiving
    content correctly from the new infrastructure and no one is using the old infrastructure.
  </li>
</ol>

<h2 id="hosting-infrastructure">Prepare the new hosting infrastructure</h2>

<p>This section covers steps to take before you start the actual infrastructure move.</p>

<h3 id="copy-test-new-site">Copy and test your new site</h3>

<p>
  First, upload a copy of your site to your new hosting provider. What a "copy of your website"
  means depends entirely on your old content management platform; it may be actual HTML files
  that you replicate on your new hosting platform, or a database export that you have to
  import in the new location. Once you do that, verify that it works as expected by thoroughly
  testing all aspects of how your users interact with your site. Here are a few suggestions:
</p>

<ul>
<li>
<b>Create a testing environment</b>, perhaps with IP-restricted access, through which you
    test all of the features before the website goes live.
  </li>
<li>
<b>Open your new site in a web browser</b> and review all elements of your site: pages,
    images, forms, and downloads (such as PDF files).
  </li>
<li>
<b>Allow for public testing</b> with a temporary hostname for your new infrastructure (like
    <code>beta.example.com</code>) so you can test accessibility by browsers. A temporary
    hostname can help you test whether Googlebot can reach your site or not. To prevent
    accidentally letting the test site get indexed, add the
    <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code> <code>robots</code> rule</a>
    to the HTML or the HTTP headers of your pages.
  </li>
</ul>

<h3 id="check-googlebot-access">
  Check that Googlebot is able to access the new hosting infrastructure
</h3>

<p>
  If you don't already have a Search Console account,
  <a href="https://support.google.com/webmasters/answer/34592">create a new account</a>
  for your site to help you monitor Google access and traffic. If you created a temporary
  hostname for your new site, verify that property as well. Check that Googlebot can access your
  new infrastructure using the
  <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
  in Search Console.
</p>

<aside>
<b>Caution</b>: Check your firewall configuration or denial of service (DoS) protection. Make
  sure it does not block Googlebot's ability to reach the DNS or the hosting provider's servers.
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot#use-automatic-solutions">Learn how to verify Googlebot</a>.
</aside>

<h3 id="check-ttl">Lower the TTL value for your DNS records</h3>

<p>
  You can help make your site move go faster if you lower your site DNS records' TTL value,
  which will allow the new settings to propagate to ISPs faster. DNS settings are usually cached
  by ISPs based on the specified
  <a href="https://wikipedia.org/wiki/Time_to_live#DNS_records">Time to Live (TTL) setting</a>.
  Consider lowering the TTL to a conservative low value (for example, a few hours) at least a
  week in advance of the move to refresh DNS caches faster.
</p>

<h3 id="review-search-console">Review Search Console verification</h3>

<p>Make sure your Search Console verification will continue to work after the hosting move.</p>

<p>
  If you're using the
  <a href="https://support.google.com/webmasters/answer/9008080#html_verification">HTML file method</a>
  to verify ownership of your site in Search Console, make sure you don't forget to include your
  current verification file in your new copy of the site.
</p>

<p>
  Likewise, if you include in your content management system's (CMS) templates a
  <a href="https://support.google.com/webmasters/answer/9008080#meta_tag_verification"><code>meta</code> tag</a>
  or
  <a href="https://support.google.com/webmasters/answer/9008080#google_analytics_verification">Google Analytics</a>
  to verify ownership, ensure the new CMS copy includes these as well.
</p>

<h2 id="start-site-move">Start the move</h2>

<p>The move process is as follows.</p>

<ol>
<li>
<b>Remove any temporary blocks to crawling</b>. While building the new copy of a site, some
    site owners use a robots.txt file to disallow all crawling by Googlebot and other crawlers,
    or use <code>noindex</code> <code>meta</code> tags or HTTP headers to block indexing of
    content. Be sure to remove any such blocks from the new copy of the site when you're ready
    to start the move.
  </li>
<li>
<b>Update the DNS settings</b>. You start the move by updating the DNS records to point to
    the new hosting provider. Check with your DNS provider for how to do that.
  </li>
</ol>

<h2 id="monitor">Monitor traffic</h2>

<p>To monitor that your infrastructure change is going smoothly:</p>

<ul>
<li>
<b>Keep an eye on the server logs on both new and old servers.</b><br/>
    As DNS setting propagates and the site traffic moves, you'll notice a drop in traffic
    logged on the old servers and a corresponding increase in traffic on the new servers.
  </li>
<li>
<b>Use different public DNS checking tools.</b><br/>
    Check that different ISPs around the world are updating to your new DNS settings correctly.
  </li>
<li>
<b>Monitor crawling.</b><br/>
    Monitor the
    <a href="https://support.google.com/webmasters/answer/7440203">Index coverage</a>
    graphs in Search Console.
  </li>
</ul>

<h3 id="googlebot-crawl-rate">A note about Googlebot's crawl rate</h3>

<p>
  When you change hosting infrastructure, it's normal to see a temporary drop in Googlebot's
  crawl rate immediately after the launch, followed by a steady increase over the next few
  days, potentially to rates that may be higher than before the move.
</p>

<p>
  This fluctuation occurs because we determine crawl rate for a site based on many signals, and
  these signals change when your hosting changes. As long as Googlebot doesn't encounter any
  serious problems or slowdowns when accessing your new serving infrastructure, it will try to
  crawl your site as fast as necessary and possible.
</p>

<h2 id="shut-down-old-hosting">Shut down old hosting</h2>

<p>
  Check the server logs on the old provider and, once the traffic to the old provider reaches
  zero, you can shut down your old hosting infrastructure. This completes the hosting change.
</p>

<devsite-hats-survey></devsite-hats-survey>
