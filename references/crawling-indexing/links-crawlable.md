---
source: "https://developers.google.com/search/docs/crawling-indexing/links-crawlable"
title: "Link best practices for Google"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Link best practices for Google

> Source: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Google uses links as a signal when determining the relevancy of pages and to find new pages
  to crawl. Learn how to make your links crawlable so that Google can find other pages on your
  site via the links on your page, and how to improve your anchor text so that it's easier for
  people and Google to make sense of your content.</p>

<h2 id="crawlable-links">Make your links crawlable</h2>

<p>Generally, Google can only crawl your link if it's an <code>&lt;a&gt;</code> HTML element (also
  known as <em>anchor element</em>)
  with an <code>href</code> attribute. Most links in other formats won't be parsed and extracted
  by Google's crawlers. Google can't reliably extract URLs from <code>&lt;a&gt;</code> elements
  that don't have an <code>href</code> attribute or other tags that perform as links because of
  script events. Here are examples of links that Google can and can't parse:</p>

<p><b>Recommended (Google can parse)</b></p>

<devsite-code><pre>&lt;a href="https://example.com"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="/products/category/shoes"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="./products/category/shoes"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="/products/category/shoes" onclick="javascript:goTo('shoes')"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="/products/category/shoes" class="pretty"&gt;</pre></devsite-code>

<aside>
  Links are also crawlable when you use JavaScript to insert them into a page dynamically as
  long as it uses the HTML markup shown above.
</aside>

<p><b>Not recommended (but Google may still
  attempt to parse this):</b></p>

<devsite-code><pre>&lt;a routerLink="products/category"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;span href="https://example.com"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a onclick="goto('https://example.com')"&gt;</pre></devsite-code>

<p>
  Make sure that the URL in your <code>&lt;a&gt;</code> element resolves into an actual web
  address (meaning, it resembles a URI) that Google crawlers can send requests to, for example:</p>

<p><b>Recommended (Google can resolve):</b></p>

<devsite-code><pre>&lt;a href="<strong>https://example.com/stuff</strong>"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="<strong>/products</strong>"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="<strong>/products.php?id=123</strong>"&gt;</pre></devsite-code>

<p><b>Not recommended (but Google may still
  attempt to resolve this):</b></p>

<devsite-code><pre>&lt;a href="<strong>javascript:goTo('products')</strong>"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;a href="<strong>javascript:window.location.href='/products'</strong>"&gt;</pre></devsite-code>

<h2 id="anchor-text-placement">Anchor text placement</h2>

<p>
<em>Anchor text</em> (also known as <em>link text</em>) is the visible text of a link. This
  text tells people and Google something about the page you're linking to. Place anchor text
  between <a href="https://developers.google.com#crawlable-links"><code>&lt;a&gt;</code> elements that Google can crawl</a>.
</p>

<p><b>Good:</b></p>

<blockquote>
&lt;a href="https://example.com/ghost-peppers"&gt;<b>ghost peppers</b>&lt;/a&gt;
</blockquote>

<p><b>Bad (empty link text):</b></p>

<blockquote>
&lt;a href="https://example.com"&gt;&lt;/a&gt;
</blockquote>

<p>
  As a fallback, Google can use the <code>title</code> attribute as anchor text if the
  <code>&lt;a&gt;</code> element is for some reason empty.
</p>

<blockquote>
&lt;a href="https://example.com/ghost-pepper-recipe" title="<b>how to pickle ghost peppers</b>"&gt;&lt;/a&gt;
</blockquote>

<p>
  For images as links, Google uses the <code>alt</code> attribute of the <code>img</code> element
  as anchor text, so be sure to <a href="https://developers.google.com/search/docs/appearance/google-images#descriptive-alt-text">add descriptive alt text to your images</a>:
</p>

<p><b>Good:</b></p>

<blockquote>
&lt;a href="/add-to-cart.html"&gt;&lt;img src="enchiladas-in-shopping-cart.jpg" alt="<b>add enchiladas to your cart</b>"/&gt;&lt;/a&gt;
</blockquote>

<p><b>Bad (empty alt text and empty link text):</b></p>

<blockquote>
&lt;a href="/add-to-cart.html"&gt;&lt;img src="enchiladas-in-shopping-cart.jpg" alt=""/&gt;&lt;/a&gt;
</blockquote>

<p>
  If you are using JavaScript to insert anchor text, use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>
  to make sure it's present in the rendered HTML.
</p>

<h2 id="write-good-anchor-text">Write good anchor text</h2>

<p>
  Good anchor text is descriptive, reasonably concise, and relevant to the page that it's on
  and to the page it links to. It provides context for the link, and sets the expectation for your readers.
  The better your anchor text, the easier it is for people to
  navigate your site and for Google to understand what the page you're linking to is about.
</p>

<p><b>Bad (too generic):</b></p>

<blockquote>
&lt;a href="https://example.com"&gt;<b>Click here</b>&lt;/a&gt; to learn more.
</blockquote>

<blockquote>
&lt;a href="https://example.com"&gt;<b>Read more</b>&lt;/a&gt;.
</blockquote>

<blockquote>
  Learn more about our cheese on our &lt;a href="https://example.com"&gt;<b>website</b>&lt;/a&gt;.
</blockquote>

<blockquote>
  We have an &lt;a href="https://example.com"&gt;<b>article</b>&lt;/a&gt; that provides more background on how the cheese is made.
</blockquote>

<aside><b>Tip</b>: Try reading only the anchor text (out of context) and check
  if it's specific enough to make sense by itself. If you don't know what the page could be
  about, you need more descriptive anchor text.
</aside>

<p><b>Better (more descriptive):</b></p>

<blockquote>
  For a full list of cheese available for purchase, see the &lt;a href="https://example.com"&gt;<b>list of cheese types</b>&lt;/a&gt;.
</blockquote>

<p><b>Bad (weirdly long):</b></p>

<blockquote>
  Starting next Tuesday, the &lt;a href="https://example.com"&gt;<b>Knitted
  Cow invites local residents of Wisconsin to their grand re-opening by also offering
  complimentary cow-shaped ice sculptures</b>&lt;/a&gt; to the first 20 customers.
</blockquote>

<p><b>Better (more concise):</b></p>

<blockquote>
  Starting next Tuesday, the &lt;a href="https://example.com"&gt;<b>Knitted
  Cow invites local residents of Wisconsin</b>&lt;/a&gt; to their
  grand re-opening by also offering complimentary cow-shaped ice sculptures to the first 20 customers.
</blockquote>

<p>
  Write as naturally as possible, and resist the urge to cram every keyword that's related to
  the page that you're linking to (remember, <a href="https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing">keyword stuffing</a>
  is a violation of our spam policies). Ask yourself, does the reader need these keywords to
  understand the next page? If it feels like you're forcing keywords into the anchor text, then
  it's probably too much.
</p>

<p>
  Remember to give context to your links: the words before and after links matter, so pay
  attention to the sentence as a whole. Don't chain up links next to each other; it's harder
  for your readers to distinguish between links, and you lose surrounding text for each link.
</p>

<p><b>Bad (too many links next to each other):</b></p>

<blockquote>
  I've written about cheese &lt;a href="https://example.com/page1"&gt;<b>so</b>&lt;/a&gt;
&lt;a href="https://example.com/page2"&gt;<b>many</b>&lt;/a&gt;
&lt;a href="https://example.com/page3"&gt;<b>times</b>&lt;/a&gt;
&lt;a href="https://example.com/page4"&gt;<b>this</b>&lt;/a&gt;
&lt;a href="https://example.com/page5"&gt;<b>year</b>&lt;/a&gt;.
</blockquote>

<p><b>Better (links are spaced out with context):</b></p>

<blockquote>
  I've written about cheese so many times this year: who can forget the &lt;a href="https://example.com/blue-cheese-vs-gorgonzola"&gt;<b>controversy over blue cheese and gorgonzola</b>&lt;/a&gt;, the
  &lt;a href="https://example.com/worlds-oldest-brie"&gt;<b>world's oldest brie</b>&lt;/a&gt;
  piece that won the Cheesiest Research Medal, the epic retelling of &lt;a href="https://example.com/the-lost-cheese"&gt;<b>The Lost Cheese</b>&lt;/a&gt;, and my personal favorite,
  &lt;a href="https://example.com/boy-and-his-cheese"&gt;<b>A Boy and His Cheese: a story of two unlikely friends</b>&lt;/a&gt;.
</blockquote>

<h2 id="internal-links">Internal links: cross-reference your own content</h2>

<p>
  You may usually think about linking in terms of pointing to external websites, but paying more attention to the anchor text used for internal links can help both people and Google make sense of your site more easily and find other pages on your site. Every page you care about should have a link from at least one other page on your site. Think about what other resources on your site could help your readers understand a given page on your site, and link to those pages in context.
</p>

<aside>There's no magical ideal number of links a given page should contain.
  However, if you think it's too much, then it probably is.
</aside>

<h2 id="external-links">External links: link to other sites</h2>

<p>
  Linking to other sites isn't something to be scared of; in fact, using external links can help
  establish trustworthiness (for example, citing your sources). Link out to external sites when
  it makes sense, and provide context to your readers about what they can expect.
</p>

<p>
<b>Good (citing your sources)</b>:
</p>

<blockquote>
  According to a recent study from Swiss researchers, Emmental cheese wheels that were exposed
  to music had a milder flavor when compared to the control cheese wheels (which experienced no
  such musical treatment), with the full findings available in &lt;a href="https://example.com"&gt;<b>Cheese
  in Surround Sound—a culinary art experiment</b>&lt;/a&gt;.
</blockquote>

<p>
  Use <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links#nofollow"><code>nofollow</code></a>
  only when you don't trust the source, and not for every external link on your site. For example,
  you're a cheese enthusiast and someone published a story badmouthing your favorite cheese, so
  you want to write an article in response; however, you don't want to give the site some of your
  reputation from your link. This would be a good time to use <code>nofollow</code>.
</p>

<p>
  If you were paid in some way for the link, qualify these links with
  <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links#sponsored"><code>sponsored</code></a>
  or <code>nofollow</code>. If users can insert links on your site (for example, you have a
  forum section or Q&amp;A site), add <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links#ugc"><code>ugc</code></a>
  or <code>nofollow</code> to these links too.
</p>

<devsite-hats-survey></devsite-hats-survey>
