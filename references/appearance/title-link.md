---
source: "https://developers.google.com/search/docs/appearance/title-link"
title: "Influencing your title links in search results"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Influencing your title links in search results

> Source: https://developers.google.com/search/docs/appearance/title-link
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      A <i>title link</i> is the title of a search result on Google Search and other properties
      (for example, Google News) that links to the web page. Google uses a number of different
      sources to automatically determine the title link, but you can indicate your preferences by
      following our <a href="https://developers.google.com#page-titles">best practices for influencing title links</a>.
    </p>

<h2 id="page-titles">
      Best practices for influencing title links
    </h2>

<p>Title links are critical to giving users a quick insight into the content of a result and why it's
      relevant to their query. It's often the primary piece of information people use to decide which result
      to click, so it's important to use high-quality title text on your web pages.</p>

<ul>
<li>Make sure <b>every page on your site has a title specified in the <code>&lt;title&gt;</code> element</b>.</li>
<li>Write <b>descriptive and concise</b> text for your <code>&lt;title&gt;</code> elements. Avoid vague descriptors like
        "Home" for your home page, or "Profile" for a specific person's
        profile.
        <br/>
        Also avoid unnecessarily long or verbose text in your <code>&lt;title&gt;</code> elements.
        While there's no limit on how long a <code>&lt;title&gt;</code> element can be, the title
        link is truncated in Google Search results as needed, typically to fit the device width.
      </li>
<li>Avoid <b>keyword stuffing</b>. It's sometimes helpful to have a few descriptive
        terms in the <code>&lt;title&gt;</code> element, but there's no reason to have the same words or phrases appear multiple
        times. Title text like "Foobar, foo bar, foobars, foo bars" doesn't help the user,
        and this kind of <a href="https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing">keyword stuffing</a> can make your results look spammy to Google and to users.</li>
<li>Avoid <b>repeated or boilerplate text in <code>&lt;title&gt;</code> elements</b>. It's
        important to have distinct text that describes the content of the page in the <code>&lt;title&gt;</code> element for each page on your site. Titling every page on a commerce site "Cheap
        products for sale", for example, makes it impossible for users to distinguish between two pages. Long text in the <code>&lt;title&gt;</code> element that varies by only a single piece of information ("boilerplate" titles)
        is also bad; for example, a common <code>&lt;title&gt;</code> element for all pages with text like "Band Name - See videos,
        lyrics, posters, albums, reviews and concerts" contains a lot of uninformative text.
        <p>
          One solution is to dynamically update the <code>&lt;title&gt;</code> element to better reflect the actual content of the
          page. For example, include the words "video" and "lyrics" only if that particular page
          contains video or lyrics.
        </p>
</li>
<li><b>Brand your titles</b> concisely. The <code>&lt;title&gt;</code> element on your site's home page is
        a reasonable place to include some additional information about your site. For example:
        <blockquote>
&lt;title&gt;ExampleSocialSite, a place for people to meet and mingle&lt;/title&gt;
</blockquote>
        But displaying that text in the <code>&lt;title&gt;</code> element of every single page on
        your site will look repetitive if several pages from your site are returned for the same query. In
        this case, consider including just your <a href="https://developers.google.com/search/docs/appearance/site-names">site name</a>
        at the beginning or end of each <code>&lt;title&gt;</code> element,
        separated from the rest of the text with a delimiter such as a hyphen, colon, or pipe, like
        this:
        <blockquote>
&lt;title&gt;ExampleSocialSite: Sign up for a new account.&lt;/title&gt;
</blockquote>
</li>
<li><b>Make it clear which text is the main title</b> for the page. Google looks at
        various <a href="https://developers.google.com#sources">sources when creating title links</a>, including the main visual title, heading elements,
        and other large and prominent text, and it can be confusing if multiple headings carry the
        same visual weight and prominence. Consider ensuring that your main title is
        distinctive from other text on a page and stands out as being the most prominent on the page
        (for example, using a larger font, putting the title text in the first visible <code>&lt;h1&gt;</code> element on the page, etc).</li>
<li><b>Be careful about disallowing search engines</b> from crawling your pages.
        Using the <a href="https://developers.google.com/search/reference/robots_txt">robots.txt</a> protocol on your site can
        stop Google from crawling your pages, but it may not always prevent them from being indexed.
        For example, Google may index your page if we discover it by following a link from someone
        else's site. If we don't have access to the content on your page, we will rely on off-page
        content to generate the title link, such as anchor text from other sites. To prevent a URL from being indexed, you
        can use the <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code>
       rule</a>.</li>
<li><b>Use the same language and writing system (meaning, the script or alphabet for a given language)
        as the primary content</b> on your pages. For example, if a page is written in Hindi, make
        sure to also write the <code>&lt;title&gt;</code> element in Hindi (don't write title text
        in English or transliterate the title into Latin characters).
        <br/>
        Google tries to show a title link that matches the primary language and writing system of a page.
        If Google determines that a <code>&lt;title&gt;</code> element does not match the writing system or language of the
        page's primary content, we may choose a different text as the title link.</li>
<li><b>Avoid including flight price information in <code>&lt;title&gt;</code>
        elements.</b> Our systems will likely not show price information when generating title
        links for flight pages. This is because pricing for flights can change so fast (sometimes
        every few minutes), that what's shown in title links may not correspond to the actual
        price on the landing page.
      </li>
</ul>

<h2 id="how-title-links-in-google-search-are-created">How title links in Google Search are created</h2>

<p>Google's generation of title links on the Google Search results page is completely automated and
      takes into account both the content of a page and references to it that appear on the
      web. The goal of the title link is to best represent and describe each result.</p>

<p>Google Search uses the following sources to automatically determine title links:</p>

<ul>
<li>Content in <code>&lt;title&gt;</code> elements</li>
<li>Main visual title shown on the page</li>
<li>Heading elements, such as <code>&lt;h1&gt;</code> elements</li>
<li>Content in <code>og:title</code> <code>meta</code> tags</li>
<li>Other content that's large and prominent through the use of style treatments</li>
<li>Other text contained in the page</li>
<li>Anchor text on the page</li>
<li>Text within links that point to the page</li>
<li><a href="https://developers.google.com/search/docs/appearance/site-names#how-to-add-structured-data"><code>WebSite</code> structured data</a></li>
</ul>

<p>
      Keep in mind that Google has to recrawl and reprocess the page to notice updates to these
      sources, which may take a few days to a few weeks. If you've made changes, you can
      <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">request that Google recrawl your pages</a>.
    </p>

<p>
      While we can't manually change title links for individual sites, we're always working
      to make them as relevant as possible. You can help improve the quality of the title link that's
      displayed for your page by following the <a href="https://developers.google.com#page-titles">best practices</a>.
    </p>

<h2 id="issues">Common issues and how Google manages them</h2>

<aside>
<b>Why the title link in search results might differ from the page's
        <code>&lt;title&gt;</code> element or main heading</b>: If we've detected an
      <a href="https://developers.google.com#issues">issue on the page</a>, we may try to generate an improved title link from
      anchors, on-page text, or other <a href="https://developers.google.com#sources">sources</a>.
    </aside>

<p>
      Here are the most common issues we see with title links in search results. To avoid these
      issues, follow the
      <a href="https://developers.google.com#page-titles">best practices for influencing title links</a>.
    </p>

<table>
<tr>
<th>Common issues</th>
</tr>
<tr>
<td><h3 id="half-empty-title-elements">
          Half-empty <code>&lt;title&gt;</code> elements
          </h3></td>
<td>
<p>
            When part of the title text is missing. For example:
          </p>
<blockquote>
&lt;title&gt;| Site Name&lt;/title&gt;
</blockquote>
<p>
          Google Search looks at information in header elements or other large and prominent text on
          the page to produce a title link:
        </p>
<blockquote>Product Name | Site Name</blockquote>
</td>
</tr>
<tr>
<td>
<h3 id="obsolete-title-elements">
            Obsolete <code>&lt;title&gt;</code> elements
          </h3>
</td>
<td>
<p>
            When the same page is used year-after-year for recurring information, but the
          <code>&lt;title&gt;</code> element didn't get updated to reflect the latest date. For example:
          </p>
<blockquote>
&lt;title&gt;2020 admissions criteria - University of Awesome&lt;/title&gt;
</blockquote>
<p>
            In this example, the page has a large, visible title that says "2021 admissions
            criteria", and the <code>&lt;title&gt;</code> element wasn't updated to
            the current date. Google Search may detect this inconsistency and uses the right date from
            the visible title on the page in the title link:
          </p>
<blockquote>2021 admissions criteria - University of Awesome</blockquote>
</td>
</tr>
<tr>
<td>
<h3 id="inaccurate-title-elements">
            Inaccurate <code>&lt;title&gt;</code> elements
          </h3>
</td>
<td>
<p>
            When the <code>&lt;title&gt;</code> elements don't accurately reflect what the page is
          about. For example, the page could have dynamic content with the following <code>&lt;title&gt;</code> element:
          </p>
<blockquote>
<code>&lt;title&gt;</code>Giant stuffed animals, teddy bears, polar bears - Site Name&lt;/title&gt;
</blockquote>
<p>
            Google Search tries to determine if the <code>&lt;title&gt;</code> element isn't
            accurately showing what a page is about. Google Search might modify the title link to
            better help users if it determines that the page title doesn't reflect the page content. For example:
          </p>
<blockquote>Stuffed animals - Site Name</blockquote>
</td>
</tr>
<tr>
<td>
<h3 id="micro-boilerplate-text-in-title-elements">
            Micro-boilerplate text in <code>&lt;title&gt;</code> elements
          </h3>
</td>
<td>
<p>
            When there are repeated boilerplate text in <code>&lt;title&gt;</code> elements for a subset of
          pages within a site. For example, a television website has multiple pages that share the same <code>&lt;title&gt;</code>
          element that omits the season numbers, and it's not clear which page is for what season.
          That produces duplicate <code>&lt;title&gt;</code> elements like this:
          </p>
<blockquote>
&lt;title&gt;My so-called amazing TV show&lt;/title&gt;
</blockquote>
<blockquote>
&lt;title&gt;My so-called amazing TV show&lt;/title&gt;
</blockquote>
<blockquote>
&lt;title&gt;My so-called amazing TV show&lt;/title&gt;
</blockquote>
<p>
            Google Search can detect the season number used in large, prominent title text and insert
            the season number in the title link:
          </p>
<blockquote>Season 1 - My so-called amazing TV show</blockquote>
<blockquote>Season 2 - My so-called amazing TV show</blockquote>
<blockquote>Season 3 - My so-called amazing TV show</blockquote>
</td>
</tr>
<tr>
<td>
<h3 id="no-clear-main-title">
            No clear main title
          </h3>
</td>
<td><p>
          When there's more than one large, prominent heading, and it isn't clear which text is the
          main title of the page. For example, a page has two or more
          headings that use the same styling or heading level. If Google Search detects that
          there are multiple large, prominent headings, it may use the first heading as the text
          for the title link. Consider ensuring that your main heading is distinctive from other text on a
          page and stands out as being the most prominent on the page (for example, using a larger
          font, putting the title text in the first visible <code>&lt;h1&gt;</code> element on the page, etc).
          </p>
</td>
</tr>
<tr>
<td>
<h3 id="mismatch-of-writing-system-or-language-used-in-title-elements">
            Mismatch of writing system or language used in <code>&lt;title&gt;</code> elements
          </h3>
</td>
<td><p>
          When the writing system or language of the text in <code>&lt;title&gt;</code> elements doesn't
          match the writing system or language of the primary text on a page. For example, when a page is
          in written in Hindi, but the title includes text in English or is transliterated into
          Latin characters. If Google detects a mismatch, it may generate a title link that
          better matches the primary content. Consider ensuring that the script and language
          matches what is most prominent on the page.
          </p>
</td>
</tr>
<tr>
<td>
<h3 id="duplication-of-the-site-name-in-the-title-element">
            Duplication of the <a href="https://developers.google.com/search/docs/appearance/site-names">site name</a> in the <code>&lt;title&gt;</code> element
          </h3>
</td>
<td><p>
          In the case of domain-level site names, Google may omit the
          site name from the title link, if it's repetitive with the <a href="https://developers.google.com/search/docs/appearance/site-names">site name that's already shown in the search result</a>.
          </p>
</td>
</tr>
</table>

<h2 id="submitting-feedback-about-title-links">
      Submitting feedback about title links
    </h2>

<p>If you're seeing your pages appear in the search results with modified title links, check whether
      your page has <a href="https://developers.google.com#issues">one of the issues</a> that
      Google adjusts for. If not, consider whether the title link in search results is a better fit for the query.
      To discuss your pages' title links and get feedback about your pages from other site owners, join
      our <a href="https://support.google.com/webmasters/community">Google
      Search Central Help Community</a>.</p>

<devsite-hats-survey></devsite-hats-survey>
