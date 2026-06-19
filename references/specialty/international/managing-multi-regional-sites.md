---
source: "https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites"
title: "Managing multi-regional and multilingual sites"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Managing multi-regional and multilingual sites

> Source: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>If your site offers different content to users in different languages, countries, or regions,
  you can optimize Google Search results for your site.</p>

<h2 id="whats-the-difference-between-multilingual-and-multi-regional">
  What's the difference between multilingual and multi-regional?
</h2>

<ul>
<li>A <i>multilingual</i> website is any website that offers content in more than
    one language. For example, a Canadian business with English and French versions of its site.
    Google Search tries to find pages that match the language of the searcher.</li>
<li>A <i>multi-regional</i> website is one that explicitly targets users in different
    countries. For example, a product manufacturer that ships to both Canada and the United States.
    Google Search tries to find the right locale page for the searcher.</li>
</ul>

<p>Some sites are both multi-regional and multilingual: for example, a site might have different
  versions for the USA and for Canada, and both French and English versions of the Canadian content.</p>

<h2 id="multilingual">Managing multilingual versions of your site</h2>

<p>If you have identical content in multiple languages on your site, here are some tips for
  helping users (and Google Search) find the right page:</p>

<h3 id="use-different-urls-for-different-language-versions">Use different URLs for different language versions</h3>

<p>Google recommends using different URLs for each language version of a page rather than using
  cookies or browser settings to adjust the content language on the page.</p>

<p>If you use different URLs for different languages, use
  <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code> annotations</a>
    to help Google Search results link to the correct language version of a page.</p>

<p>If you prefer to dynamically change content or reroute the user based on language settings,
  <b>be aware that Google might not find and crawl all your variations</b>. This is
  because the Googlebot crawler usually originates from the USA. In addition, the crawler sends
  HTTP requests without setting <code>Accept-Language</code> in the request header.</p>

<h3 id="tell-google-about-your-different-language-versions">Tell Google about your different language versions</h3>

<p><a href="https://developers.google.com/search/docs/specialty/international/localized-versions">Google supports several different
  methods for labeling language or region variants of a page</a>, including <code>hreflang</code> annotations
  and sitemaps. Mark your pages appropriately.</p>

<h3 id="make-sure-the-page-language-is-obvious">Make sure the page language is obvious</h3>

<p>Google uses the visible content of your page to determine its language. We don't use any
  code-level language information such as <code>lang</code> attributes, or the URL. You can help
  Google determine the language correctly by using a single language for content and navigation
  on each page, and by avoiding side-by-side translations.</p>

<p>Translating only the boilerplate text of your pages while keeping the bulk of your content in
  a single language (as often happens on pages featuring user-generated content) can create a
  bad user experience if the same content appears multiple times in search results with various
  boilerplate languages.</p>

<h3 id="let-the-user-switch-the-page-language">Let the user switch the page language</h3>

<p>If you have multiple versions of a page:</p>

<ul>
<li><b>Avoid automatically redirecting</b> users from one language version of a site to a
    different language version of a site. For example, don't redirect based on what you think the
    user's language may be. These redirections could prevent users (and search
    engines) from viewing all the versions of your site.</li>
<li><b>Consider adding hyperlinks to other language versions of a page</b>. That way
    users can click to choose a different language version of the page.</li>
</ul>

<h3 id="use-language-specific-urls">Use language-specific URLs</h3>

<p>It's fine to use localized words in the URL, or to use an
  <a href="https://en.wikipedia.org/wiki/Internationalized_domain_name">Internationalized Domain Name (IDN)</a>.
  However, be sure to use UTF-8 encoding in the URL (in fact, we recommend
  using UTF-8 wherever possible) and remember to escape the URLs properly when linking to them.</p>

<h2 id="geotargeting">Targeting site content to a specific country (geotargeting)</h2>

<p>You can target your website or parts of it to users in a single specific country that speaks
  a specific language. This can improve your page rankings in the target country, but at the
  expense of results in other locales or languages.</p>

<p><b>To geotarget your site</b> on Google:</p>

<ul>
<li><b>Page or site level:</b> Use <a href="https://developers.google.com#locale-specific-urls">locale-specific
    URLs for your site or page</a>.</li>
<li><b>Page level:</b>
<a href="https://developers.google.com/search/docs/specialty/international/localized-versions">Use <code>hreflang</code> or sitemaps</a>
    to tell Google which pages apply to which locations or languages.</li>
</ul>

<p>Remember that geotargeting isn't an exact science, so it's important to consider users who
  land on the "wrong" version of your site. One way to do this could be to show links on all
  pages for users to select their region and/or language of choice.</p>

<aside><b>Don't use IP analysis to adapt your content.</b> IP
  location analysis is difficult and generally not reliable. Furthermore, Google may not be
  able to crawl variations of your site properly. Most, but not all, Google crawls originate
  from the US, and we don't attempt to vary the location to detect site variations. Use one of
  the explicit methods shown here (<code>hreflang</code>, alternate URLs, and explicit links).</aside>

<h3 id="locale-specific-urls">Using locale-specific URLs</h3>

<p>Consider using a URL structure that makes it easy to geotarget your site, or parts of it, to
  different regions. The following table describes your options:</p>

<table>
<tbody>
<tr>
<th>
        URL structure options
      </th>
</tr>
<tr>
<td><b>Country-specific domain</b>
<p>
<code>example.de</code>
</p>
</td>
<td>
<table>
<tbody>
<tr>
<td>
<p><b>Pros:</b></p>
<ul>
<li>Clear geotargeting</li>
<li>Server location irrelevant</li>
<li>Easy separation of sites</li>
</ul>
</td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>Expensive (can have limited availability)</li>
<li>Requires more infrastructure</li>
<li>Strict ccTLD requirements (sometimes)</li>
<li>Can only target a single country</li>
</ul>
</td>
</tr>
</tbody>
</table>
</td>
</tr>
<tr>
<td><b>Subdomains with gTLD</b>
<p>
<code>de.example.com</code>
</p>
</td>
<td>
<table>
<tbody>
<tr>
<td>
<p><b>Pros:</b></p>
<ul>
<li>Easy to set up</li>
<li>Allows different server locations</li>
<li>Easy separation of sites</li>
</ul>
</td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>Users might not recognize geotargeting from the URL alone (is "de" the
                    language or country?)</li>
</ul>
</td>
</tr>
</tbody>
</table>
</td>
</tr>
<tr>
<td><b>Subdirectories with gTLD</b>
<p>
<code>example.com/de/</code>
</p>
</td>
<td>
<table>
<tbody>
<tr>
<td>
<p><b>Pros:</b></p>
<ul>
<li>Easy to set up</li>
<li>Low maintenance (same host)</li>
</ul>
</td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>Users might not recognize geotargeting from the URL alone</li>
<li>Single server location</li>
<li>Separation of sites harder</li>
</ul>
</td>
</tr>
</tbody>
</table>
</td>
</tr>
<tr>
<td><b>URL parameters</b>
<p>
<code>site.com?loc=de</code>
</p>
</td>
<td>
<table>
<tbody>
<tr>
<td>
                Not recommended.
              </td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>URL-based segmentation difficult</li>
<li>Users might not recognize geotargeting from the URL alone</li>
</ul>
</td>
</tr>
</tbody>
</table>
</td>
</tr>
</tbody>
</table>

<h3 id="how-does-google-determine-a-target-locale">How does Google determine a target locale?</h3>

<p>Google relies on a number of signals to determine the best target audience for a page:</p>

<ul>
<li>
<b>Country-code top-level domain names</b> (ccTLDs). These are tied to a specific country
    (for example .de for Germany, .cn for China), and therefore provide a strong signal to both
    users and search engines that your site is explicitly intended for a certain country. Some
    countries have restrictions on who can use ccTLDs, so be sure to do your research first. We
    also treat some vanity ccTLDs (such as .tv and .me) as gTLDs, as we've found that users and
    website owners frequently see these as being more generic than country-targeted. See
    <a href="https://developers.google.com#generic-domains">Google's list of gTLDs</a>.
  </li>
<li>
<a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><b><code>hreflang</code> statements</b></a>,
    whether in tags, headers, or sitemaps.
  </li>
<li>
<b>Server location (through the IP address of the server).</b> The server location
    is often physically near your users and can be a signal about your site's intended audience.
    Some websites use distributed content delivery networks (CDNs) or are hosted in a country
    with better webserver infrastructure, so it is not a definitive signal.
  </li>
<li>
<b>Other signals.</b> Other signals to identify the intended audience of your site can
    include local addresses and phone numbers on the pages, the use of local language
    and currency, links from other local sites, or signals from your
    <a href="https://www.google.com/business/">Business Profile</a>
    (where available).
  </li>
</ul>

<p><b>What Google <i>doesn't</i> do:</b></p>

<ul>
<li>Google crawls the web from different locations around the world. We do <b>not</b>
    attempt to vary the crawler source used for a single site in order to find any possible
    variations in a page. Therefore, make sure you explicitly tell Google about any locale or
    language variation that your site exposes, using one of the methods shown here (such as <code>hreflang</code>
    entries, ccTLDs, or explicit links).</li>
<li>Google <b>ignores</b> locational <code>meta</code> tags (like <code>geo.position</code> or
    <code>distribution</code>) or geotargeting HTML attributes.</li>
</ul>

<h2 id="dup-content">Handling duplicate pages with multilingual/multi-regional sites</h2>

<p>If you provide similar or duplicate content on different URLs in the same language as part of
  a multi-regional site (for instance, if both <code>example.de/</code> and <code>example.com/de/</code>
  show similar German language content), pick a preferred version and use the
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls"><code>rel="canonical"</code> element</a>
  and <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code></a>
  tags to make sure that the correct language or regional URL is served to searchers.</p>

<h3 id="generic-domains">Generic top-level domains</h3>

<p>
  Generic top-level domains (gTLDs) are domains that aren't associated with specific locations.
  If your site has a generic top-level domain such as .com, .org, or any of the following domains,
  and wants to target users in a particular geographic location, explicitly
  set a country target using one of the methods described previously.</p>

<p>Google treats the following top level domains as gTLDs:</p>

<ul>
<li>
<b>Generic Top Level Domains</b>: Unless ICANN lists a top-level domain as a
    <a href="https://www.iana.org/domains/root/db">country code top-level domain</a>
    (ccTLD), Google will treat any TLD that resolves through the IANA DNS root zone
    as a gTLD. <b>Examples:</b>
<ul>
<li>.com</li>
<li>.org</li>
<li>.edu</li>
<li>.gov</li>
<li>and many more...</li>
</ul>
</li>
<li>
<b>Generic regional top-level domains</b>: Although these domains are associated with a
    geographical region, they are generally treated as generic top-level domains (much like
    .com or .org):
    <ul>
<li>.eu</li>
<li>.asia</li>
</ul>
</li>
<li>
<b>Generic Country Code Top Level Domains (ccTLDs)</b>: Google treats some ccTLDs (such as
    .tv and .me) as gTLDs, as we've found that users and website owners frequently see these
    more generic than country-targeted. Here is a list of those ccTLDs (this list may change).
    <ul>
<li>.ad</li>
<li>.ai</li>
<li>.as</li>
<li>.bz</li>
<li>.cc</li>
<li>.cd</li>
<li>.co</li>
<li>.dj</li>
<li>.fm</li>
<li>.io</li>
<li>.la</li>
<li>.me</li>
<li>.ms</li>
<li>.nu</li>
<li>.sc</li>
<li>.sr</li>
<li>.su</li>
<li>.tv</li>
<li>.tk</li>
<li>.ws</li>
</ul>
</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
