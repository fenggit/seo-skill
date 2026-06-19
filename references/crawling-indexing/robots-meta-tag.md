---
source: "https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag"
title: "Robots meta tag, data-nosnippet , and X-Robots-Tag specifications"
last_updated: "2026-03-24 UTC"
fetched_at: "2026-06-19"
---

# Robots meta tag, data-nosnippet , and X-Robots-Tag specifications

> Source: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
> Last updated: 2026-03-24 UTC
> Fetched: 2026-06-19

<p>
  This document details how the page- and text-level settings can be used to adjust how Google
  presents your content in search results. You can specify page-level settings by including a
  <code>meta</code> tag on HTML pages or in an HTTP header. You can specify text-level settings with
  the <code>data-nosnippet</code> attribute on HTML elements within a page.
</p>

<p>
  Keep in mind that these settings can be read and followed only if crawlers are allowed to access
  the pages that include these settings.
</p>

<p>
  The <code>&lt;meta name="robots" content="noindex"&gt;</code> rule applies to search engine
  crawlers. To block non-search crawlers, such as <code>AdsBot-Google</code>, you might need to add
  rules targeted to the specific crawler (for example,
  <code>&lt;meta name="AdsBot-Google" content="noindex"&gt;</code>).
</p>

<h2 id="robotsmeta">Using the robots <code>meta</code> tag</h2>

<p>
  The robots <code>meta</code> tag lets you use a granular,
  page-specific approach to controlling how an individual HTML page should be indexed and served to
  users in Google Search results. Place the robots <code>meta</code> tag
  in the <code>&lt;head&gt;</code> section of a given page, like this:
</p>

<devsite-code><pre>&lt;!DOCTYPE html&gt;
&lt;html&gt;&lt;head&gt;
  <strong>&lt;meta name="robots" content="noindex"&gt;</strong>
  <i>(…)</i>
&lt;/head&gt;
&lt;body&gt;<i>(…)</i>&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<aside>
<p>
<b>If you use a CMS, such as Wix, WordPress, or Blogger</b>, you might not be able to edit
        your HTML directly, or you might prefer not to. Instead, your CMS might have a search engine
        settings page or some other mechanism to tell search engines about <code>meta</code> tags.
      </p>
<p>
        If you want to add a <code>meta</code> tag to your website, search for instructions
        about modifying the <code>&lt;head&gt;</code> of your page on your CMS (for example,
        search for "wix add meta tags").
      </p>
</aside>

<p>
  In this example, the robots <code>meta</code> tag instructs search
  engines not to show the page in search results. The value of the <code>name</code> attribute
  (<code>robots</code>) specifies that the rule applies to all crawlers. Both the <code>name</code>
  and the <code>content</code> attributes are case-insensitive. To address a specific crawler,
  replace the <code>robots</code> value of the <code>name</code> attribute with the user agent token
  of the crawler that you are addressing. Google supports two user agent tokens in the
  robots <code>meta</code> tag; other values are ignored:
</p>

<ol>
<li><code>googlebot</code>: for all text results.</li>
<li><code>googlebot-news</code>: for news results.</li>
</ol>

<p>
  For example, to instruct Google specifically not to show a snippet in its search results, you can
  specify <code>googlebot</code> as the name of the <code>meta</code> tag:
</p>

<devsite-code><pre>&lt;meta name="googlebot" content="nosnippet"&gt;</pre></devsite-code>

<p>
  To show a full snippet in Google's web search results, but no snippet in Google News, specify
  <code>googlebot-news</code> as the name of the <code>meta</code> tag:
</p>

<devsite-code><pre>&lt;meta name="googlebot-news" content="nosnippet"&gt;</pre></devsite-code>

<p>
  To specify multiple crawlers individually, use multiple robots
<code>meta</code> tags:
</p>

<devsite-code><pre>&lt;meta name="googlebot" content="notranslate"&gt;
&lt;meta name="googlebot-news" content="nosnippet"&gt;</pre></devsite-code>

<aside>
<p>
<b>Note:</b> Google Search doesn't enforce placement of meta robots in the HTML head and
    will respect robots meta tags in the body section of an HTML document as well.
  </p>
</aside>

<p>
  To block indexing of non-HTML resources, such as PDF files, video files, or image files, use the
  <a href="https://developers.google.com#xrobotstag"><code>X-Robots-Tag</code> response header</a> instead.
</p>

<h2 id="xrobotstag">Using the <code>X-Robots-Tag</code> HTTP header</h2>

<p>
  The <code>X-Robots-Tag</code> can be used as an element of the HTTP header response for a given
  URL. Any rule that can be used in a robots <code>meta</code> tag can
  also be specified as an <code>X-Robots-Tag</code>. Here's an example of an HTTP response with an
  <code>X-Robots-Tag</code> instructing crawlers not to index a page:
</p>

<devsite-code><pre>
HTTP/1.1 200 OK
Date: Tue, 25 May 2010 21:42:43 GMT
<i>(…)</i>
<strong>X-Robots-Tag: noindex</strong>
<i>(…)</i></pre></devsite-code>

<p>
      Multiple <code>X-Robots-Tag</code> headers can be combined within the HTTP
      response, or you can specify a comma-separated list of rules. Here's an example of an
      HTTP header response which has a <code>noimageindex</code>
<code>X-Robots-Tag</code> combined with an
      <code>unavailable_after</code> <code>X-Robots-Tag</code>.
    </p>

<devsite-code><pre>
HTTP/1.1 200 OK
Date: Tue, 25 May 2010 21:42:43 GMT
<i>(…)</i>
<strong>X-Robots-Tag: noimageindex
X-Robots-Tag: unavailable_after: 25 Jun 2010 15:00:00 PST</strong>
<i>(…)</i></pre></devsite-code>

<p>
    The <code>X-Robots-Tag</code> may optionally specify a user agent before the
    rules. For instance, the following set of <code>X-Robots-Tag</code> HTTP
    headers can be used to conditionally allow showing of a page in search results for different
    search engines:
  </p>

<devsite-code><pre>
HTTP/1.1 200 OK
Date: Tue, 25 May 2010 21:42:43 GMT
<i>(…)</i>
<strong>X-Robots-Tag: googlebot: nofollow
X-Robots-Tag: otherbot: noindex, nofollow</strong>
<i>(…)</i></pre></devsite-code>

<p>
    Rules specified without a user agent are valid for all crawlers. The HTTP header, the
    user agent name, and the specified values are not case sensitive.
  </p>

<aside>
<p><b>Conflicting robots rules:</b> In the case of conflicting robots
      rules, the more restrictive rule applies. For example, if a page has both
      <code>max-snippet:50</code> and <code>nosnippet</code>
      rules, the <code>nosnippet</code> rule will apply.
    </p>
</aside>

<h2 id="directives">Valid indexing and serving rules</h2>

<p>
    The following rules, also available in
    <a href="https://developers.google.com/static/search/apis/ipranges/robots-tags.json">machine-readable format</a>, can be used to
    control indexing and serving of a <a href="https://developers.google.com/search/docs/appearance/snippet">snippet</a> with
    the robots <code>meta</code> tag and the <code>X-Robots-Tag</code>. Each value represents a specific
    rule. <a href="https://developers.google.com#combined">Multiple rules may be combined</a> in a comma-separated
    list or in separate <code>meta</code> tags. These rules are case-insensitive.
  </p>

<aside>
    It is possible that these rules may not be treated the same by all other search engines.
  </aside>

<table>
<colgroup>
<col/>
</colgroup>
<tr>
<th>Rules</th>
</tr>
<tr>
<td>
<h3 id="all"><code>all</code></h3>
</td>
<td>
          There are no restrictions for indexing or serving. This rule is the default value and
          has no effect if explicitly listed.
        </td>
</tr>
<tr>
<td>
<h3 id="noindex"><code>noindex</code></h3>
</td>
<td>
<p>
            Do not show this page, media, or resource in search results. If you don't specify this
            rule, the page, media, or resource may be indexed and shown in search results.
          </p>
<p>
            To remove information from Google, follow our
            <a href="https://developers.google.com/search/docs/crawling-indexing/remove-information">step-by-step guide</a>.
          </p>
</td>
</tr>
<tr>
<td>
<h3 id="nofollow"><code>nofollow</code></h3>
</td>
<td>
          Do not follow the links on this page. If you don't specify this rule, Google may use
          the links on the page to discover those linked pages. Learn more about
          <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links"><code>nofollow</code></a>.
        </td>
</tr>
<tr>
<td>
<h3 id="none"><code>none</code></h3>
</td>
<td>
          Equivalent to <code>noindex, nofollow</code>.
        </td>
</tr>
<tr>
<td>
<h3 id="nosnippet"><code>nosnippet</code></h3>
</td>
<td>
<p>
            Do not show a text snippet or video preview in the search results for this page. A
            static image thumbnail (if available) may still be visible, when it results in a better
            user experience. This applies to all forms of search results (at Google: web search,
            Google Images, Discover, AI Overviews, AI Mode) and
            will also prevent the content from being used as a direct input for AI Overviews and AI Mode.
          </p>
<p>
            If you don't specify this rule, Google may generate a text snippet and video
            preview based on information found on the page.
          </p>
<p>
            To exclude certain sections of your content from appearing in search result snippets,
            use the <a href="https://developers.google.com#data-nosnippet-attr"><code>data-nosnippet</code>
              HTML attribute</a>.
          </p>
</td>
</tr>
<tr>
<td>
<h3 id="indexifembedded"><code>indexifembedded</code></h3>
</td>
<td>
<p>
            Google is allowed to index the content of a page if it's embedded in another page
            through
            <a href="https://developer.mozilla.org/docs/Web/HTML/Element/iframe"><code>iframes</code></a>
            or similar HTML tags, in spite of a <code>noindex</code> rule.
          </p>
<p>
<code>indexifembedded</code> only has an effect if it's accompanied by
            <code>noindex</code>.
          </p>
</td>
</tr>
<tr>
<td>
<h3 id="max-snippet"><code>max-snippet:</code> [number]</h3>
</td>
<td>
<p>
            Use a maximum of [number] characters as a textual snippet for this search result. (Note
            that a URL may appear as multiple search results within a search results page.) This
            does not affect image or video previews. This applies to all forms of search results
            (such as Google web search, Google Images, Discover, Assistant, AI Overviews, AI Mode) and
            will also limit how much of the content may be used as a direct input for AI Overviews and AI Mode.
            However, this limit
            does not apply in cases where a publisher has separately granted permission for use of
            content. For instance, if the publisher supplies content in the form of in-page
            structured data or has a license agreement with Google, this setting does not interrupt
            those more specific permitted uses. This rule is ignored if no parseable [number]
            is specified.
          </p>
<p>
            If you don't specify this rule, Google will choose the length of the snippet.
          </p>
<p>Special values:</p>
<ul>
<li>
<code>0</code>: No snippet is to be shown. Equivalent to
              <code>nosnippet</code>.
            </li>
<li>
<code>-1</code>: Google will choose the snippet length that it
              believes is most effective to help users discover your content and direct users to
              your site.
            </li>
</ul>
<p>Examples:</p>
<p>To stop a snippet from displaying in search results:</p>
<devsite-code><pre>&lt;meta name="robots" content="max-snippet:0"&gt;</pre></devsite-code>
<p>To allow up to 20 characters to be shown in the snippet:</p>
<devsite-code><pre>&lt;meta name="robots" content="max-snippet:20"&gt;</pre></devsite-code>
<p>
            To specify that there's no limit on the number of characters that can be shown in the
            snippet:
          </p>
<devsite-code><pre>&lt;meta name="robots" content="max-snippet:-1"&gt;</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<h3 id="max-image-preview"><code>max-image-preview:</code> [setting]</h3>
</td>
<td>
<p>Set the maximum size of an image preview for this page in search results.</p>
<p>
            If you don't specify the <code>max-image-preview</code> rule, Google may show an
            image preview of the default size.
          </p>
<p>Accepted [setting] values:</p>
<ul>
<li>
<code>none</code>: No image preview is to be shown.
            </li>
<li>
<code>standard</code>: A default image preview may be shown.
            </li>
<li>
<code>large</code>: A larger image preview, up to the width of the
              viewport, may be shown.
            </li>
</ul>
<p>
            This applies to all forms of search results (such as Google web search, Google Images,
            Discover, Assistant). However, this limit does not apply in cases where a publisher has
            separately granted permission for use of content. For instance, if the publisher
            supplies content in the form of in-page structured data (such as AMP and canonical
            versions of an article) or has a license agreement with Google, this setting will not
            interrupt those more specific permitted uses.
          </p>
<p>
            If you don't want Google to use larger thumbnail images when their AMP pages
            and canonical version of an article are shown in Search or Discover, specify a
            <code>max-image-preview</code> value of
            <code>standard</code> or <code>none</code>.
          </p>
<p>Example:</p>
<devsite-code><pre>&lt;meta name="robots" content="max-image-preview:standard"&gt;</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<h3 id="max-video-preview"><code>max-video-preview:</code> [number]</h3>
</td>
<td>
<p>
            Use a maximum of [number] seconds as a video snippet for videos on this page in search
            results.
          </p>
<p>
             If you don't specify the <code>max-video-preview</code> rule, Google may show a
             video snippet in search results, and you leave it up to Google to decide how long the
             preview may be.
          </p>
<p>Special values:</p>
<ul>
<li>
<code>0</code>: At most, a static image may be used, in accordance to
              the <code>max-image-preview</code> setting.</li>
<li><code>-1</code>: There is no limit.</li>
</ul>
<p>
            This applies to all forms of search results (at Google: web search, Google Images,
            Google Videos, Discover, Assistant). This rule is ignored if no parseable [number]
            is specified.</p>
<p>Example:</p>
<devsite-code><pre>&lt;meta name="robots" content="max-video-preview:-1"&gt;</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<h3 id="notranslate"><code>notranslate</code></h3>
</td>
<td>
          Don't offer translation of this page in search results. If you don't specify this
          rule, Google may provide a
          <a href="https://developers.google.com/search/docs/appearance/translated-results">translation of the title link and snippet</a>
           of a search result for results that aren't in the language
          of the search query. If the user clicks the translated title link, all further user
          interaction with the page is through Google Translate, which will automatically translate
          any links followed.
        </td>
</tr>
<tr>
<td>
<h3 id="noimageindex"><code>noimageindex</code></h3>
</td>
<td>
          Do not index images on this page. If you don't specify this value, images on the page
          may be indexed and shown in search results.
        </td>
</tr>
<tr>
<td>
<h3 id="unavailable-after"><code>unavailable_after:</code> [date/time]</h3>
</td>
<td>
<p>
            Do not show this page in search results after the specified date/time. The date/time
            must be specified in a widely adopted format including, but not limited to
            <a href="https://www.ietf.org/rfc/rfc0822.txt">RFC 822</a>,
            <a href="https://www.ietf.org/rfc/rfc0850.txt">RFC 850</a>, and
            <a href="https://www.iso.org/iso-8601-date-and-time-format.html">ISO 8601</a>.
            The rule is ignored if no valid date/time is specified. By default there is no
            expiration date for content.
          </p>
<p>
            If you don't specify this rule, this page may be shown in search results
            indefinitely. Googlebot will decrease the crawl rate of the URL considerably after the specified
            date and time.
          <p>Example:</p>
<devsite-code><pre>&lt;meta name="robots" content="unavailable_after: 2020-09-21"&gt;</pre></devsite-code>
</p></td>
</tr>
</table>

<devsite-expandable>
<h3 id="reference-of-historical-and-other-unused-rules">Reference of historical and other unused rules</h3>
<p>
        The following rules aren't used by Google Search and are ignored. We're
        including these rules here because people have often asked about them or we used them in the
        past.
      </p>
<table>
<tbody>
<tr>
<th>List of historical and other unused rules</th>
</tr>
<tr>
<td>
<h3 id="noarchive"><code>noarchive</code></h3>
</td>
<td>
            The <code>noarchive</code> rule is no longer used by Google Search to control whether a
            cached link is shown in search results, as the cached link feature no longer exists.
          </td>
</tr>
<tr>
<td>
<h3 id="nocache"><code>nocache</code></h3>
</td>
<td>
            The <code>nocache</code> rule isn't used by Google Search.
          </td>
</tr>
<tr>
<td>
<h3 id="nositelinkssearchbox"><code>nositelinkssearchbox</code></h3>
</td>
<td>
<p>
              The <code>nositelinkssearchbox</code> rule is no longer used by Google Search to
              control whether the sitelink search box is shown for a given page, as the
              feature no longer exists.
            </p>
</td>
</tr>
</tbody>
</table>
</devsite-expandable>

<h2 id="combined">Handling combined indexing and serving rules</h2>

<p>You can create a multi-rule instruction by combining robots <code>meta</code>
    tag rules with commas or by using multiple <code>meta</code> tags. Here is an example of a robots <code>meta</code> tag that instructs web crawlers to not index the
    page and to not crawl any of the links on the page:</p>

<devsite-selector>
<section>
<h3 id="comma-separated-list">Comma-separated list</h3>
<devsite-code><pre>&lt;meta name="robots" content="noindex, nofollow"&gt;</pre></devsite-code>
</section>
<section>
<h3 id="multiple-meta-tags">Multiple <code>meta</code> tags</h3>
<devsite-code><pre>&lt;meta name="robots" content="noindex"&gt;
&lt;meta name="robots" content="nofollow"&gt;</pre></devsite-code>
</section>
</devsite-selector>

<p>
    Here is an example that limits the text snippet to 20 characters, and allows a large image
    preview:
  </p>

<devsite-code><pre>&lt;meta name="robots" content="max-snippet:20, max-image-preview:large"&gt;</pre></devsite-code>

<p>
    For situations where multiple crawlers are specified along with different rules, the
    search engine will use the sum of the negative rules. For example:</p>

<devsite-code><pre>&lt;meta name="robots" content="nofollow"&gt;
&lt;meta name="googlebot" content="noindex"&gt;</pre></devsite-code>

<p>
    The page containing these <code>meta</code> tags will be interpreted as having a
    <code>noindex, nofollow</code> rule when crawled by Googlebot.
  </p>

<h2 id="data-nosnippet-attr">
    Using the <code>data-nosnippet</code> HTML attribute
  </h2>

<p>
    You can designate textual parts of an HTML page not to be used as a snippet. This can be done
    on an HTML-element level with the <code>data-nosnippet</code> HTML attribute on
    <code>span</code>, <code>div</code>, and
    <code>section</code> elements. The <code>data-nosnippet</code>
    is considered a
    <a href="https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes">boolean attribute</a>.
    As with all boolean attributes, any value specified is ignored. To ensure machine-readability,
    the HTML section must be valid HTML and all appropriate tags must be closed accordingly.
  </p>

<p>Examples:</p>

<devsite-code><pre>&lt;p&gt;This text can be shown in a snippet
&lt;span data-nosnippet&gt;and this part would not be shown&lt;/span&gt;.&lt;/p&gt;

&lt;div data-nosnippet&gt;not in snippet&lt;/div&gt;
&lt;div data-nosnippet="true"&gt;also not in snippet&lt;/div&gt;
&lt;div data-nosnippet="false"&gt;also not in snippet&lt;/div&gt;
&lt;!-- all values are ignored --&gt;

&lt;div data-nosnippet&gt;some text&lt;/html&gt;
&lt;!-- unclosed "div" will include all content afterwards --&gt;

&lt;mytag data-nosnippet&gt;some text&lt;/mytag&gt;
&lt;!-- NOT VALID: not a span, div, or section --&gt;

&lt;p&gt;This text can be shown in a snippet.&lt;/p&gt;
&lt;div data-nosnippet&gt;
&lt;p&gt;However, this is not in snippet.&lt;/p&gt;
&lt;ul&gt;
  &lt;li&gt;Stuff not in snippet&lt;/li&gt;
  &lt;li&gt;More stuff not in snippet&lt;/li&gt;
&lt;/ul&gt;
&lt;/div&gt;</pre></devsite-code>

<p>
    Google typically renders pages in order to index them, however rendering is not guaranteed.
    Because of this, extraction of <code>data-nosnippet</code> may happen both
    before and after rendering. To avoid uncertainty from rendering, do not add or remove the
    <code>data-nosnippet</code> attribute of existing nodes through JavaScript.
    When adding DOM elements through JavaScript, include the
    <code>data-nosnippet</code> attribute as necessary when initially adding the
    element to the page's DOM. If custom elements are used, wrap or render them with
    <code>div</code>, <code>span</code>, or
    <code>section</code> elements if you need to use
    <code>data-nosnippet</code>.
  </p>

<h2 id="structureddata">Using structured data</h2>

<p>
Robots <code>meta</code> tags govern the amount of content that Google extracts automatically from web
    pages for display as search results. But many publishers also use schema.org structured data
    to make specific information available for
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">search presentation</a>. Robots <code>meta</code> tag
    limitations don't affect the use of that structured data, with the exception of
    <code>article.description</code> and the
    <code>description</code> values for structured data specified for other
    creative works. To specify the maximum length of a preview based on these
    <code>description</code> values, use the
    <code>max-snippet</code> rule. For example,
    <code>recipe</code> structured data on a page is eligible for inclusion in the
    recipe carousel, even if the text preview would otherwise be limited. You can limit the length
    of a text preview with <code>max-snippet</code>, but that robots <code>meta</code> tag
    doesn't apply when the information is provided using structured data for rich results.
  </p>

<p>
    To manage the use of structured data for your web pages, modify the structured data types and
    values themselves, adding or removing information in order to provide only the data you want
    to make available. Also note that structured data remains usable for search results when
    declared within a <code>data-nosnippet</code> element.
  </p>

<h2 id="xrobotstag-implementation">
    Practical implementation of <code>X-Robots-Tag</code>
</h2>

<p>
    You can add the <code>X-Robots-Tag</code> to a site's HTTP responses through
    the configuration files of your site's web server software. For example, on Apache-based web
    servers you can use .htaccess and  httpd.conf files. The benefit of using an
    <code>X-Robots-Tag</code> with HTTP responses is that you can specify crawling
    rules that are applied globally across a site. The support of regular expressions allows
    a high level of flexibility.
  </p>

<p>
    For example, to add a <code>noindex, nofollow</code>
<code>X-Robots-Tag</code> to the HTTP response for all <code>.PDF</code> files across an
    entire site, add the following snippet to the site's root <code>.htaccess</code> file or <code>httpd.conf</code> file on
    Apache, or the site's <code>.conf</code> file on NGINX.
  </p>

<devsite-selector>
<section>
<h3 id="apache">Apache</h3>
<devsite-code><pre>
&lt;Files ~ "\.pdf$"&gt;
Header set X-Robots-Tag "noindex, nofollow"
&lt;/Files&gt;</pre></devsite-code>
</section>
<section>
<h3 id="nginx">NGINX</h3>
<devsite-code><pre>
location ~* \.pdf$ {
add_header X-Robots-Tag "noindex, nofollow";
}</pre></devsite-code>
</section>
</devsite-selector>

<p>
    You can use the <code>X-Robots-Tag</code> for non-HTML files like image files
    where the usage of robots <code>meta</code> tags in HTML is not possible. Here's an example of adding a
    <code>noindex</code> <code>X-Robots-Tag</code> rule for
    images files (<code>.png</code>, <code>.jpeg</code>, <code>.jpg</code>, <code>.gif</code>) across an entire site:
  </p>

<devsite-selector>
<section>
<h3 id="apache_1">Apache</h3>
<devsite-code><pre>
&lt;Files ~ "\.(png|jpe?g|gif)$"&gt;
Header set X-Robots-Tag "noindex"
&lt;/Files&gt;</pre></devsite-code>
</section>
<section>
<h3 id="nginx_1">NGINX</h3>
<devsite-code><pre>
location ~* \.(png|jpe?g|gif)$ {
add_header X-Robots-Tag "noindex";
}</pre></devsite-code>
</section>
</devsite-selector>

<p>
    You can also set the <code>X-Robots-Tag</code> headers for individual static files:
  </p>

<devsite-selector>
<section>
<h3 id="apache_2">Apache</h3>
<devsite-code><pre>
# the htaccess file must be placed in the directory of the matched file.
&lt;Files "unicorn.pdf"&gt;
Header set X-Robots-Tag "noindex, nofollow"
&lt;/Files&gt;</pre></devsite-code>
</section>
<section>
<h3 id="nginx_2">NGINX</h3>
<devsite-code><pre>
location = /secrets/unicorn.pdf {
add_header X-Robots-Tag "noindex, nofollow";
}</pre></devsite-code>
</section>
</devsite-selector>

<h2 id="combining">Combining robots.txt rules with indexing and serving rules</h2>

<p>
robots <code>meta</code> tags and <code>X-Robots-Tag</code> HTTP headers are discovered when
    a URL is crawled. If a page is disallowed from crawling through the robots.txt file, then any
    information about indexing or serving rules will not be found and will therefore be
    ignored. If indexing or serving rules must be followed, the URLs containing those
    rules cannot be disallowed from crawling.
  </p>

<devsite-hats-survey></devsite-hats-survey>
