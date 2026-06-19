---
source: "https://developers.google.com/search/docs/specialty/explicit/guidelines"
title: "Guidelines for sites with explicit content"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Guidelines for sites with explicit content

> Source: https://developers.google.com/search/docs/specialty/explicit/guidelines
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Many users prefer not to have explicit content shown in their search results, and Google has
  systems in place to help users filter explicit content. If your site hosts explicit or adult
  content, you can help Google understand the nature of your site and content, which can help
  Google to more accurately categorize your site and ensure user preference regarding explicit
  content.
</p>

<aside>
<b>Is your site being incorrectly flagged as explicit?</b> Check our <a href="https://developers.google.com/search/docs/specialty/explicit/troubleshooting">troubleshooting guide</a>
   for more on how to confirm if your site has been incorrectly categorized and how to fix the issue.
</aside>

<h2 id="how-google-handles-explicit-content">How Google handles explicit content in Search results</h2>

<p>
  Google uses multiple systems to protect users from being exposed to unexpected explicit results.
  Our algorithms detect user intention and rank results accordingly, weighing result quality and
  the relevance of explicit results to user queries. With SafeSearch, we help users to filter out
  explicit content.
</p>

<h3 id="how-safesearch-works">How SafeSearch works</h3>

<p>
  SafeSearch is designed to filter results that lead to visual depictions of:
</p>

<ul>
<li>Explicit sexual content of any type, including pornography</li>
<li>Nudity</li>
<li>Photo-realistic sex toys</li>
<li>Sex-oriented dating or escort services</li>
<li>Violence or gore</li>
<li>Links to pages containing explicit content</li>
</ul>

<p>
  For example, SafeSearch is designed to filter out pages that contain images or videos that
  contain exposed breasts or genitals, as well as to filter pages with links, pop-ups, or ads that
  display or point to explicit content. It also aims to allow explicit content when it has an
  educational, documentary, scientific, or artistic (EDSA) value. SafeSearch relies on automated
  systems that use machine learning and a variety of signals to identify explicit content,
  including text, images, and videos on the hosting web page and in links.
</p>

<p>
  Even when SafeSearch is off or set to blur, Google's ranking and language understanding systems
  work to prevent unwanted exposure to sexually explicit and graphic violent content. Using query
  understanding algorithms, Google Search is designed to detect whether searches are seeking out
  explicit content, helping reduce the chances of encountering unwanted explicit search results.
</p>

<p>
  Regardless of your SafeSearch setting, Google removes pages that violate our
  <a href="https://support.google.com/websearch/answer/10622781">content policies</a> (such as child
   sexual abuse material). We also remove pages upon user request for
  <a href="https://support.google.com/websearch/troubleshooter/3111061">personal information removal</a>
   (for example content involving <a href="https://support.google.com/websearch/answer/6302812">explicit personal imagery created or shared without consent</a>,
    or <a href="https://support.google.com/websearch/answer/9116649">explicit non-consensual fake content</a>).
</p>

<h3 id="how-google-handles-removals">How Google handles sites with a significant amount of removals of violative sexually explicit content</h3>

<p>
  If we process a significant volume of valid removal requests involving a particular site, we use that as
  a signal to improve our results. In particular, regarding sexually explicit content:
</p>

<ul>
<li><b>CSAM removals</b>: We always remove child sexual abuse material (CSAM) when it's
    identified, either automatically or through the legal removals process. We also demote all
    content from sites with a significant proportion of CSAM content.</li>
<li><b>Explicit personal information removals</b>: We demote all pages from sites that receive a
    significant volume of personal removals of content involving
    <a href="https://support.google.com/websearch/answer/6302812">explicit personal imagery created or shared without consent</a>
    or <a href="https://support.google.com/websearch/answer/9116649">explicit non-consensual fake content</a>.</li>
</ul>

<p>
  For more information on our ranking systems, check out our <a href="https://developers.google.com/search/docs/appearance/ranking-systems-guide#removals">removal-based demotion systems</a>
   and <a href="https://developers.google.com/search/docs/essentials/spam-policies#other-behaviors-that-can-lead-to-demotion-or-removal">spam policies</a>.
</p>

<h2 id="best-practices">Best practices</h2>

<p>
  By following these best practices, you not only help ensure that users see the results they expect
  and foster a safer online environment for everyone, but also help ensure your target audience can
  find your content through Google Search.
</p>

<ol>
<li><a href="https://developers.google.com#prevent-user-generated-harmful-content">Prevent user-generated harmful content on your platform</a>.</li>
<li><a href="https://developers.google.com#allow-google-to-fetch">Allow Google to fetch your video content files</a>.</li>
<li><a href="https://developers.google.com#allow-googlebot-to-crawl">Allow Googlebot to crawl without age gate</a>.</li>
<li><a href="https://developers.google.com#group-explicit-pages">Group explicit pages in a separate domain or subdomain</a>.</li>
<li><a href="https://developers.google.com#mark-specific-pages">Mark specific pages as explicit with metadata</a>.</li>
</ol>

<h3 id="prevent-user-generated-harmful-content">Prevent user-generated harmful content on your platform</h3>

<p>
  To foster a safer online environment for users, we recommend that platforms featuring sexually
  explicit content implement publisher verification and content moderation processes. Adopting these
  measures is a best practice that helps manage content responsibly and mitigate risks associated
  with potentially harmful or illegal material, such as CSAM and
  non-consensual explicit content.
</p>

<h4 id="implement-proactive-csam-detection">Implementing proactive CSAM detection in user-generated
  content</h4>

<p>
  To prevent the distribution of child sexual abuse material, we recommend that platforms use
  industry-standard techniques such as hash matching for detecting known violative content and
  classifiers for detecting novel content. By proactively identifying and flagging potentially
  violative content, you can significantly enhance the safety of your platforms and contribute to
  the broader effort of combating child exploitation.
</p>

<p>
  Learn more about our content safety tools and <a href="https://protectingchildren.google/">Google's commitment to fighting child sexual abuse and exploitation</a>.
</p>

<h3 id="allow-google-to-fetch">Allow Google to fetch your video content files </h3>

<p>
  Allowing Googlebot to <a href="https://developers.google.com/search/docs/appearance/video#allow-fetch">fetch your video files</a>
  enables Google to understand the video content and reduces the chance of exposing users to
  violative explicit content, such as CSAM and non-consensual explicit content.
</p>

<p>
  If you don't allow Google to fetch your video content files, Google can't run automated
  protections against <a href="https://support.google.com/websearch/answer/10622781#zippy=%2Cchild-sexual-abuse-imagery-or-exploitation-material">egregious violations such as CSAM</a>.
  Content that can't be fetched may pose a risk to our users, so Google may demote or filter such
  pages where the embedded video content is unavailable and our automated systems determine that
  the page may contain explicit content. Not allowing Googlebot to fetch your video files may
  significantly affect the ranking of your explicit pages on Google Search, and especially in Video
  mode.
</p>

<aside>
  If you're concerned about exposing your video file too broadly, you can also verify if Googlebot
  requests to your server <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">really are from Google</a>.
</aside>

<h3 id="allow-googlebot-to-crawl">Allow Googlebot to crawl without age gate</h3>

<p>
  If you have content behind an age gate or other access restriction, be sure to allow Googlebot to
  crawl your content without triggering the age gate. You can do this by
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">verifying Googlebot requests</a> and
  serving the content without age gate.
</p>

<p>
  If you don't allow Googlebot to crawl without triggering the age gate, it may cause your site to
  rank poorly on Google Search. Google might not be able to fetch your content, including image or
  video bytes, and therefore not be able to effectively rank that page for relevant queries.
  Additionally, if you host some non-explicit content behind age-gate and Googlebot cannot see it,
  there is a higher chance that this content or even the whole site gets classified automatically
  as explicit, which will make it ineligible to appear when the SafeSearch filter is on.
</p>

<h3 id="group-explicit-pages">Group explicit pages in a separate domain or subdomain</h3>

<p>
  If your site contains significant amounts of explicit content and non-explicit content, we
  recommend grouping the explicit pages on a separate domain or subdomain. For example, you could
  host your explicit pages on <code>https://explicit.example.com/...</code>, and your non-explicit
  pages on <code>https://www.example.com/...</code>.
</p>

<p>
  If you don't group pages separately, our systems might determine that your entire site seems
  explicit in nature and filter the entire site when the SafeSearch filter is on, even if some pages
  might not be explicit.
</p>

<aside>It's not necessary to use the word "explicit" in the domain. It only matters
  that the pages are grouped together on another domain or subdomain that's separate from your
  non-explicit pages.
</aside>

<h3 id="mark-specific-pages">Mark specific pages as explicit with metadata</h3>

<p>
  Google has algorithms to automatically detect explicit pages, including text, images, and videos.
  While not necessary, adding metadata can be be a practical way for you to tag a few explicit pages
  on your site or if you want to be sure that a particular page is filtered for SafeSearch users:
</p>

<ul>
<li><a href="https://developers.google.com#add-metadata">Add metadata to pages with explicit content</a>.</li>
<li><a href="https://developers.google.com#use-video-family-friendly-tag">Use the <code>&lt;video:family_friendly&gt;</code> tag in your video sitemap</a>.</li>
</ul>

<h4 id="add-metadata">Add metadata to pages with sexually explicit content</h4>

<p>
  To mark a particular page as explicit, add <a href="https://developers.google.com/search/docs/crawling-indexing/special-tags#rating">rating markup</a>
  with the <code>adult</code> value either as a
  <a href="https://developers.google.com/search/docs/crawling-indexing/special-tags#rating"><code>meta</code> tag</a> or an HTTP response header.
  We recommend adding this tag to any page with sexually explicit content.
</p>

<devsite-code><pre>&lt;meta name="rating" content="adult"&gt;</pre></devsite-code>

<p>Google also recognizes <code>&lt;meta name="rating" content="RTA-5042-1996-1400-1577-RTA"&gt;</code>
  as an equivalent way to identify pages with sexually explicit content. Either tag is fine; it's
  not required to add both tags.
</p>

<aside>If you use a CMS, such as Wix, WordPress, or Blogger, you might not be able to
  edit your HTML directly, or you might prefer not to. Instead, your CMS might have a search engine
  settings page or some other mechanism to tell search engines about <code>meta</code> tags. If you want to add a
  <code>meta</code> tag to your website, search for instructions about modifying the <code>&lt;head&gt;</code> of
  your page on your CMS (for example, search for "wix add meta tags").
</aside>

<h4 id="use-video-family-friendly-tag">Use the <code>&lt;video:family_friendly&gt;</code> tag in your video sitemap</h4>

<p>
  If you have a range of videos on your site, including content appropriate for all ages as well as
  sexually explicit or content that contains graphic violence, make use of the
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps#family-friendly"><code>&lt;video:family_friendly&gt;</code>
  tag in your video sitemap</a>. You only need to use this tag (set to <code>no</code>) for
  videos that are explicit. This helps Google understand which videos on your site shouldn't appear
  when SafeSearch filtering is enabled.
</p>

<devsite-hats-survey></devsite-hats-survey>
