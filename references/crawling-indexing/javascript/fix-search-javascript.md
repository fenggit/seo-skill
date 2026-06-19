---
source: "https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript"
title: "Fix Search-related JavaScript problems"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Fix Search-related JavaScript problems

> Source: https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>
  This guide helps you identify and fix JavaScript issues that may be blocking your page, or specific content on JavaScript powered pages, from showing up in Google Search.
  While Google Search does run JavaScript, there are some differences and limitations that you need to account for when designing your pages and applications to accommodate how crawlers access and render your content.
  Our <a href="https://developers.google.com/search/docs/guides/javascript-seo-basics">guide on JavaScript SEO basics</a> has more information on how you can optimize your JavaScript site for Google Search.
</p>

<p>Googlebot is designed to be a good citizen of the web. Crawling is its <a href="https://developers.google.com/search/blog/2017/01/what-crawl-budget-means-for-googlebot">main priority</a>, while making sure it doesn't degrade the experience of users visiting the site.
  Googlebot and its Web Rendering Service (WRS) component continuously analyze and identify resources that don't contribute to essential page content and may not fetch such resources.
  For example, reporting and error requests that don't contribute to essential page content, and other similar types of requests are unused or unnecessary to extract essential page content. Client-side analytics may not provide a full or accurate representation of Googlebot and WRS activity on your site.
  Use <a href="https://support.google.com/webmasters/answer/9679690">the crawl stats report in Google Search Console</a> to monitor Googlebot and WRS activity and feedback on your site.</p>

<p>
  If you suspect that JavaScript issues might be blocking your page, or specific content on JavaScript powered pages, from showing up in Google Search, follow these steps. If you're not sure if JavaScript is the main cause, follow our <a href="https://developers.google.com/search/docs/guides/debug">general debugging guide</a> to determine the specific issue.
</p>

<ol>
<li><b>To test how Google crawls and renders a URL</b>, use the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> or the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a> in Search Console.
    You can see loaded resources, JavaScript console output and exceptions, rendered DOM, and more information.
    <p>
      Optionally, we also recommend collecting and auditing JavaScript errors encountered by users, including Googlebot, on your site to identify potential issues that may affect how content is rendered.
      Here's an example that shows how to log JavaScript errors that are logged in the <a href="https://developer.mozilla.org/en-US/docs/Web/API/GlobalEventHandlers/onerror">global onerror handler</a>. Note that some types of JavaScript errors, such as a parse error, cannot be logged with this method.
    </p>
<devsite-code><pre>window.addEventListener('error', function(e) {
    var errorText = [
        e.message,
        'URL: ' + e.filename,
        'Line: ' + e.lineno + ', Column: ' + e.colno,
        'Stack: ' + (e.error &amp;&amp; e.error.stack || '(no stack trace)')
    ].join('\n');

    // Example: log errors as visual output into the host page.
    // Note: you probably don't want to show such errors to users, or
    //       have the errors get indexed by Googlebot; however, it may
    //       be a useful feature while actively debugging the page.
    var DOM_ID = 'rendering-debug-pre';
    if (!document.getElementById(DOM_ID)) {
        var log = document.createElement('pre');
        log.id = DOM_ID;
        log.style.whiteSpace = 'pre-wrap';
        log.textContent = errorText;
        if (!document.body) document.body = document.createElement('body');
        document.body.insertBefore(log, document.body.firstChild);
    } else {
        document.getElementById(DOM_ID).textContent += '\n\n' + errorText;
    }

    // Example: log the error to remote service.
    // Note: you can log errors to a remote service, to understand
    //       and monitor the types of errors encountered by regular users,
    //       Googlebot, and other crawlers.
    var client = new XMLHttpRequest();
    client.open('POST', 'https://example.com/logError');
    client.setRequestHeader('Content-Type', 'text/plain;charset=UTF-8');
    client.send(errorText);

});</pre></devsite-code>
</li>
<li><b>Make sure to prevent <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#soft-404-errors"><code>soft 404</code> errors</a>.</b> In a single-page application (SPA), this can be especially difficult. To prevent error pages from being indexed, you can use one or both of the following strategies:
    <ul>
<li>Redirect to a URL where the server responds with a <code>404</code> status code.
        <devsite-code><pre>fetch(`https://api.kitten.club/cats/${id}`)
 .then(res =&gt; res.json())
 .then((cat) =&gt; {
   if (!cat.exists) {
     // redirect to page that gives a 404
     window.location.href = '/not-found';
   }
 });</pre></devsite-code>
</li>
<li>
        Add or change the robots <code>meta</code> tag to <code>noindex</code>.
        <devsite-code><pre>fetch(`https://api.kitten.club/cats/${id}`)
 .then(res =&gt; res.json())
 .then((cat) =&gt; {
   if (!cat.exists) {
     const metaRobots = document.createElement('meta');
     metaRobots.name = 'robots';
     metaRobots.content = 'noindex';
     document.head.appendChild(metaRobots);
   }
 });</pre></devsite-code>
</li>
</ul>
<p>
      When a SPA is using client-side JavaScript to handle errors they often report a <code>200</code> HTTP status code instead of the <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#use-meaningful-http-status-codes">appropriate status code</a>. This can lead to error pages being indexed and possibly shown in search results.
    </p>
</li>
<li><b>Expect Googlebot to decline <a href="https://w3c.github.io/permissions/#permission-registry"> user permission requests</a>.</b>
<br/>
    Features that require user permission don't make sense for Googlebot, or for all users. For example, if you make the <code>Camera API</code> required, Googlebot can't provide a camera to you.
    Instead, provide a way for users to access your content without being forced to allow camera access.
  </li>
<li><b>Don't use URL fragments to load different content.</b>
<br/>A SPA may use URL fragments (for example https://example.com/#/products) for loading different views. The <a href="https://developers.google.com/search/blog/2015/10/deprecating-our-ajax-crawling-scheme">AJAX-crawling scheme has been deprecated</a> since 2015, so you can't rely on URL fragments to work with Googlebot.
    We recommend using the <a href="https://developer.mozilla.org/en-US/docs/Web/API/History">History API</a> to load different content based on the URL in a SPA.
  </li>
<li><b>Don't rely on data persistence to serve content.</b>
<br/>WRS loads each URL (refer to <a href="https://developers.google.com/search/docs/fundamentals/how-search-works">How Google Search Works</a> for an overview of how Google discovers content), following server and client redirects, same as a regular browser.
    However, WRS does not retain state across page loads:
    <ul>
<li>Local Storage and Session Storage data are cleared across page loads.</li>
<li>HTTP Cookies are cleared across page loads. </li>
</ul>
</li>
<li><b>Use content fingerprinting to avoid caching issues with Googlebot.</b>
<br/>
    Googlebot caches aggressively in order to reduce network requests and resource usage. WRS may ignore caching headers. This may lead WRS to use outdated JavaScript or CSS resources. Content fingerprinting avoids this problem by making a fingerprint of the content part of the filename, like <code>main.2bb85551.js</code>.
    The fingerprint depends on the content of the file, so updates generate a different filename every time. Check out the <a href="https://web.dev/articles/http-cache#versioned-urls">web.dev guide on long-lived caching strategies</a> to learn more.
  </li>
<li><b>Ensure that your application uses <a href="https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Cross_browser_testing/Feature_detection">feature detection</a> for all critical APIs that it needs and provide a fallback behavior or polyfill where applicable.</b>
<br/>Some web features may not yet be adopted by all user agents and some may intentionally disable certain features. For example, if you use WebGL to render photo effects in the browser, feature detection shows that Googlebot doesn't support WebGL.
    To fix this, you could skip the photo effect or decide to use server-side rendering to prerender the photo effects, which makes your content accessible to everyone, including Googlebot.
  </li>
<li><b>Make sure your content works with HTTP connections.</b>
<br/>Googlebot uses HTTP requests to retrieve content from your server. It does not support other types of connections, such as <code><a href="https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API">WebSockets</a></code> or <code><a href="https://developer.mozilla.org/en-US/docs/Glossary/WebRTC">WebRTC</a></code> connections.
    To avoid problems with such connections, make sure to provide an HTTP fallback to retrieve content and use robust error handling and <a href="https://developers.google.com#feature-detection">feature detection</a>.
  </li>
<li><b>Make sure your web components render as expected.</b>
    Use the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> or the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a> to check if the rendered HTML has all content you expect.
    <br/>
    WRS flattens the <a href="https://developers.google.com/web/fundamentals/web-components/shadowdom#lightdom">light DOM and shadow DOM</a>.
    If the web components you use aren't using <a href="https://developers.google.com/web/fundamentals/web-components/shadowdom#slots"><code>&lt;slot&gt;</code> mechanism</a> for light DOM content, consult the documentation of the web component for further information or use another web component instead.
    For more information, see <a href="https://developers.google.com/search/docs/guides/javascript-seo-basics#web-components">best practices for web components</a>.
  </li>
<li><b>If you're using a JavaScript-based paywall, consider the implementation.</b>
<br/>
    Some JavaScript paywall solutions include the full content in the server response, then use
    JavaScript to hide it until subscription status is confirmed. This isn't a reliable way to limit
    access to the content. Make sure your paywall only provides the full content once the
    subscription status is confirmed.
  </li>
<li><b>After you fix the items in this checklist, test your page</b> with the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> or the <a href="https://search.google.com/search-console">URL inspection tool</a> in Search Console again.
    <br/>If you fixed the issue, a green check mark appears and no errors display. If you still see
    errors, post in the <a href="https://support.google.com/webmasters/community">Search Central help community</a>.
  </li>
</ol>

<devsite-hats-survey></devsite-hats-survey>
