---
source: "https://developers.google.com/search/docs/crawling-indexing/301-redirects"
title: "Redirects and Google Search"
last_updated: "2026-04-14 UTC"
fetched_at: "2026-06-19"
---

# Redirects and Google Search

> Source: https://developers.google.com/search/docs/crawling-indexing/301-redirects
> Last updated: 2026-04-14 UTC
> Fetched: 2026-06-19

<p>
  Redirecting URLs is the practice of resolving an existing URL to a different one, effectively
  telling your visitors and Google Search that a page has a new location. Redirects are
  particularly useful in the following circumstances:
</p>

<ul>
<li>
    You've moved your site to a new domain, and you want to make the transition as seamless as
    possible.
  </li>
<li>
    People access your site through several different URLs. If, for example, your home page can
    be reached in multiple ways (for instance, <code>https://example.com/home</code>,
    <code> http://home.example.com</code>, or <code>https://www.example.com</code>), it's a good
    idea to pick one of those URLs as your preferred
    (<a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#definition">canonical</a>)
    destination, and use redirects to send traffic from the other URLs to your preferred URL.
  </li>
<li>
    You're merging two websites and want to make sure that links to outdated URLs are redirected
    to the correct pages.
  </li>
<li>
    You removed a page and you want to send users to a new page.
  </li>
</ul>

<aside>
  If you're using a platform like Blogger or Shopify, the platform may already have built-in
  redirect solutions. Try searching for help articles (for example, search for "blogger
  redirects").
</aside>

<h2 id="overview-of-redirect-types">Overview of redirect types</h2>

<p>
  While your users generally won't be able to tell the difference between the different types of
  redirects, Google Search uses certain types of redirects as a signal that the redirect target
  should be canonical. Choosing a redirect depends on how long you expect the redirect will be in
  place and what page you want Google Search to show in search results:
</p>

<ul>
<li>
<b>Permanent redirects</b>: Show the new redirect target in search results.
  </li>
<li>
<b>Temporary redirects</b>: Show the source page in search results.
  </li>
</ul>

<p>
  The following table explains the various ways you can use to set up permanent and temporary
  redirects, ordered by how likely Google is able to interpret correctly (for example, a server
  side redirect has the highest chance of being interpreted correctly by Google). Choose the
  redirect type that works for your situation and site:
</p>

<table>
<tr>
<th>Redirect types</th>
</tr>
<tr>
<td>Permanent</td>
<td>
<p>
        Googlebot follows the redirect, and the indexing pipeline uses the redirect as a signal that
        the redirect target should be
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#definition">canonical</a>.
      </p>
<aside>
        Use permanent redirects when you're sure that the redirect won't be reverted.
      </aside>
<table>
<tr>
<td><code>HTTP 301 (moved permanently)</code></td>
<td>
<p>
              Set up <a href="https://developers.google.com#serverside">server-side redirects</a>.
            </p>
</td>
</tr>
<tr>
<td><code>HTTP 308 (moved permanently)</code></td>
</tr>
<tr>
<td><code>meta refresh</code> (0 seconds)</td>
<td>
<p>
              Set up <a href="https://developers.google.com#metarefresh"><code>meta refresh</code> redirects</a>.
            </p>
</td>
</tr>
<tr>
<td>HTTP refresh (0 seconds)</td>
</tr>
<tr>
<td>JavaScript <code>location</code></td>
<td>
<p>
              Set up <a href="https://developers.google.com#jslocation">JavaScript redirects</a>.
            </p>
<aside>
              Only use JavaScript redirects if you can't do server-side or <code>meta refresh</code>
              redirects.
            </aside>
</td>
</tr>
<tr>
<td>Crypto redirect</td>
<td>
<p>
              Learn more about
              <a href="https://developers.google.com#cryptoredirects">crypto redirects</a>.
            </p>
<aside>
              Don't rely on crypto redirects for letting search
              engines know that your content has moved unless you have no other choice.
            </aside>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td>Temporary</td>
<td>
<p>
        Googlebot follows the redirect, but the indexing pipeline doesn't use the redirect as a
        signal that the redirect target should be canonical. The target page might still be indexed
        if other canonicalization signals are present.
      </p>
<table>
<tr>
<td><code>HTTP 302 (found)</code></td>
<td>
<p>
              Set up <a href="https://developers.google.com#serverside">server-side redirects</a>.
            </p>
</td>
</tr>
<tr>
<td><code>HTTP 303 (see other)</code></td>
</tr>
<tr>
<td><code>HTTP 307 (temporary redirect)</code></td>
</tr>
<tr>
<td><code>meta refresh</code> (more than 0 seconds)</td>
<td>
<p>
              Set up <a href="https://developers.google.com#metarefresh"><code>meta refresh</code> redirects</a>.
            </p>
</td>
</tr>
<tr>
<td><code>HTTP refresh</code> (more than 0 seconds)</td>
</tr>
</table>
</td>
</tr>
</table>

<h2 id="serverside">Server-side redirects</h2>

<p>
  Setting up server-side redirects requires access to the server configuration files (for
  example, the <code>.htaccess</code> file on Apache) or setting the redirect headers with
  server-side scripts (for example, PHP). You can create both permanent and temporary redirects
  on the server side.
</p>

<h3 id="permanent-server-side-redirects">Permanent server-side redirects</h3>

<p>
  If you need to change the URL of a page as it is shown in search engine results, we recommend
  that you use a permanent server-side redirect whenever possible. This is the best way to
  ensure that Google Search and people are directed to the correct page. The <code>301</code>
  and <code>308</code> status codes mean that a page has permanently moved to a new location.
</p>

<h3 id="temporary-server-side-redirects">Temporary server-side redirects</h3>

<p>
  If you just want to send users to a different page temporarily, use a temporary redirect. This
  will also ensure that Google isn't influenced by the redirect which may help keep the old URL in
  its Search results. For example, if a service your site offers is temporarily unavailable, you
  can set up a temporary redirect to send users to a page that explains what's happening, without
  compromising the original URL in search results.
</p>

<h3 id="implement-server-side-redirects">Implement server-side redirects</h3>

<p>
  The implementation of server-side redirects depends on your hosting and server environment, or
  the scripting language of your site's backend.
</p>

<p>
  To set up a permanent redirect with PHP, use the <code>header()</code> function. You must set
  the headers before sending anything to the screen:
</p>

<devsite-code><pre>header('HTTP/1.1 301 Moved Permanently');
header('Location: https://www.example.com/newurl');
exit();</pre></devsite-code>

<p>
  Similarly, here's an example of how to set up a temporary redirect with PHP:
</p>

<devsite-code><pre>header('HTTP/1.1 302 Found');
header('Location: https://www.example.com/newurl');
exit();</pre></devsite-code>

<p>
  If you have access to your web server configuration files, you may be able to write the
  redirect rules yourself. Follow your web server's guides:
</p>

<ul>
<li>
<p>
<b>Apache:</b> Consult the
      <a href="https://httpd.apache.org/docs/2.0/howto/htaccess.html">Apache <code>.htaccess</code> Tutorial</a>, the
      <a href="https://httpd.apache.org/docs/2.0/misc/rewriteguide.html">Apache URL Rewriting Guide</a>, and the
      <a href="https://httpd.apache.org/docs/current/mod/mod_alias.html">Apache <code>mod_alias</code> documentation</a>.
      For example, you can use <code>mod_alias</code> to set up the simplest form of redirects:
    </p>
<devsite-code><pre># Permanent redirect:
Redirect permanent "/old" "https://example.com/new"

# Temporary redirect:
Redirect temp "/two-old" "https://example.com/two-new"</pre></devsite-code>
<p>
      For more complex redirects, use <code>mod_rewrite</code>. For example:
    </p>
<devsite-code><pre>RewriteEngine on
# redirect the service page to a new page with a permanent redirect
RewriteRule   "^/service$"  "/about/service"  [R=301]

# redirect the service page to a new page with a temporary redirect
RewriteRule   "^/service$"  "/about/service"  [R]</pre></devsite-code>
</li>
<li>
<p>
<b>NGINX:</b> Read about
      <a href="https://www.nginx.com/blog/creating-nginx-rewrite-rules/">Creating NGINX Rewrite Rules</a>
      on the NGINX blog. As with Apache, you have multiple choices to create redirects. For
      example:
    </p>
<devsite-code><pre>location = /service {
# for a permanent redirect
return 301 $scheme://example.com/about/service

# for a temporary redirect
return 302 $scheme://example.com/about/service
}</pre></devsite-code>
<p>
      For more complex redirects, use the <code>rewrite</code> rule:
    </p>
<devsite-code><pre>location = /service {
# for a permanent redirect
rewrite service?name=$1 ^service/offline/([a-z]+)/?$ permanent;

# for a temporary redirect
rewrite service?name=$1 ^service/offline/([a-z]+)/?$ redirect;
}</pre></devsite-code>
</li>
<li>
    For all other web servers, check with your server manager or hoster, or search for guides on
    your favorite search engine (for example, search for "LiteSpeed redirects").
  </li>
</ul>

<h2 id="metarefresh"><code>meta refresh</code> and its HTTP equivalent</h2>

<p>
  If <a href="https://developers.google.com#serverside">server-side redirects</a> aren't possible to implement on your
  platform, <code>meta refresh</code> redirects may be a viable alternative. Google
  differentiates between two kinds of <code>meta refresh</code> redirects:
</p>

<ul>
<li>
<b>Instant <code>meta refresh</code> redirect</b>: Triggers as soon as the page is
    loaded in a browser. Google Search interprets instant <code>meta refresh</code> redirects as
    permanent redirects.
  </li>
<li>
<b>Delayed <code>meta refresh</code> redirect</b>: Triggers only after an
    arbitrary number of seconds set by the site owner. Google Search interprets delayed
    <code>meta refresh</code> redirects as temporary redirects.
  </li>
</ul>

<p>
  Place the <code>meta refresh</code> redirect either in the <code>&lt;head&gt;</code> element in
  the HTML or in the HTTP header with server-side code. For example, here's an instant
  <code>meta refresh</code> redirect in the <code>&lt;head&gt;</code> element in the HTML:
</p>

<devsite-code><pre>&lt;!doctype html&gt;
&lt;html&gt;
&lt;head&gt;
&lt;meta http-equiv="refresh" content="0; url=https://example.com/newlocation"&gt;
&lt;title&gt;Example title&lt;/title&gt;
&lt;!--...--&gt;</pre></devsite-code>

<p>
  Here's an example of the HTTP header equivalent, which you can inject with server-side scripts:
</p>

<devsite-code><pre>
HTTP/1.1 200 OK
Refresh: 0; url=https://www.example.com/newlocation
...</pre></devsite-code>

<p>
  To create a delayed redirect, which is interpreted as a temporary redirect by Google, set the
  <code>content</code> attribute to the number of seconds that the redirect should be delayed:
</p>

<devsite-code><pre>&lt;!doctype html&gt;
&lt;html&gt;
&lt;head&gt;
&lt;meta http-equiv="refresh" content="5; url=https://example.com/newlocation"&gt;
&lt;title&gt;Example title&lt;/title&gt;
&lt;!--...--&gt;</pre></devsite-code>

<h2 id="jslocation">JavaScript <code>location</code> redirects</h2>

<p>
  Google Search interprets and executes JavaScript using the Web Rendering Service once crawling
  of the URL has completed.
</p>

<aside>
  Only use JavaScript redirects if you can't do server-side or <code>meta refresh</code>
  redirects. While Google attempts to render every URL Googlebot crawled, rendering may fail for
  various reasons. This means that if you set a JavaScript redirect, Google might never see it
  if rendering of the content failed.
</aside>

<p>
  To set up a JavaScript redirect, set the <code>location</code> property to the redirect target
  URL in a script block in the HTML head. For example:
</p>

<devsite-code><pre>&lt;!doctype html&gt;
&lt;html&gt;
&lt;head&gt;
&lt;script&gt;
  window.location.href = "https://www.example.com/newlocation";
&lt;/script&gt;
&lt;title&gt;Example title&lt;/title&gt;
&lt;!--...--&gt;</pre></devsite-code>

<h2 id="cryptoredirects">Crypto redirects</h2>

<p>
  If you can't implement any of the other redirect methods, you should still make an
  effort to let your users know that the page or its content has moved. The simplest way to do
  this is to add a link pointing to the new page accompanied by a short explanation. For example:
</p>

<blockquote>&lt;a href="https://newsite.example.com/newpage.html"&gt;We moved!
    Find the content on our new site!&lt;/a&gt;</blockquote>

<p>
  This helps users find your new site and Google may understand this as a
  crypto redirect, (like the Loch Ness monster, its existence may be
  disputed; not all search engines may recognize this pseudo-redirect as an official redirect).
</p>

<aside>
  Don't rely on crypto redirects for letting search engines know
  that your content has moved unless you have no other choice. Contact your hosting provider for
  help with other types of redirects before resorting to crypto
  redirects.
</aside>

<h2 id="alternate-versions-of-a-url">Alternate versions of a URL</h2>

<p>
  When you redirect a URL, Google keeps track of both the redirect source (the old URL) and the
  redirect target (the new URL). One of the URLs will be the
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical</a>; which one,
  depends on signals such as whether the redirect was temporary or permanent. The other URL
  becomes an <i>alternate name</i> of the canonical URL. Alternate names are different versions
  of a canonical URL that users might recognize and trust more. Alternate names may appear in search
  results when a user's query hints that they might trust the old URL more.
</p>

<p>
  For example, if you
  <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes">moved to a new domain name</a>,
  it's very likely that Google will continue to occasionally show the old URLs in the results,
  even though the new URLs are already indexed. This is normal and as users get used to the new
  domain name, the alternate names will fade away without you doing anything.
</p>

<devsite-hats-survey></devsite-hats-survey>
