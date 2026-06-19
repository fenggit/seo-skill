---
source: "https://developers.google.com/search/docs/appearance/structured-data/speakable"
title: "Speakable ( Article , WebPage ) structured data (BETA)"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Speakable ( Article , WebPage ) structured data (BETA)

> Source: https://developers.google.com/search/docs/appearance/structured-data/speakable
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<aside>This feature is in beta and subject to change. We're currently developing this
  feature and you may see changes in requirements or guidelines.</aside>

<p>The <code>speakable</code> <a href="https://schema.org/">schema.org</a> property
  identifies sections within an article or webpage that are best suited for audio playback using
  text-to-speech (TTS). Adding markup allows search engines and other applications to identify content
  to read aloud on Google Assistant-enabled devices using TTS. Web pages with <code>speakable</code>
  structured data can use the Google Assistant to distribute the content through new channels and
  reach a wider base of users.</p>

<p>The Google Assistant uses <code>speakable</code> structured data to answer topical news queries
  on smart speaker devices. When users ask for news about a specific topic, the
  Google Assistant returns up to three articles from around the web and supports audio playback using
  TTS for sections in the article with <code>speakable</code> structured data. When the
  Google Assistant reads aloud a <code>speakable</code> section, it attributes the source and sends
  the full article URL to the user's mobile device through the Google Assistant app.</p>

<h2 id="example">Example</h2>

<p>The following is an example of <code>speakable</code> structured data using JSON-LD code and the
xPath <code>content-locator</code> value:</p>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Speakable markup example&lt;/title&gt;
    &lt;meta name="description" content="This page is all about the quick brown fox" /&gt;
    &lt;script type="application/ld+json"&gt;
    {
     "@context": "https://schema.org/",
     "@type": "WebPage",
     "name": "Quick Brown Fox",
     "speakable":
     {
      "@type": "SpeakableSpecification",
      "xPath": [
        "/html/head/title",
        "/html/head/meta[@name='description']/@content"
        ]
      },
     "url": "https://www.example.com/quick-brown-fox"
     }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="country-availability">Country and language availability</h2>

<p>The <code>speakable</code> property works for users in the U.S. that have Google Home devices
      set to English, and publishers that publish content in English. We hope to launch in other
      countries and languages as soon as sufficient number of publishers have implemented
      <code>speakable</code>.<p>
<h2 id="getting-started">Getting started</h2>
<p>For your news content to be eligible as answers to topical news queries, follow these steps:</p>
<ol>
<li>Make sure that you follow <a href="https://developers.google.com#guidelines">our guidelines</a>.</li>
<li>Add <a href="https://developers.google.com#structured-data-type-definitions"><code>speakable</code> structured data</a>
        to your web page.</li>
</ol>
<h2 id="guidelines">Guidelines</h2>
<p>You must follow these guidelines for <code>speakable</code> content to be eligible to appear
      in news results.
    <ul>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">Structured data general guidelines</a></li>
</ul>
<h3 id="technical-guidelines">Technical guidelines</h3>
<p>Follow these guidelines when implementing <code>speakable</code> markup for Google Assistant.</p>
<ul>
<li>Don't add <code>speakable</code> structured data to content that may sound confusing in
        voice-only and voice-forward situations, like datelines (location where the story was reported),
        photo captions, or source attributions.</li>
<li>Rather than highlighting an entire article with <code>speakable</code> structured data,
        focus on key points. This allows listeners to get an idea of the story and not have the TTS
        readout cut off important details.</li>
</ul>
<h3 id="content-guidelines">Content guidelines</h3>
<p>Follow these guidelines when writing content that you intend to mark up with
      <code>speakable</code> structured data.</p>
<ul>
<li>Content indicated by <code>speakable</code> structured data must have concise headlines
        and/or summaries that provide users with comprehensible and useful information.</li>
<li>If you include the top of the story in <code>speakable</code> structured data, we suggest
        that you rewrite the top of the story to break up information into individual sentences so
        that it reads more clearly for TTS.</li>
<li>For optimal audio user experiences, we recommend around 20-30 seconds of content per
        section of <code>speakable</code> structured data, or roughly two to three sentences.</li>
</ul>
<h2 id="structured-data-type-definitions">Structured data type definitions</h2>
<p><a href="https://pending.schema.org/speakable">Speakable</a> is used by the
      <a href="https://pending.schema.org/Article"><code>Article</code></a> or
      <a href="https://pending.schema.org/WebPage"><code>Webpage</code></a> object.
      The full definition of <code>speakable</code> is available at
      <a href="https://schema.org/speakable">schema.org/speakable</a>. You must
      include the required properties for your content to be eligible for this feature.</p>
<p>The <code>speakable</code> property can be repeated an arbitrary number of times, with two
      kinds of possible <code>content-locator</code> values: CSS selectors and xPaths. Use one of
      the following properties:</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>cssSelector</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Addresses content in the annotated pages (such as class attribute). Use either
            <code>cssSelector</code> or <code>xPath</code>; don't use both. For example:</p>
<devsite-code><pre>"speakable":
  {
  "@type": "SpeakableSpecification",
  "cssSelector": [
    ".headline",
    ".summary"
  ]
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>xPath</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code>
<p>Addresses content using xPaths (assuming an XML view of the content). Use either
               <code>cssSelector</code> or <code>xPath</code>; don't use both. For example:</p>
<devsite-code><pre>"speakable":
  {
  "@type": "SpeakableSpecification",
  "xPath": [
    "/html/head/title",
    "/html/head/meta[@name='description']/@content"
  ]
}</pre></devsite-code>
</p></td>
</tr>
</tbody>
</table>
<h2 id="troubleshooting">Troubleshooting</h2>
<p>
    If you're having trouble implementing or debugging structured data, here are some resources that
    may help you.
  </p>
<ul>
<li>If you're using a content management system (CMS) or someone else is taking care of your site,
      ask them to help you. Make sure to forward any Search Console message that details the issue to them.</li>
<li>Google does not guarantee that features that consume structured data will show up in search results.
      For a list of common reasons why Google may not show your content in a rich result, see the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General Structured Data Guidelines</a>.</li>
<li>You might have an error in your structured data. Check the
      <a href="https://support.google.com/webmasters/answer/13300873">list of structured data errors</a>
      and the <a href="https://support.google.com/webmasters/answer/9166415">Unparsable structured data report</a>.</li>
<li>If you received a structured data manual action against your page, the structured data on
      the page will be ignored (although the page can still appear in Google Search results). To fix
      <a href="https://support.google.com/webmasters/answer/9044175#zippy=%2Cstructured-data-issue">structured data issues</a>, use the <a href="https://support.google.com/webmasters/answer/9044175">Manual Actions report</a>.
    </li>
<li>Review the <a href="https://developers.google.com#guidelines">guidelines</a> again to identify if your content isn't compliant
      with the guidelines. The problem can be caused by either spammy content or spammy markup usage.
        However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to
        identify these issues.
    </li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Troubleshoot missing rich results / drop in total rich results</a>.</li>
<li>Allow time for re-crawling and re-indexing. Remember that it may take several days after
      publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the
      <a href="https://developers.google.com/search/help/crawling-index-faq">Google Search crawling and indexing FAQ</a>.
    </li>
<li>Post a question in the <a href="https://support.google.com/webmasters/community">Google Search Central forum</a>.</li>
</ul>
<h3 id="trigger-content">Can't trigger content</h3>
<p> <b>Problem</b>: You can't trigger your content
      through the Google Assistant using TTS audio.</p>
<p> <b>Fix the issue</b></p>
<ol>
<li>Try the following voice commands:
        <ul>
<li>"What's the latest news about $topic?"</li>
<li>"What's the latest on $topic?"</li>
<li>"Play news about $topic."</li>
</ul>
</li>
<li>If you're still having trouble, it may be because ranking is determined algorithmically.
          The Google Assistant provides up to three articles from different news publications through
          TTS audio playback. For more information about how Google ranks articles, see
          <a href="https://www.google.com/search/howsearchworks/">How Search works</a>.
        </li>
</ol>
<h2 id="more-audio-solutions">More audio solutions</h2>
<p>In addition to <code>speakable</code> structured data, you can use other Google Assistant
      audio solutions for your news content, such as advanced integration of Google Assistant for
      your own custom applications. For example, allowing users to interact with the app through
      Google Assistant. For more information, see the <a href="https://developers.google.com/actions">Actions on Google developer
      guide</a>.</p>
<devsite-hats-survey></devsite-hats-survey>
</p></p></p>
