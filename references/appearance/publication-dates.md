---
source: "https://developers.google.com/search/docs/appearance/publication-dates"
title: "Influence your byline dates in Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Influence your byline dates in Google Search

> Source: https://developers.google.com/search/docs/appearance/publication-dates
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>A <i>byline date</i> is the date that Google estimates that the web page was updated or published.
      When Google can determine the byline date of your page or video, it can expose this information
      in Search results, if this information is considered to be useful to
      the user. You can provide information to help Google determine the byline date.</p>

<p>Google doesn't depend on a single date factor because all factors can be
      prone to issues. That's why our systems look at several factors to determine our best estimate
      of when a page was published or significantly updated.</p>

<h2 id="how-to-provide-date-information-to-google">How to provide date information to Google</h2>

<p>To provide date information to Google, follow these steps:</p>

<ol>
<li>Follow the <a href="https://developers.google.com#guidelines">best practices for influencing byline dates</a>.</li>
<li>Add a user-visible date to the page and feature it prominently. Label
        your dates appropriately with text like "Publish" or "Last updated". Here are some examples
        of how you can highlight date information about a web page:
            <ul>
<li><b>Posted Feb 4, 2019</b></li>
<li><b>Published February 4, 2019</b></li>
<li><b>Last updated: Feb 14, 2018</b></li>
<li><b>Updated Feb 14, 2019 8pm ET</b></li>
</ul>
<aside>You can provide a publication date and/or a last updated date.</aside>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Analyzing Google Search traffic drops&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
    <strong>&lt;p&gt;
      Posted Tuesday, July 20, 2021
    &lt;/p&gt;</strong>
    &lt;p&gt;
      Suppose you open Search Console and find out that your Google Search traffic dropped. What should you do?
    &lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</li>
<li>Specify dates with <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a>.
        We recommend that you add a subtype of
        <a href="https://schema.org/CreativeWork"><code>CreativeWork</code></a>
        (such as <a href="https://developers.google.com/search/docs/appearance/structured-data/article"><code>Article</code></a>,
        <a href="https://schema.org/BlogPosting"><code>BlogPosting</code></a>,
        or <a href="https://developers.google.com/search/docs/appearance/structured-data/video"><code>VideoObject</code></a>),
        and specify the <code>datePublished</code> and/or <code>dateModified</code> fields.
        <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">Be sure to follow Google's structured data guidelines</a>
        to help our crawlers understand your article dates.
        <devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Analyzing Google Search traffic drops&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "NewsArticle",
      "headline": "Analyzing Google Search traffic drops",
      <strong>"datePublished": "2021-07-20T08:00:00+08:00",
      "dateModified": "2021-07-20T09:20:00+08:00"</strong>
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
    &lt;p&gt;
      Posted Tuesday, July 20, 2021
    &lt;/p&gt;
    &lt;p&gt;
      Suppose you open Search Console and find out that your Google Search traffic dropped. What should you do?
    &lt;/p&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</li>
</ol>

<h2 id="guidelines">
      Best practices for influencing byline dates
    </h2>

<aside>While Google doesn't guarantee that a byline date, whether visible or in structured data, will be
      shown in search results, following these guidelines does help our algorithms find and process
      the information.</aside>

<ul>
<li><b>The date is required; the time is not:</b> However, we recommend
        you provide a time and timezone in markup for added precision.</li>
<li><b>If you choose to specify the timezone,</b> provide the <a href="https://en.wikipedia.org/wiki/ISO_8601#Time_zone_designators">correct timezone</a>,
        taking into account <a href="https://en.wikipedia.org/wiki/Daylight_saving_time">daylight saving time</a>
        as appropriate.</li>
<li><b>Make your dates and times consistent.</b> Ensure that the date (and optional
        time and timezone) match between the equivalent user-visible and structured values. Time
        and timezone are optional in user-visible data even if provided in structured data.</li>
<li><b>Don't specify future dates, or the date of the action described on the page.</b>
        The dates must describe the publication or update date of the page, not the stories or events
        described therein. You can add <a href="https://developers.google.com/search/docs/appearance/structured-data/event">Event markup</a> to the
        page to describe the activities listed on the page, if you like.</li>
<li><b>Minimize the presence of other dates on the page:</b> If you've followed the
        best practices and find incorrect dates are being selected, consider removing some or
        all other dates that appear on the page.</li>
<li><b>If your page is intended to show up in Google News search</b>,
          follow <a href="https://support.google.com/news/publisher-center/answer/9607104">these additional guidelines</a>.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
