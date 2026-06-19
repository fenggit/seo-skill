---
source: "https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics"
title: "Understand the JavaScript SEO basics"
last_updated: "2026-03-04 UTC"
fetched_at: "2026-06-19"
---

# Understand the JavaScript SEO basics

> Source: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
> Last updated: 2026-03-04 UTC
> Fetched: 2026-06-19

<aside>
  Do you suspect that JavaScript issues might be blocking your page or some of your content from showing up in Google Search?
  Learn how to fix JavaScript-related problems with our <a href="https://developers.google.com/search/docs/guides/fix-search-javascript">troubleshooting guide</a>.
</aside>

<p>
  JavaScript is an important part of the web platform because it provides many features that turn the web into a powerful application platform.
  Making your JavaScript-powered web applications discoverable via Google Search can help you find new users and re-engage existing users as they search for the content your web app provides.
  While Google Search runs JavaScript with an <a href="https://developers.google.com/search/blog/2019/05/the-new-evergreen-googlebot">evergreen version of Chromium</a>, there are <a href="https://developers.google.com/search/docs/guides/fix-search-javascript">a few things that you can optimize</a>.
</p>

<p>This guide describes how Google Search processes JavaScript and best practices for improving JavaScript web apps for Google Search.</p>

<h2 id="how-googlebot-processes-javascript">How Google processes JavaScript</h2>

<p>Google processes JavaScript web apps in three main phases:</p>

<ol>
<li>Crawling</li>
<li>Rendering</li>
<li>Indexing</li>
</ol>

<p>
<img alt="Googlebot takes a URL from the crawl queue,
    crawls it, then passes it into the processing stage. The processing stage extracts links that
    go back on the crawl queue and queues the page for rendering. The page goes from the render
    queue to the renderer which passes the rendered HTML back to processing which indexes the content
    and extracts links to put them into the crawl queue." src="https://developers.google.com/static/search/docs/images/googlebot-crawl-render-index.png"/>
</p>

<p>
  Googlebot queues pages for both crawling and rendering. It is not immediately obvious when a page is waiting for crawling and when it is waiting for rendering.
  When Googlebot fetches a URL from the crawling queue by making an HTTP request, it first checks if you allow crawling. Googlebot reads the <a href="https://developers.google.com/search/reference/robots_txt">robots.txt</a> file.
  If it marks the URL as disallowed, then Googlebot skips making an HTTP request to this URL and skips the URL. Google Search won't render JavaScript from blocked files or on blocked pages.
</p>

<p>
  Googlebot then parses the response for other URLs in the <code>href</code> attribute of HTML links and adds the URLs to the crawl queue. To prevent link discovery, use the <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links"><code>nofollow</code> mechanism</a>.
</p>

<aside>
  It's fine to use JavaScript to inject links into the DOM, as long as such links follow the <a href="https://developers.google.com/search/docs/crawling-indexing/links-crawlable#crawlable-links">best practices for crawlable links</a>.
</aside>

<p>
  Crawling a URL and parsing the HTML response works well for classical websites or server-side rendered pages where the HTML in the HTTP response contains all content.
  Some JavaScript sites may use the <a href="https://developers.google.com/web/fundamentals/architecture/app-shell">app shell model</a> where the initial HTML does not contain the actual content and Google needs to execute JavaScript before being able to see the actual page content that JavaScript generates.
</p>

<p>
  Googlebot queues all pages with a <code>200</code> HTTP status code for rendering, unless a <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag">robots <code>meta</code> tag or header</a> tells Google not to index the page.
  The page may stay on this queue for a few seconds, but it can take longer than that. Once Google's resources allow, a headless Chromium renders the page and executes the JavaScript.
  Googlebot parses the rendered HTML for links again and queues the URLs it finds for crawling. Google also uses the rendered HTML to index the page.
</p>

<aside>
  All pages with a <code>200</code> HTTP status code are sent to the rendering queue, no matter whether JavaScript is present on the page.
  If the HTTP status code is non-<code>200</code> (for example, on error pages with <code>404</code> status code), rendering might be skipped.
</aside>

<p>
  Keep in mind that <a href="https://developers.google.com/web/updates/2019/02/rendering-on-the-web">server-side or pre-rendering</a> is still a great idea because it makes your website faster for users and crawlers, and not all bots can run JavaScript.
</p>

<h2 id="titles-and-snippets">Describe your page with unique titles and snippets</h2>

<p>
  Unique, descriptive <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles"><code>&lt;title&gt;</code> elements</a> and <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">meta descriptions</a> help users quickly identify the best result for their goal.
  You can use JavaScript to set or change the meta description as well as the <code>&lt;title&gt;</code> element.
</p>

<h2 id="canonical-links">Set the canonical URL</h2>

<p>
  The <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#rel-canonical-link-method"><code>rel="canonical"</code> link tag</a> helps Google find the canonical version of a page.
  You can use JavaScript to set the canonical URL, but keep in mind that you shouldn't use JavaScript to change the canonical URL to something else than the URL you specified as the canonical URL in the original HTML.
  The best way to set the canonical URL is to use HTML, but if you have to use JavaScript, make sure that you always set the canonical URL to the same value as the original HTML.
  If you can't set the canonical URL in the HTML, then you can use JavaScript to set the canonical URL and leave it out of the original HTML.
</p>

<h2 id="write-compatible-code">Write compatible code</h2>

<p>
  Browsers offer many APIs and JavaScript is a quickly-evolving language. Google has some limitations regarding which APIs and JavaScript features it supports. To make sure your code is
  compatible with Google, follow our <a href="https://developers.google.com/search/docs/guides/fix-search-javascript">guidelines for troubleshooting JavaScript problems</a>.
</p>

<p>
  We recommend <a href="https://web.dev/articles/codelab-serve-modern-code">using differential serving and polyfills</a> if you feature-detect a missing browser API that you need.
  Since some browser features cannot be polyfilled, we recommend that you check the polyfill documentation for potential limitations.
</p>

<h2 id="use-meaningful-http-status-codes">Use meaningful HTTP status codes</h2>

<p>
  Googlebot uses <a href="https://developers.google.com/search/docs/crawling-indexing/http-network-errors">HTTP status codes</a> to find out if something went wrong when crawling the page.
</p>

<p>
  To tell Googlebot if a page can't be crawled or indexed, use a meaningful status code, like a <code>404</code> for a page that could not be found or a <code>401</code> code for pages behind a login.
  You can use HTTP status codes to tell Googlebot if a page has moved to a new URL, so that the index can be updated accordingly.
</p>

<p>Here's a <a href="https://developers.google.com/search/docs/crawling-indexing/http-network-errors#http-status-codes">list of HTTP status codes</a> and how they effect Google Search.</p>

<h3 id="avoid-soft-404s">Avoid <code>soft 404</code> errors in single-page apps</h3>

<p>
  In client-side rendered single-page apps, routing is often implemented as client-side routing.
  In this case, using meaningful HTTP status codes can be impossible or impractical.
  To avoid <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#soft-404-errors"><code>soft 404</code> errors</a> when using client-side rendering and routing, use one of the following strategies:
</p>

<ul>
<li>Use a <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects#jslocation">JavaScript redirect</a> to a URL for which the server responds with a <code>404</code> HTTP status code (for example <code>/not-found</code>).</li>
<li>Add a <code>&lt;meta name="robots" content="noindex"&gt;</code> to error pages using JavaScript.</li>
</ul>

<p>Here is sample code for the redirect approach:</p>

<devsite-code><pre>fetch(`/api/products/${productId}`)
.then(response =&gt; response.json())
.then(product =&gt; {
  if(product.exists) {
    showProductDetails(product); // shows the product information on the page
  } else {
    // this product does not exist, so this is an error page.
    window.location.href = '/not-found'; // redirect to 404 page on the server.
  }
})</pre></devsite-code>

<p>Here is sample code for the <code>noindex</code> tag approach:</p>

<devsite-code><pre>fetch(`/api/products/${productId}`)
.then(response =&gt; response.json())
.then(product =&gt; {
  if(product.exists) {
    showProductDetails(product); // shows the product information on the page
  } else {
    // this product does not exist, so this is an error page.
    // Note: This example assumes there is no other robots meta tag present in the HTML.
    const metaRobots = document.createElement('meta');
    metaRobots.name = 'robots';
    metaRobots.content = 'noindex';
    document.head.appendChild(metaRobots);
  }
})</pre></devsite-code>

<h2 id="use-history-api">Use the History API instead of fragments</h2>

<p>
  Google can only discover your links if they are <a href="https://developers.google.com/search/docs/crawling-indexing/links-crawlable"><code>&lt;a&gt;</code> HTML elements with an <code>href</code> attribute</a>.
</p>

<p>
  For single-page applications with client-side routing, use the <a href="https://developer.mozilla.org/en-US/docs/Web/API/History">History API</a> to implement routing between different views of your web app.
  To ensure that Googlebot can parse and extract your URLs, don't use fragments to load different page content.
  The following example is a bad practice, because Googlebot can't reliably resolve the URLs:
</p>

<devsite-code><pre>&lt;nav&gt;
  &lt;ul&gt;
    &lt;li&gt;&lt;a href="#/products"&gt;Our products&lt;/a&gt;&lt;/li&gt;
    &lt;li&gt;&lt;a href="#/services"&gt;Our services&lt;/a&gt;&lt;/li&gt;
  &lt;/ul&gt;
&lt;/nav&gt;

&lt;h1&gt;Welcome to example.com!&lt;/h1&gt;
&lt;div id="placeholder"&gt;
  &lt;p&gt;Learn more about &lt;a href="#/products"&gt;our products&lt;/a&gt; and &lt;a href="#/services"&gt;our services&lt;/a&gt;&lt;/p&gt;
&lt;/div&gt;
&lt;script&gt;
window.addEventListener('hashchange', function goToPage() {
  // this function loads different content based on the current URL fragment
  const pageToLoad = window.location.hash.slice(1); // URL fragment
  document.getElementById('placeholder').innerHTML = load(pageToLoad);
});
&lt;/script&gt;</pre></devsite-code>

<p>Instead, you can make sure your URLs are accessible to Googlebot by implementing the History API:</p>

<devsite-code><pre>&lt;nav&gt;
  &lt;ul&gt;
    &lt;li&gt;&lt;a href="/products"&gt;Our products&lt;/a&gt;&lt;/li&gt;
    &lt;li&gt;&lt;a href="/services"&gt;Our services&lt;/a&gt;&lt;/li&gt;
  &lt;/ul&gt;
&lt;/nav&gt;

&lt;h1&gt;Welcome to example.com!&lt;/h1&gt;
&lt;div id="placeholder"&gt;
  &lt;p&gt;Learn more about &lt;a href="/products"&gt;our products&lt;/a&gt; and &lt;a href="/services"&gt;our services&lt;/a&gt;&lt;/p&gt;
&lt;/div&gt;
&lt;script&gt;
function goToPage(event) {
  event.preventDefault(); // stop the browser from navigating to the destination URL.
  const hrefUrl = event.target.getAttribute('href');
  const pageToLoad = hrefUrl.slice(1); // remove the leading slash
  document.getElementById('placeholder').innerHTML = load(pageToLoad);
  window.history.pushState({}, window.title, hrefUrl) // Update URL as well as browser history.
}

// Enable client-side routing for all links on the page
document.querySelectorAll('a').forEach(link =&gt; link.addEventListener('click', goToPage));

&lt;/script&gt;</pre></devsite-code>

<h2 id="properly-inject-canonical-links">Properly inject the <code>rel="canonical"</code> link tag</h2>

<p>
  While we don't recommend using JavaScript for this, it is possible to inject a <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#rel-canonical-link-method"><code>rel="canonical"</code> link tag</a> with JavaScript.
  Google Search will pick up the injected canonical URL when rendering the page. Here is an example to inject a <code>rel="canonical"</code> link tag with JavaScript:
</p>

<devsite-code><pre>fetch('/api/cats/' + id)
  .then(function (response) { return response.json(); })
  .then(function (cat) {
    // creates a canonical link tag and dynamically builds the URL
    // e.g. https://example.com/cats/simba
    const linkTag = document.createElement('link');
    linkTag.setAttribute('rel', 'canonical');
    linkTag.href = 'https://example.com/cats/' + cat.urlFriendlyName;
    document.head.appendChild(linkTag);
  });</pre></devsite-code>

<aside>
  When using JavaScript to inject the <code>rel="canonical"</code> link tag, make sure that this is the only <code>rel="canonical"</code> link tag on the page.
  Incorrect implementations might create multiple <code>rel="canonical"</code> link tag or change an existing <code>rel="canonical"</code> link tag.
  Conflicting or multiple <code>rel="canonical"</code> link tags may lead to unexpected results.
</aside>

<h2 id="use-meta-robots-tags-carefully">Use robots <code>meta</code> tags carefully</h2>

<p>
  You can prevent Google from indexing a page or following links through the robots <code>meta</code> tag.
  For example, adding the following <code>meta</code> tag to the top of your page blocks Google from indexing the page:
</p>

<devsite-code><pre>&lt;!-- Google won't index this page or follow links on this page --&gt;
&lt;meta name="robots" content="noindex, nofollow"&gt;</pre></devsite-code>

<p>
  You can use JavaScript to add a robots <code>meta</code> tag to a page or change its content.
  The following example code shows how to change the robots <code>meta</code> tag with JavaScript to prevent indexing of the current page if an API call doesn't return content.
</p>

<devsite-code><pre>fetch('/api/products/' + productId)
  .then(function (response) { return response.json(); })
  .then(function (apiResponse) {
    if (apiResponse.isError) {
      // get the robots <code>meta</code> tag
      var metaRobots = document.querySelector('meta[name="robots"]');
      // if there was no robots <code>meta</code> tag, add one
      if (!metaRobots) {
        metaRobots = document.createElement('meta');
        metaRobots.setAttribute('name', 'robots');
        document.head.appendChild(metaRobots);
      }
      // tell Google to exclude this page from the index
      metaRobots.setAttribute('content', 'noindex');
      // display an error message to the user
      errorMsg.textContent = 'This product is no longer available';
      return;
    }
    // display product information
    // ...
  });</pre></devsite-code>

<aside>
  When Google encounters the <code>noindex</code> tag, it may skip rendering and JavaScript
  execution, which means using JavaScript to change or remove the robots
<code>meta</code> tag from <code>noindex</code> may not work as expected. If you <i>do</i> want the page indexed, don't use a
  <code>noindex</code> tag in the original page code.
</aside>

<h2 id="caching">Use long-lived caching</h2>

<p>
  Googlebot caches aggressively in order to reduce network requests and resource usage. WRS may ignore caching headers. This may lead WRS to use outdated JavaScript or CSS resources.
  Content fingerprinting avoids this problem by making a fingerprint of the content part of the filename, like <code>main.2bb85551.js</code>.
  The fingerprint depends on the content of the file, so updates generate a different filename every time.
  Check out the <a href="https://web.dev/articles/http-cache#versioned-urls">web.dev guide on long-lived caching strategies</a> to learn more.
</p>

<h2 id="structured-data">Use structured data</h2>

<p>
  When using <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a> on your pages, you can use <a href="https://developers.google.com/search/docs/guides/generate-structured-data-with-javascript#testing">JavaScript to generate the required JSON-LD and inject it into the page</a>. Make sure to <a href="https://developers.google.com/search/docs/guides/debug">test your implementation</a> to avoid issues.
</p>

<h2 id="web-components">Follow best practices for web components</h2>

<p>
  Google supports web components.
  When Google renders a page, it <a href="https://developers.google.com/web/fundamentals/web-components/shadowdom#lightdom">flattens the shadow DOM and light DOM</a> content.
  This means Google can only see content that's visible in the rendered HTML. To make sure that Google can still see your content after it's rendered, use the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> or the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a> and look at the rendered HTML.
</p>

<p>
  If the content isn't visible in the rendered HTML, Google won't be able to index it.
</p>

<p>
  The following example creates a web component that displays its light DOM content inside its shadow DOM.
  One way to make sure both light DOM and shadow DOM content is displayed in the rendered HTML is to use a <a href="https://developers.google.com/web/fundamentals/web-components/shadowdom#slots">Slot</a> element.
</p>

<devsite-code><pre>&lt;script&gt;
  class MyComponent extends HTMLElement {
    constructor() {
      super();
      this.attachShadow({ mode: 'open' });
    }

    connectedCallback() {
      let p = document.createElement('p');
      p.innerHTML = 'Hello World, this is shadow DOM content. Here comes the light DOM: &lt;slot&gt;&lt;/slot&gt;';
      this.shadowRoot.appendChild(p);
    }
  }

  window.customElements.define('my-component', MyComponent);
&lt;/script&gt;

&lt;my-component&gt;
  &lt;p&gt;This is light DOM content. It's projected into the shadow DOM.&lt;/p&gt;
  &lt;p&gt;WRS renders this content as well as the shadow DOM content.&lt;/p&gt;
&lt;/my-component&gt;</pre></devsite-code>

<p>After rendering, Google can index this content:</p>

<devsite-code><pre>&lt;my-component&gt;
  Hello World, this is shadow DOM content. Here comes the light DOM:
  &lt;p&gt;This is light DOM content. It's projected into the shadow DOM&lt;p&gt;
  &lt;p&gt;WRS renders this content as well as the shadow DOM content.&lt;/p&gt;
&lt;/my-component&gt;
    </pre></devsite-code>

<h2 id="fix-images">Fix images and lazy-loaded content</h2>

<p>
  Images can be quite costly on bandwidth and performance. A good strategy is to use lazy-loading to only load images when the user is about to see them.
  To make sure you're implementing lazy-loading in a search-friendly way, follow <a href="https://developers.google.com/search/docs/guides/lazy-loading">our lazy-loading guidelines</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
