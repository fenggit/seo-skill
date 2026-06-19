---
source: "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes"
title: "How to move a site"
last_updated: "2026-06-17 UTC"
fetched_at: "2026-06-19"
---

# How to move a site

> Source: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
> Last updated: 2026-06-17 UTC
> Fetched: 2026-06-19

<p>
  This document describes how to change the URLs of existing pages on your site while minimizing
  negative impact on your Google Search results. Examples of this kind of site move include:
</p>

<ul>
<li>URL changes from <code>HTTP</code> to <code>HTTPS</code>.</li>
<li>
    Domain name changes such as <code>example.com</code> to <code>example.net</code> or merging
    multiple domains or hostnames.
  </li>
<li>
    URL paths changes: <code>example.com/page.php?id=1</code> to
    <code>example.com/widget</code>, or <code>example.com/page.html</code> to
    <code>example.com/page.htm</code></li>
</ul>

<aside>
<b>Not changing the URLs?</b> If you are making infrastructure changes such as changing your
  hosting,
  <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes">start here instead</a>.
</aside>

<h2 id="overview">Overview</h2>

<ol>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes#general_recommendations_for_site_moves"><b>General best practices for site moves</b></a>.
    Know what to expect, and how it might affect your users and rankings. If moving from HTTP
    to HTTPS, review the
    <a href="https://web.dev/articles/enable-https">best practices for HTTPS</a>.
  </li>
<li><a href="https://developers.google.com#prepare-new-site"><b>Prepare the new site</b></a> and test it thoroughly.</li>
<li>
<a href="https://developers.google.com#prepare-url-mapping"><b>Prepare a URL mapping</b></a> from the current URLs to
    their corresponding new format.</li>
<li>
<a href="https://developers.google.com#start-site-move"><b>Start the site move</b></a> by configuring the server to
    redirect from the old URLs to the new ones.</li>
<li><a href="https://developers.google.com#monitor"><b>Monitor the traffic</b></a> on both the old and new URLs.</li>
</ol>

<h2 id="general_recommendations_for_site_moves">
  General best practices for site moves
</h2>

<ul>
<li>
<b>Split your move into smaller steps, if that makes sense for your site.</b><br/>
    If your site is large and it's technically possible, we recommend initially moving just a
    piece of the site to test any effects on traffic and search indexing. After that you can
    move the rest of your site all at once or in chunks. When choosing the initial test section
    of the site, pick a section that changes less frequently and isn't significantly affected by
    frequent or unpredictable events. Also keep in mind that while moving just one section is a
    great way to test your move, it's not necessarily representative of a whole site move when
    it comes to Search. The more pages that you move, the more likely you'll encounter
    additional problems to solve. Careful planning can minimize problems.
  </li>
<li>
<b>Change only one thing at a time</b><br/>
    Plan your changes to your site one after the other, not everything at the same time. For
    example, if you want to move your site to a new domain name, change your content management
    system (CMS), and update your site to use a new layout, do them one at a time: move to a new
    domain, then change your site's layout.
  </li>
<li>
<b>Time your move to coincide with lower traffic, if possible.</b><br/>
    If your traffic is seasonal or dips on certain weekdays, it makes sense to move your site
    during the recurring traffic dips. This means that fewer people will be affected by
    potential issues that can happen during the site move, and more of your server's resources
    can be dedicated to Googlebot crawling your site.
  </li>
<li>
<b>Expect temporary fluctuation in site ranking during the move.</b><br/>
    With any significant change to a site, you may experience ranking fluctuations while
    Google recrawls and reindexes your site. As a general rule, a medium-sized website can
    take a few weeks for most pages to move in our index; larger sites can take longer. The
    speed at which Googlebot and our systems discover and process moved URLs largely depends on
    the number of URLs and your server speed.
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">Submitting a sitemap</a> can
    help make the discovery process quicker, and it's fine to move your site in sections.
  </li>
<li>
<b>Don't worry about link credit.</b><br/>
<code>301</code> and
    <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects#permanent-server-side-redirects">other permanent redirects</a>
    don't cause a loss in
    <a href="https://wikipedia.org/wiki/PageRank">PageRank</a>.
  </li>
<li>
<b>Make use of Search Console.</b><br/>
    Search Console is your friend, especially during a site move. Verify data for each property
    separately in Search Console. Use the
    <a href="https://support.google.com/webmasters/answer/7440203">Index Status report</a>
    for a broad look. Use the
    <a href="https://support.google.com/webmasters/answer/7451001">Sitemaps report</a>
    to view how many URLs submitted in a sitemap have been indexed.
  </li>
<li>
<b>Be patient, give it time</b><br/>
    To consider a site move complete, Googlebot will have to visit every URL on your old and new
    site at least once. There are no fixed crawl frequencies; how fast Googlebot crawl depends
    on the size of your site, and the speed of crawling that's possible. The move takes place on
    a per-URL basis.
  </li>
</ul>

<h2 id="prepare-new-site">Prepare the new site</h2>

<p>
  The details of site preparation vary for each site move, but typically you'll do one or more
  of the following:
</p>

<ul>
<li>
<b>Set up the CMS</b> (preferably the same as the old site used) and import the content from
    the old site.
  </li>
<li>
<b>Transfer images and downloads</b> (such as PDF documents) that you host.<br/>
    These might already be getting traffic from Google Search or links, and it's useful to tell
    users and Googlebot about their new location.
  </li>
<li>
<b>For a move to HTTPS</b>, get and configure the required TLS certificates on your server.
  </li>
<li>
<p>
<b>Set up a robots.txt for your new site</b> and make sure the rules in the new site's
      robots.txt file correctly reflect the parts you want blocked from crawling.
    </p>
<p>
      Note that some site owners block all crawling while in development. If you follow this
      strategy, make sure you prepare what the robots.txt file should look like once the site
      move starts. Likewise, if you use <code>noindex</code> rules during development, prepare a
      list of URLs from which you'll remove the <code>noindex</code> rules when you start the
      site move.
    </p>
</li>
<li>
<p>
<b>Provide errors for deleted or merged content</b> if you're not moving to the new site
      all your old content, make sure those URLs correctly return an HTTP <code>404</code> or
      <code>410</code> error response code on the new site.
    </p>
</li>
<li>
<p>
<b>Ensure correct Search Console settings</b> that may help with the site move.
    </p>
<p>
      If you haven't already,
      <a href="https://support.google.com/webmasters/answer/9008080">verify</a>
      both the old and new sites in Search Console. Be sure to verify all variants of both the
      old and new sites. For example, verify <code>www.example.com</code> and
      <code>example.com</code>, and include both the HTTPS and HTTP site variants if you use
      HTTPS URLs. Do this for both old and new sites.
    </p>
<ul>
<li>
<p><b>Review the Search Console verification</b></p>
<p>
          Make sure your Search Console verification will continue to work after the site move.
          If you're using a different method of verification, keep in mind that verification
          tokens may be different when the URL changes.
        </p>
<p>
          If you're using the
          <a href="https://support.google.com/webmasters/answer/9008080#html_verification">HTML file method</a>
          to verify ownership of your site in Search Console, make sure you don't forget to
          include your current verification file in your new copy of the site.
        </p>
<p>
          Likewise, if you verify ownership with an include file that references the
          <a href="https://support.google.com/webmasters/answer/9008080#meta_tag_verification"><code>meta</code> tag</a>
          or
          <a href="https://support.google.com/webmasters/answer/9008080#google_analytics_verification">Google Analytics</a>
          to verify ownership, ensure the new CMS copy includes these as well.
        </p>
</li>
<li>
<p>
<b>Review any configured settings in Search Console</b> that you may have made for the
          old site, and  make sure the new site's settings are updated to reflect those changes
          as well. For example:
        </p>
<ul>
<li>
<a href="https://support.google.com/webmasters/webmasters/answer/48620">Crawl rate</a>:
            Set the crawl rate to "Let Googlebot determine" for both the old and new site.
          </li>
<li>
<a href="https://support.google.com/webmasters/webmasters/answer/2648487">Disavowed backlinks</a>:
            If you've uploaded a file to disavow links on your old site, we recommend that you
            re-upload it again using the Search Console account of the new site.
          </li>
</ul>
</li>
<li>
<p>
<b>Clean up your recently purchased domain</b>; you'll want to make sure it's clean of
          any outstanding issues from the previous owner. Check the following settings:
        </p>
<ul>
<li>
<a href="https://support.google.com/webmasters/answer/9044175">Manual action</a>
            for previous spam. If there are any manual actions applied to the new site, address
            any problems listed there and file a
            <a href="https://support.google.com/webmasters/answer/35843">reconsideration request</a>.
          </li>
<li>
<a href="https://support.google.com/webmasters/answer/9689846">Removed URLs</a>.
            Make sure that there aren't any URL removals left over from the previous owner,
            especially a site-wide URL removal.
          </li>
</ul>
</li>
</ul>
</li>
<li>
<p>
<b>Use web analytics</b> to analyze usage on both the old and new sites. Web
      analytics software can help with this. Typically, web analytics configuration consists of
      a piece of JavaScript embedded in your pages. The details for tracking different sites
      varies depending on your analytics software and its logging, processing, or filtering
      settings. Check with your analytics software provider for help. Additionally, if you have
      been planning to make any configuration changes to your analytics software, now is a good
      time. If you use Google Analytics, consider creating a new profile for your new site if
      you want clean separation in your content reports.
    </p>
</li>
<li>
<b>Ensure that your server has enough computing resources</b>: after a migration, Google
    will temporarily crawl your new site more heavily than usual. This is because your site
    redirects traffic from the old to the new site, and any crawls of the old site will be
    redirected to the new site, in addition to any other crawling. Ensure that your new site has
    sufficient capacity to handle the increased traffic from Google. If your site is
    particularly large, get in touch with your hosting providers and give them a heads-up about
    the site move you're planning.
  </li>
</ul>

<h2 id="prepare-url-mapping">Prepare URL mapping</h2>

<p>
  It's important to map your old site's URLs to the URLs for the new site. This section
  describes a number of general approaches you can take to correctly assess the URLs on your two
  sites and facilitate mapping. The exact details of how you generate this mapping will vary
  depending on your current website infrastructure and the details of the site move.
</p>

<h3 id="determine-your-current-urls">Determine your old URLs</h3>

<p>
    In the simplest of site moves, you may not need to generate a list of your old URLs. For
    example, you could use a wildcard server-side redirect if you're changing your site's domain
    (for example, moving from <code>example.com</code> to <code>example.net</code>).
</p>

<p>
  In more complex site moves, you will need to generate a list of old URLs and map them to their
  new destinations. How you get a listing of old URLs depends on your current website's
  configuration, but here are some handy tips:
</p>

<ul>
<li>
<b>Start with your important URLs</b>. To find them:
    <ul>
<li>
        Look in your <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">sitemaps</a>
        because it's likely your most important URLs have been submitted in Search Console
        that way
      </li>
<li>
        Check your server logs or analytics software for the URLs that get the most traffic
      </li>
<li>
        Check the
        <a href="https://support.google.com/webmasters/answer/9049606">Links to your site feature</a>
        in Search Console for pages that have internal and external links
      </li>
</ul>
</li>
<li>
<b>Use your content management system,</b> which can typically provide a straightforward way to
    get a listing of all URLs that host content.
  </li>
<li>
<b>Check your server logs</b> for URLs that were visited at least once recently. Pick a
    time period that makes sense for your site, keeping in mind seasonal variation of traffic.
  </li>
<li>
<b>Include images and videos</b>—Make sure that you include URLs of embedded content in
    your site move plans: videos, images, JavaScript, and CSS files. These URLs need to be
    moved in the same way as all other content on your website.
  </li>
</ul>

<h3 id="create-a-mapping-of-old-to-new-urls">Create a mapping of old to new URLs</h3>

<p>
  Once you have the listing of old URLs, decide where each one should redirect to. How you store
  this mapping depends on your servers and the site move. You might use a database, or configure
  some URL rewriting rules on your system for common redirect patterns.
</p>

<h3 id="update-url-annotations">Update all URL details on the new site</h3>

<p>
  Once you have your URL mapping defined, you'll want to do three things to get the pages ready
  for receiving traffic.
</p>

<ol>
<li>
<b>Update annotations</b> to point to the new URLs in the HTML or sitemaps entry for each
    page:
    <ol>
<li>
        Each new URL should have a self-referencing
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls"><code>rel="canonical" &lt;link&gt;</code></a> tag.
      </li>
<li>
        If the site you moved has multilingual or multinational pages annotated using
        <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>rel-alternate-hreflang</code> annotations</a>,
        be sure to update the annotations to use the new URLs.
      </li>
</ol>
</li>
<li>
<b>Update internal links.</b><br/>
    Change the internal links on the new site from the old URLs to the new URLs. You can use the
    mapping generated earlier to help find and update the links as needed.
  </li>
<li>
<b>Save the following lists for your final move</b>:<br/>
<ul>
<li>
        A sitemap file containing the new URLs in the mapping. See our documentation about
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">building a sitemap</a>.
      </li>
<li>
        A list of sites linking to your old URLs. You can find the
        <a href="https://support.google.com/webmasters/answer/9049606">links to your site</a>
        in Search Console.
      </li>
</ul>
</li>
</ol>

<h3 id="a-note-about-redirects">Plan your redirect strategy</h3>

<p>
  Once you have a mapping and your new site is ready, the next step is to plan your redirect
  strategy. We recommend server side
  <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects">permanent redirects</a>
  from the old URLs to the new URLs as you indicated in your mapping. Check with your server
  administrator (or hosting company) about what kind of server side redirects you can
  technically do. It might be redirect rules in your <code>.htaccess</code> files if your server
  is using <a href="https://httpd.apache.org/">Apache HTTP server</a> or
  redirect functions in your CMS.
</p>

<p>
  If none of the server side redirect setups are possible, you can fall back to client side
  redirects as a last resort.
</p>

<p><b>Decide how you will move your site</b> – all at once, or in sections:</p>

<ul>
<li>
<b>Small or medium sites:</b> We recommend moving all URLs on your site simultaneously
    instead of moving one section at a time. This helps users interact with the site better in
    its new form, and helps our algorithms detect the site move and update our index faster.
  </li>
<li>
<b>Large sites:</b> You can choose to move larger sites one section at a time. This can make
    it easier to monitor, detect, and fix problems faster.
  </li>
</ul>

<p>Keep in mind the following:</p>

<ul>
<li>
<b>Use server side permanent redirects</b> if technically possible. Although Googlebot
    supports
    <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects">several kinds of redirects</a>, we
    recommend that you use HTTP permanent redirects if possible, such as <code>301</code> and
    <code>308</code>.
  </li>
<li>
<b>Avoid chaining redirects.</b> While Googlebot can
    <a href="https://developers.google.com/crawling/docs/troubleshooting/http-status-codes#3xx-redirection">follow up to 10 hops</a>
    in a "chain" of  multiple redirects (for example, Page 1
    &gt; Page 2
    &gt; Page 3), we advise redirecting to the final
    destination directly. If this is not possible, keep the number of redirects in the chain
    low, ideally no more than 3 and fewer than 5. Chaining redirects adds latency for users,
    and not all user agents and browsers support long redirect chains.
  </li>
</ul>

<h2 id="start-site-move">Start the site move</h2>

<p>
  Once the URL mapping is accurate and you finalized the plan for how you're going to
  redirect, you're ready to move.
</p>

<ol>
<li>
<b>Implement or turn on the redirects</b>: depending on your redirect
    strategy, this might mean you push an update to your server configuration files or you
    update your CMS, likely with custom code.
    <aside>
<b>Avoid irrelevant redirects</b>
<p>
        Don't redirect many old URLs to one irrelevant single URL destination, such as the home page of the
        new site. This can confuse users and might be treated as a
        <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#soft-404-errors"><code>soft 404</code> error</a>.
        However, if you have consolidated content previously hosted on multiple pages to a new
        single page, you can redirect the older URLs to that new, consolidated page.
      </p>
</aside>
</li>
<li>
<b>
      Check the <code>rel="canonical"</code> <code>link</code> annotations and
      <code>robots</code> <code>meta</code> rules:
    </b>
    Once the redirects are active, ensure that the <code>rel="canonical"</code>
<code>link</code> annotations on the new site are using the new URLs. Similarly, if you
    added <code>noindex</code> <code>robots</code> <code>meta</code> rules to the new site to
    avoid prematurely indexing the new URLs, make sure to update them.
  </li>
<li>
<b>Test the redirects.</b> You can use the
    <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
    for testing individual URLs, or command line tools or scripts to test large numbers or URLs.
  </li>
<li>
<b>
      Submit a
      <a href="https://support.google.com/webmasters/answer/9370220">Change of Address</a>
      in Search Console for the old site</b>.
    <aside>
<b>For HTTP to HTTPS migrations</b>: If you're moving your site from HTTP to HTTPS, you don't need to use the
      <b>Change of Address</b> tool.
    </aside>
<aside>
<b>For domain migrations</b>: If you're moving your site from one domain to another, make sure to
      submit <b>Change of Address</b> requests for all subdomains and the www and non-www variants of the
      old domain name (for example, from <code>en.example.com</code>, <code>www.example.com</code>,
      and <code>example.com</code> to <code>new-example.net</code>), even if you're not actively
      using these variants. Ensure that you have all of these variants verified in Search Console.
    </aside>
</li>
<li>
<p>
<b>Keep the redirects for as long as possible</b>, generally at least 1 year.
      This timeframe allows Google to transfer all signals to the new URLs, including recrawling
      and reassigning links on other sites that point to your old URLs.
    </p>
<p>
      From users' perspective, consider keeping redirects indefinitely. However, redirects are
      slow for users, so try to update your own links and any high-volume links from other
      websites to point to the new URLs.
    </p>
</li>
<li>
<b>Submit the new sitemap in Search Console</b>. This will help Google learn about the new
    URLs. At this point you can remove your old sitemap, since Google will use the new sitemap
    going forward.
  </li>
</ol>

<p>
  The time it takes Googlebot and our systems to discover and process all URLs in the site
  move depends on how fast your servers are and how many URLs are involved. As a general rule,
  a small to medium-sized website can take a few weeks for most pages to move, and larger sites
  take longer. The speed at which Googlebot and our systems discover and process moved URLs
  depends on the number of URLs and the server speed.
</p>

<aside>
  Note that the visibility of your content in Search may fluctuate temporarily during the move.
  This is normal and a site's rankings will settle down over time.
</aside>

<h3 id="update-incoming-links">Update links</h3>

<p>
  Immediately after the site move is started, try to update as many links as possible to improve
  the user experience and reduce your server load. These include:
</p>

<ul>
<li>
    Internal links: based on the URL mapping you previously created, replace all URLs that
    pointed to your own pages.
  </li>
<li>
    External links: Try to contact the sites in the saved list of sites linking to your current
    content, asking them to update their links to your new site. Consider prioritizing your
    efforts by the number of inbound visits for each link.
  </li>
<li>Profile links such as from Facebook, Twitter, and LinkedIn.</li>
<li>Ad campaigns to point to the new landing pages.</li>
</ul>

<h2 id="monitor">Monitor traffic</h2>

<p>
  Once you've started the site move, monitor how the user and crawler traffic changes on the new
  site and also the old site. Ideally the traffic on the old site will go down, while on the new
  site the traffic goes up. You can monitor user and crawler activity on the sites with
  <a href="https://search.google.com/search-console/">Search Console</a>
  and other tools.
</p>

<h3 id="search-console">Use Search Console to monitor traffic</h3>

<p>Many features of Search Console help you monitor a site move, including:</p>

<ul>
<li>
<a href="https://search.google.com/search-console/sitemaps">Sitemaps</a>:
    Submit the two sitemaps you saved earlier from the mapping. Initially, the sitemap
    containing the new URLs would have zero pages indexed, while the sitemap of the old URLs
    would have many pages indexed. Over time the number of pages indexed from the old URLs
    sitemap would drop to zero with a corresponding increase of indexing of the new URLs. Note
    that Search Console may show warnings for the sitemap that contains the old URLs about the
    URLs redirecting; this is normal and you can ignore these warnings: you are, in fact, moving
    to new URLs after all.
  </li>
<li>
<a href="https://search.google.com/search-console/index">Index Coverage report</a>:
    The graphs would reflect the site move, showing a drop in indexed URL counts on the old site
    and an increase of indexing on the new site. Check regularly for any unexpected crawl
    errors.
  </li>
<li>
<a href="https://search.google.com/search-console/performance/search-analytics">Search queries</a>:
    As more pages of the new site get indexed and start ranking, the search queries
    reports would start showing the URLs on the new site getting search impressions and clicks.
  </li>
</ul>

<h3 id="use-other-tools-to-monitor-traffic">Use other tools to monitor traffic</h3>

<p>
  Keep an eye on your server access and error logs. In particular, check for crawling by
  Googlebot, any URLs that unexpectedly return HTTP error status codes, and normal user traffic.
</p>

<p>
  If you installed any web analytics software on your site, or if your CMS provides analytics,
  it's also recommended that you review traffic this way so that you can see the progress of
  traffic from your old to new site. In particular, Google Analytics offers real-time reporting,
  and this is a handy feature to use during the initial site move phase. You should expect to
  see traffic drop on the old site and rise on the new site.
</p>

<h2 id="more-resources">More resources</h2>

<p>
  Site migrations can be overwhelming and complicated, so there are lots of takes on how to
  proceed. We found
  <a href="https://www.aleydasolis.com/en/search-engine-optimization/seo-for-web-migrations/">Aleyda Solis' site migration checklists</a>
  particularly useful, and also the
  <a href="https://www.screamingfrog.co.uk/how-to-use-the-seo-spider-in-a-site-migration/">Screaming Frog tool guide</a> for site migrations.
</p>

<p>
<b>If you're stuck at any point, look for help on Google Search Central.</b><br/>
  There is plenty of good advice on
  <a href="https://developers.google.com/search/help">our help page</a> and specific cases answered in
  our
  <a href="https://support.google.com/webmasters/community">user forums</a>.
  If you can't find an answer, you can ask a question to one of our Google Search specialists
  during our
  <a href="https://developers.google.com/search/help/office-hours">SEO office hours</a>.
</p>

<h2 id="troubleshooting">Troubleshooting your site move</h2>

<p>
  Here are some common mistakes when migrating a site with URL changes (including HTTP to
  HTTPS). These mistakes can prevent your new site from being indexed completely.
</p>

<table>
<tbody>
<tr><th>Common mistakes</th></tr>
<tr>
<td><h3 id="noindex-or-robots.txt-blocks"><code>noindex</code> or robots.txt blocks</h3></td>
<td>
<p>
          Don't forget to remove any <code>noindex</code> or robots.txt blocks that were only
          needed for the migration.
        </p>
<p>
          It's fine if you don't have a robots.txt file on your site, but be sure to return a
          proper <code>404</code> HTTP status code if the robots.txt file doesn't exist.
        </p>
<p><b>To test:</b></p>
<ul>
<li>
            Examine your robots.txt file in your HTTPS site and see if anything needs to be
            changed.
          </li>
<li>
            Use the
            <a href="https://support.google.com/webmasters/answer/9012289">URL inspection tool</a>
            for any pages that seem to be missing from Google in the new site.
          </li>
</ul>
</td>
</tr>
<tr>
<td><h3 id="incorrect-redirects">Incorrect redirects</h3></td>
<td>
<p>
          Check your redirects from the old site to the new one. We frequently see people
          redirecting to the wrong (non-existent) URLs on the new site.
        </p>
<p>
          You can use Search Console to see if there are an unusually high number of "Not found"
          errors reported, or you can use other tools such as
          <a href="https://www.screamingfrog.co.uk/seo-spider/">Screaming Frog</a>
          to crawl your own site and see if the redirects work as expected.
        </p>
</td>
</tr>
<tr>
<td><h3 id="other-crawl-errors">Other crawl errors</h3></td>
<td>
<p>
          Examine the <a href="https://search.google.com/search-console/index">Index Coverage report</a>
          for a spike in other errors on your new site during migration events.
        </p>
</td>
</tr>
<tr>
<td><h3 id="insufficient-server-capacity">Insufficient server capacity</h3></td>
<td>
<p>
          After a migration, Google will crawl your new site more heavily than usual. This is
          because your site redirects traffic from the old to the new site, and any crawls of
          the old site will be redirected to the new site, in addition to any other crawling.
          Ensure that your site has sufficient capacity to handle the increased traffic from
          Google.
        </p>
</td>
</tr>
<tr>
<td><h3 id="not-updating-sitemaps">Not updating sitemaps</h3></td>
<td><p>Be sure that your sitemaps are all updated with the new URLs.</p></td>
</tr>
</tbody>
</table>

<devsite-hats-survey></devsite-hats-survey>
