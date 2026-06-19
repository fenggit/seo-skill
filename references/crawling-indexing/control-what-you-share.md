---
source: "https://developers.google.com/search/docs/crawling-indexing/control-what-you-share"
title: "Control what you share with Google"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Control what you share with Google

> Source: https://developers.google.com/search/docs/crawling-indexing/control-what-you-share
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Google supports a variety of ways that allows site owners control what shows up in Google's
  search results. While most people focus on getting their pages indexed, sometimes it's
  important to do the opposite: prevent content from appearing in Search. There are a few
  reasons you might want to hide content from Google:
</p>

<ul>
<li>
<b>To restrict data</b>: You might have data hosted on your site that you want to show
    only to users who are already on your site. You can block Google from crawling such data so
    it doesn't show up in search results.<br/>
    Also keep in mind that certain files published on your site may have metadata that can show
    up in Search.
    <a href="https://developers.google.com/search/docs/crawling-indexing/keep-redacted-information-out">Learn more about keeping redacted information out of Search</a>.
  </li>
<li>
<b>To hide content of less value to your audience</b>: Your website might have low quality
    content that shouldn't show up in Search. For example, if your website allows users to
    create content, some of that content might be
    <a href="https://developers.google.com/search/docs/essentials/spam-policies#user-generated-spam">low quality or even spam</a>.
    Allowing indexing of such content may have a negative effect on your site's ranking in
    Google's search results.
  </li>
<li>
<b>To have Google focus on your important content</b>: If you have a very large site (over
    hundreds of thousands of URLs) and pages with less important content, or if you have a lot
    of duplicate content, you might want to prevent Google from crawling the duplicate or less
    important pages in order to focus on your more important content.
  </li>
</ul>

<h2 id="how-to-block-content">How to block content</h2>

<p>Here are the main ways to block content from appearing in Google:</p>

<table>
<tr><th>Methods</th></tr>
<tr>
<td>
<h3 id="remove-the-content-from-your-site">Remove the content from your site</h3>
</td>
<td>
<p>
<b>Applicable: all content types</b>
</p>
<p>
        Removing content from your site is the best way to ensure that it won't appear in
        Google Search and anywhere else on the Internet.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="password-protect-your-files">Password-protect your files</h3>
</td>
<td>
<p>
<b>Applicable: all content types</b>
</p>
<p>
        If you have confidential or private content on your site, you need to password protect
        it to ensure only authorized users can access it. This will also prevent that content
        from appearing in Google Search, or if it already appears, it will eventually remove
        that content from our search results.
      </p>
</td>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code> rule</a></td>
<td>
<p>
<b>Applicable: all content types</b>
</p>
<p>
        The <code>noindex</code> robots <code>meta</code> tag is a
        rule that tells Google not to index your content or let it appear in Google search
        results. Your content can still be linked to and visited through other web pages, or
        directly visited by users with a link, but the content will not appear in Google search
        results.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="disallow-crawling-with-robots.txt">
        Disallow crawling with
        <a href="https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page#for-non-emergency-image-removal">robots.txt</a>
</h3>
</td>
<td>
<p>
<b>Applicable: images and video</b>
</p>
<p>
        Google only indexes images and videos that Googlebot is allowed to crawl. To prevent
        Googlebot from accessing your media files, use
        <a href="https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page#for-non-emergency-image-removal">robots.txt rules to block the files</a>.
      </p>
</td>
</tr>
<tr>
<td>
<a href="https://support.google.com/webmasters/answer/3035947">Opt out of specific Google properties</a>
</td>
<td>
<p>
<b>Applicable: web pages</b>
</p>
<p>
        You can tell Google not to include content from your site in specific Google properties,
        such as
        <a href="https://www.google.com/shopping">Google Shopping</a>,
        <a href="https://www.google.com/travel/hotels">Google Hotels</a>, and vacation rentals.
      </p>
</td>
</tr>
</table>

<h2 id="remove-existing-content-from-google">Remove existing content from Google</h2>

<p>
  If the content hosted on your site is already appearing in Google, you can request the
  removal of those search results. Learn how to
  <a href="https://developers.google.com/search/docs/crawling-indexing/remove-information">remove a page hosted on your site from Google</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
