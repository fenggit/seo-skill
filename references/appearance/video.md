---
source: "https://developers.google.com/search/docs/appearance/video"
title: "Video SEO best practices"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Video SEO best practices

> Source: https://developers.google.com/search/docs/appearance/video
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>If you have videos on your site, following these video SEO best practices can help more people
  find your site through video results on Google. Videos can appear in several different places on
  Google, including the main search results page, Video mode, Google Images, and <a href="https://developers.google.com/search/docs/appearance/google-discover">Discover</a>:
</p>

<img alt="Video content in Google search results, the video tab, and Discover" src="https://developers.google.com/static/search/docs/images/video-on-google.png"/>

<p>
  Optimize your videos to appear on Google by following these best practices:
</p>

<ol>
<li><a href="https://developers.google.com#help-google-find">Help Google find your videos</a></li>
<li><a href="https://developers.google.com#indexing-criteria">Ensure your videos can be indexed</a></li>
<li><a href="https://developers.google.com#enable-search-features">Enable specific video features</a></li>
<li><a href="https://developers.google.com#remove">Remove, restrict, or update your videos as needed</a></li>
<li><a href="https://developers.google.com#monitor">Monitor your videos with Search Console</a></li>
<li><a href="https://developers.google.com#troubleshoot">Troubleshoot video issues</a></li>
</ol>

<h2 id="help-google-find">Help Google find your videos</h2>

<p>The <a href="https://developers.google.com/search/docs/essentials/technical">technical requirements</a> for getting your
  content in Google's search results applies to videos too. There are some additional requirements
  to making your videos eligible to be discovered, crawled, and indexed by Google Search:</p>

<ul>
<li>Use HTML elements commonly used for embedding videos. Google can find videos referenced by a
    <code>&lt;video&gt;</code>,
    <code>&lt;embed&gt;</code>, <code>&lt;iframe&gt;</code>, or <code>&lt;object&gt;</code> element.</li>
<li>Don't use <a href="https://wikipedia.org/wiki/URI_fragment">fragment identifiers</a>
    to load the video, as Google Search doesn't generally support URL fragments.</li>
<li>If you're using JavaScript to inject the video, make sure that it
    <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics">appears in the rendered HTML in the URL inspection tool</a>.
  </li>
<li>If you're using a media API (for example, the <a href="https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API">Media Source API</a>),
    make sure the HTML video container element is still injected even if the media API call fails
    (in addition to providing metadata about the video). That way Google can still locate the
    position of the video container even if there's an issue with calling the media API.
  </li>
<li>Don't rely on user actions (such as swiping, clicking, or typing) to load the video. </li>
</ul>

<p>
  To make it easier for Google to find your videos, we recommend providing metadata about the video.
  We support <a href="https://developers.google.com/search/docs/appearance/structured-data/video">structured data</a>,
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">video sitemaps</a>, and the
  <a href="https://ogp.me/">Open Graph protocol (OGP)</a>.
</p>

<h2 id="indexing-criteria">Ensure your videos can be indexed</h2>

<p>
  To be eligible for video features, a video must meet the following indexing requirements:
</p>

<ul>
<li>The <a href="https://developers.google.com#watch-page">watch page</a> must be indexed.</li>
<li>The indexed watch page must be performing well in Search before its video can be considered for
    indexing.
    <aside>Just because the watch page is indexed doesn't mean that the video will also
      be indexed.
    </aside>
</li>
<li>The video must be embedded on a watch page.</li>
<li>The video can't be hidden behind other elements.
    <aside>If you're using a paywall (for example, users need to sign in or subscribe
      before seeing the video), add <a href="https://developers.google.com/search/docs/appearance/structured-data/paywalled-content">paywall structured data</a>
      so that Google can still find and index the video.
    </aside>
</li>
<li>The video must have a <a href="https://developers.google.com#valid-thumbnail">valid thumbnail</a> that's available at a
    <a href="https://developers.google.com#stable-url">stable URL</a>.
  </li>
</ul>

<h3 id="supported-video-files">Use a supported video file type</h3>

<p>
  To be eligible for video features, use a supported video file type. Google can process the
  following video file types:
  3GP, 3G2, ASF, AVI, DivX, M2V, M3U, M3U8, M4V, MKV, MOV, MP4, MPEG, OGV, QVT, RAM, RM, VOB, WebM, WMV, and XAP.
</p>

<p>
<a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/Data_URLs">Data URLs</a>
  aren't supported.
</p>

<h3 id="stable-url">Use stable URLs</h3>

<p>
  Some CDNs use quickly expiring URLs. If the video's thumbnail URL changes too often, Google may not be able to
  successfully index your videos. To make sure your videos can be indexed, use a single unique
  and stable thumbnail URL for each video.
</p>

<p>
  To make your videos <a href="https://developers.google.com#enable-search-features">eligible for specific features</a> like key
  moments and video previews, make sure your video files are available at stable URLs too. This also
  helps Google discover and process the videos consistently, confirm they are still available, and
  collect signals on the videos.
</p>

<p>
  If you are concerned about bad actors (for example, hackers or spammers) accessing your content,
  you can <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">verify Googlebot</a> before
  displaying a stable version of your media URLs. For example, you can choose to serve the
  <a href="https://developers.google.com/search/docs/appearance/structured-data/video#content-url"><code>contentUrl</code></a>
  property only to trusted clients like Googlebot, whereas other clients accessing your page  wouldn't
  see that field. With this setup, only trusted clients will be able to access the location of
  your video file.
</p>

<h3 id="watch-page">Create a dedicated watch page for each video</h3>

<p>
  To be eligible for video features (including video results on the main search results page, Video
  mode, <a href="https://developers.google.com/search/docs/appearance/video#key-moments">Key Moments</a>, the
   <a href="https://developers.google.com/search/docs/appearance/video#live-badge">Live Badge</a>, and other rich formats),
   create a dedicated watch page for each video, if it makes sense for your business.
</p>

<img alt="a web page where the video is the main content on the page" src="https://developers.google.com/static/search/docs/images/dedicated-video-page.png"/>

<p>
  A <i>watch page</i>'s main purpose is to show users a single video. The
  following pages are watch pages because watching an individual video is the main reason the user
  is visiting the page:
</p>

<ul>
<li>A video landing page</li>
<li>A TV episode video player page</li>
<li>A news video watch page</li>
<li>A sports highlight page</li>
<li>An events clip page</li>
</ul>

<p>
  These pages aren't watch pages because the video is complementary to the rest of the content on
  the page:
</p>

<ul>
<li>A blog post that reviews an embedded video</li>
<li>A product page with a 360 video of a product</li>
<li>A video category page that lists multiple videos of equal prominence</li>
<li>A movie review page with an embedded movie trailer</li>
</ul>

<p>
  Make sure each watch page has a page title and description that are unique to that video. For tips,
  check our best practices for writing good <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles">titles</a>
  and <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">descriptions</a>.
</p>

<aside>It's fine to include the same video on both a watch page and another page
  alongside other information, like a news article or a product detail page; a non-watch page can
  still be eligible to appear as a <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result">text result</a>
  and <a href="https://developers.google.com/search/docs/appearance/structured-data/video">Google Image result with a video badge</a>.
</aside>

<h3 id="using-third-party-embedded-players">Using third-party embedded players</h3>

<p>
  If your website embeds videos from third-party platforms like YouTube, Vimeo, or Facebook, Google
  may index the video both on your web page and on the third-party platform's equivalent page. Both
  versions may appear in video features on Google, as long as the pages meet the
  <a href="https://developers.google.com#indexing-criteria">video indexing criteria</a>.
</p>

<p>
  For your own watch page where you've embedded the third-party player, we still recommend that you
  <a href="https://developers.google.com#structured-data">provide structured data</a>, and you may
  also include these pages in your <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">video sitemaps</a>.
  To be eligible for more video features, check with your video host to ensure they allow Google to
  <a href="https://developers.google.com#allow-fetch">fetch your video file</a>.
</p>

<h2 id="which-url-is-which">Which URL is which?</h2>

<p>There are several URLs associated with a video. Here's a summary of the main ones:</p>

<img alt="URLs on a video page" src="https://developers.google.com/static/search/docs/images/diagram-urls-in-page.png"/>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>URLs related to the video</th></tr>
</thead>
<tbody>
<tr>
<td>
<b>1. Watch page</b>
</td>
<td>
<p>The URL of the watch page that's embedding the video. If you're using a video sitemap,
          this URL is the value for the <code>&lt;loc&gt;</code> video sitemap tag.</p>
<devsite-code><pre>
&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"&gt;
&lt;url&gt;
&lt;loc&gt;<strong>https://example.com/videos/some_video_landing_page.html</strong>&lt;/loc&gt;
  &lt;video:video&gt;
  ...
</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<b>2. Video player</b>
</td>
<td>
<p>The URL of a specific player for the video. This is often the <code>src</code> value for
          an <code>&lt;iframe&gt;</code> element in the HTML of the watch page:</p>
<devsite-code><pre>&lt;iframe src="<strong>https://example.com/videoplayer.php?video=123</strong>" width="640" height="360" frameborder="0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen&gt;&lt;/iframe&gt;</pre></devsite-code>
<hr/>
<p><b>How to provide the URL</b></p>
<p>If you're using structured data, provide the video player URL as the value for the
          <code>VideoObject.embedUrl</code> property.</p>
<devsite-code><pre>"embedUrl": "<strong>https://example.com/videoplayer.php?video=123</strong>"</pre></devsite-code>
<p>If you're using a video sitemap, provide the video player URL as the value for the <code>&lt;video:player_loc&gt;</code> tag.</p>
<devsite-code><pre>
&lt;video:player_loc&gt;<strong>https://example.com/videoplayer.php?video=123</strong>&lt;/video:player_loc&gt;
</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<b>3. Video file</b>
</td>
<td>
<p>The URL of the video file's actual content bytes, which could be hosted on the embedding
          site, a CDN, or on a streaming service.</p>
<p>In the <code>&lt;object&gt;</code> element, the video file's URL is the value of the
            <code>data</code> attribute:</p>
<devsite-code><pre>&lt;object data="<strong>https://streamserver.example.com/video/123/file.mp4</strong>" width="400" height="300"&gt;&lt;/object&gt;</pre></devsite-code>
<p>In the <code>&lt;video&gt;</code> element, the video file's URL is the value of the
             <code>src</code> attribute of the <code>&lt;source&gt;</code> element:</p>
<devsite-code><pre>&lt;video controls width="250"&gt;
  &lt;source src="<strong>https://streamserver.example.com/video/123/file.webm</strong>" type="video/webm" /&gt;
  &lt;source src="<strong>https://streamserver.example.com/video/123/file.mp4</strong>" type="video/mp4" /&gt;
&lt;/video&gt;</pre></devsite-code>
<p>In the <code>&lt;embed&gt;</code> element, the video file's URL is the value of the <code>src</code> attribute:</p>
<devsite-code><pre>&lt;embed type="video/webm" src="<strong>https://streamserver.example.com/video/123/file.mp4</strong>" width="400" height="300"&gt;&lt;/embed&gt;</pre></devsite-code>
<hr/>
<p><b>How to provide the URL</b></p>
<p>If you're using structured data, provide the video file's URL as the value for the
          <code>VideoObject.contentUrl</code> property.
        </p>
<devsite-code><pre>"contentUrl": "<strong>https://streamserver.example.com/video/123/file.mp4</strong>"</pre></devsite-code>
<p>If you're using a video sitemap, provide the video file's URL as the value for the
          <code>&lt;video:content_loc&gt;</code> tag.</p>
<devsite-code><pre>
&lt;video:content_loc&gt;<strong>https://streamserver.example.com/video/123/file.mp4</strong>&lt;/video:content_loc&gt;
</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<h3 id="valid-thumbnail">Provide a high-quality video thumbnail</h3>

<p>
  To be eligible to appear in video features, a video must have a valid thumbnail image. If you
  <a href="https://developers.google.com#allow-fetch">allow Google to fetch your video files</a>, Google will try to
  automatically generate a thumbnail for you.
</p>

<p>
  However, you can influence which thumbnail is shown in video features by providing your preferred
  thumbnail through one of the following metadata sources:
</p>

<ul>
<li>If you're using the <code>&lt;video&gt;</code> HTML element, specify the <code>poster</code>
    attribute.</li>
<li>In a video sitemap (including mRSS), specify the <code>&lt;video:thumbnail_loc&gt;</code> tag (or
     <code>&lt;media:thumbnail&gt;</code> respectively).</li>
<li>For structured data, specify the <code><a href="https://developers.google.com/search/docs/appearance/structured-data/video#thumbnail-url"><code>thumbnailUrl</code></a></code>
    property.
  </li>
<li>For <a href="https://ogp.me/">OGP</a>, specify the <code>og:video:image</code> property.</li>
</ul>

<p>
  If you choose to specify multiple metadata sources (for example, specifying a thumbnail in both
  your sitemap and structured data), make sure you're using the same thumbnail URL per video across
  all metadata.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Video thumbnail specifications</th></tr>
</thead>
<tbody>
<tr>
<td>
<b>Supported thumbnail formats</b>
</td>
<td>BMP, GIF, JPEG, PNG, WebP, SVG, and AVIF</td>
</tr>
<tr>
<td>
<b>Size</b>
</td>
<td>Minimum 60x30 pixels, larger preferred.</td>
</tr>
<tr>
<td>
<b>Location</b>
</td>
<td>
        The thumbnail file must be accessible by Googlebot and Googlebot Images (don't block the
        file with <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a> or a login
        requirement). Make sure that the file is consistently available at a
        <a href="https://developers.google.com#stable-url">stable URL</a>.
        </td>
</tr>
<tr>
<td>
<b>Transparency</b>
</td>
<td>At least 80% of the thumbnail's pixels must have an alpha (transparency) value greater than 250.</td>
</tr>
</tbody>
</table>

<h3 id="structured-data">Provide consistent and unique information in your structured data</h3>

<p>
  To influence how your videos appear on Google, describe your video with
  <a href="https://developers.google.com/search/docs/appearance/structured-data/video">structured data</a>. Ensure that any
  information that you provide in structured data is consistent with the actual video content and
  other metadata you provide. Make sure to provide unique information in the <code>thumbnailUrl</code>,
  <code>name</code>, and <code>description</code> properties for each video on your site.
</p>

<h2 id="enable-search-features">Enable specific video features </h2>

<aside>Not all features are eligible to trigger on all queries. Google doesn't
  guarantee that adding markup will result in a specific video feature in Search results; learn why
  in our <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a>.</aside>

<h3 id="video-previews">Video previews</h3>

<img alt="Video preview in search results" src="https://developers.google.com/static/search/docs/images/video-preview.gif"/>

<p>
  Google selects a few seconds from your video to display a moving preview, which can help users
  better understand what they'll find in your video. To make your videos eligible for this feature,
  <a href="https://developers.google.com#allow-fetch">allow Google to fetch your video files</a>. You can set the maximum
  duration for these video previews using the <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#max-video-preview"><code>max-video-preview</code></a>
robots <code>meta</code> tag.
</p>

<h3 id="key-moments">
  Key moments
</h3>

<img alt="Video with key moments in search results" src="https://developers.google.com/static/search/docs/images/video-key-moments.png"/>

<p>
    The key moments feature is a way for users to navigate video segments like chapters in a book,
    which can help users engage more deeply with your content. Google Search tries to automatically
    detect the segments in your video and show key moments to users, without any effort on your
    part. Alternatively, you can tell Google about the important points of your video. We
    will prioritize key moments set by you, either through structured data or the YouTube description.
  </p>

<ul>
<li><b>If your video is embedded on your web page or you're running a video platform</b>, there are two ways that you can enable key moments:
      <ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/video#clip"><code>Clip</code> structured data</a>:
          Specify the exact start and end time to each segment, and what label to display for each
          segment. This is supported in all languages where Google Search is available.</li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/video#seek"><code>SeekToAction</code> structured data</a>:
          Tell Google where timestamps typically go in your URL structure, so that Google can
          automatically identify key moments and link users to those points within the video. This
          is supported for the following languages: English, Spanish, Portuguese, Italian, Chinese,
          French, Japanese, German, Turkish, Korean, Dutch, and Russian.
        </li>
</ul>
</li>
<li><b>If your video is hosted on YouTube</b>, you can specify the exact timestamps and labels
       in the video description on YouTube. Check out the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/video#best-practices-youtube">best practices for marking timestamps in YouTube descriptions</a>.
      This is supported in all languages where Google Search is available. If you want to enable
      Video Chapters on YouTube, follow these
        <a href="https://support.google.com/youtube/answer/9884579">additional guidelines</a>.
    </li>
</ul>

<p>To opt out of the key moments feature completely (including any efforts Google may make to show
    key moments automatically for your video), use the
  <a href="https://developers.google.com/search/docs/appearance/snippet#nosnippet"><code>nosnippet</code></a> <code>meta</code> tag.
  </p>

<h3 id="live-badge">
  Live Badge
</h3>

<img alt="Video with a LIVE badge in search results" src="https://developers.google.com/static/search/docs/images/video-livestream.png"/>

<p>
  For livestreaming videos, you can enable a red "LIVE" badge to appear in search results by using
  <a href="https://developers.google.com/search/docs/appearance/structured-data/video#broadcast-event"><code>BroadcastEvent</code>
  structured data</a>.
</p>

<h2 id="allow-fetch">Allow Google to fetch your video files</h2>

<p>
  Google needs to successfully fetch the actual bytes of a video file to enable features like
  <a href="https://developers.google.com#video-previews">video previews</a> and <a href="https://developers.google.com#key-moments">key moments</a>.
</p>

<aside>Google won't expose the video file directly in search results, and users
  clicking a video result will land on your site to watch the video. You can also verify if a web
  crawler accessing your server
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">really is Googlebot</a>.</aside>

<p>Allow Google to find and fetch your video files by following these best practices:</p>

<ul>
<li>Allow Google to fetch the video's streaming file URL (such as M3U8). Don't block the URL of
    the actual video bytes with the <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code></a>
     rule or <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt</a> file.
  </li>
<li>The video file must be available at a <a href="https://developers.google.com#stable-url">stable URL</a>.</li>
<li>Use structured data to provide the <a href="https://developers.google.com/search/docs/appearance/structured-data/video#content-url"><code>contentURL</code></a>
    value of a <a href="https://developers.google.com#supported-video-files">supported file type</a>.
  </li>
<li>The host of the video watch page and the server that's streaming the actual video must have
    enough server resources to support crawling. So if your landing page at <code>example.com/puppies.html</code>
    has an embedded puppies video served by <code>streamserver.example.com</code>, both
    <code>example.com</code> and <code>streamserver.example.com</code> must meet the
    <a href="https://developers.google.com/search/docs/essentials/technical">technical requirements for Google Search</a> and
    have <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#availability_issues">available server capacity</a>.
    <aside>If you're using a CDN, you might be able to get Search Console
      notifications about crawl errors. You'll need to be able to
      <a href="https://support.google.com/webmasters/answer/9008080">verify ownership</a>
       of your allocated URL space on the CDN (either a subdomain or subdirectory that's reserved for your content).
    </aside>
</li>
</ul>

<h2 id="remove">
  Remove or restrict your videos
</h2>

<h3 id="remove-a-video">
  Remove a video
</h3>

<aside><b>If you need your video removed from search results as quickly as possible</b>,
  <a href="https://developers.google.com/search/docs/crawling-indexing/remove-information">file a removal request</a> for the
  watch page that's embedding the video. For the removal to remain permanent, the watch page
  must not be present or accessible to Google (that is, either return <code>404</code>, use a
  <code>noindex</code> robots <code>meta</code> tag,
  require server-side authentication). If the video is embedded on other pages or sites, those pages
  won't be removed unless you file additional removal requests for each page embedding that video.</aside>

<p>
  To remove a video from your site, do one of the following:
</p>

<ul>
<li><b>Return a <code>404 (Not found)</code></b> for any watch page that's embedding the removed or
    expired video. In addition to the <code>404</code> response code, you can still return the HTML of the page
    to make the change transparent to most users.
  </li>
<li><b>Include a <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag"><code>noindex</code></a>
robots <code>meta</code> tag</b> on any watch page that's embedding a
    removed or expired video. This prevents the watch page from being indexable.</li>
<li><b>Indicate an expiration date</b> in your structured data (the
    <a href="https://developers.google.com/search/docs/appearance/structured-data/video#expires"><code>expires</code></a>
    property) or video sitemap (use the <code>&lt;video:expiration_date&gt;</code> element). Here
    is an example of a video sitemap with a video that expired in November 2009:
<devsite-code><pre>&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"&gt;
&lt;url&gt;
&lt;loc&gt;https://example.com/videos/some_video_landing_page.html&lt;/loc&gt;
&lt;video:video&gt;
  &lt;video:thumbnail_loc&gt;
      https://example.com/thumbs/123.jpg
  &lt;/video:thumbnail_loc&gt;
  &lt;video:title&gt;
      Grilling steaks for summer
  &lt;/video:title&gt;
  &lt;video:description&gt;
      Bob shows you how to grill steaks perfectly every time
  &lt;/video:description&gt;
  &lt;video:player_loc&gt;
      https://example.com/videoplayer?video=123
  &lt;/video:player_loc&gt;
  <strong>&lt;video:expiration_date&gt;2009-11-05T19:20:30+08:00&lt;/video:expiration_date&gt;</strong>
&lt;/video:video&gt;
&lt;/url&gt;
&lt;/urlset&gt;</pre></devsite-code>
</li>
</ul>

<p>
  When a video has an expiration date in the past, the video won't appear in video
  results. The watch page may still be shown as a text result, without a video thumbnail. This
  includes expiration dates from sitemaps, structured data, and
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#unavailable-after"><code>meta</code> tags</a>.
  Make sure that your expiration dates are correct for each video. While this is useful if your
  video is no longer available after the expiration date, it's easy to accidentally set the date
  to the past for an available video. If a video doesn't expire, don't include expiration
  information.
</p>

<h3 id="restrict-a-video-based-on-the-users-location">
  Restrict a video based on the user's location
</h3>

<p>
  You can restrict search results for your video based on the user's location. If your video doesn't
  have any country restrictions, omit the country restriction tags.
</p>

<h4 id="restrict-structured-data">
  Restrict using structured data
</h4>

<p>
  If you use <a href="https://developers.google.com/search/docs/appearance/structured-data/video"><code>VideoObject</code> structured data</a>
  to describe a video, set the
  <a href="https://developers.google.com/search/docs/appearance/structured-data/video#regions-allowed"><code>regionsAllowed</code></a>
  property to specify which regions can get the video result. If you omit this property, all
  regions can see the video in search results.
</p>

<p>
  Alternatively, you can use the <a href="https://developers.google.com/search/docs/appearance/structured-data/video#ineligible-region"><code>ineligibleRegion</code></a>
  property to specify which regions can't get the video result.
</p>

<h4 id="restrict-using-a-video-sitemap">
  Restrict using a video sitemap
</h4>

<p>
  In a video sitemap, the <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps#country-restriction"><code>&lt;video:restriction&gt;</code></a>
  tag can be used to allow or deny the video from appearing in specific countries. Only one
  <code>&lt;video:restriction&gt;</code> tag is allowed per video entry.
</p>

<p>
  The <code>&lt;video:restriction&gt;</code> tag must contain one or more space-delimited
  <a href="https://en.wikipedia.org/wiki/ISO_3166-1">ISO 3166-1 two- or three-letter country codes</a>. The
  required <code>relationship</code> attribute specifies the type of restriction.
</p>

<ul>
<li><code>relationship="allow"</code>: The video can appear only for the specified countries. If
    no countries are specified, the video won't appear anywhere.</li>
<li><code>relationship="deny"</code>: The video can appear everywhere except for the specified
    countries. If no countries are specified, the video will appear everywhere.</li>
</ul>

<p>
  In this video sitemap example, the video will only appear in search results in Canada and Mexico.
</p>

<devsite-code><pre>&lt;url&gt;
  &lt;loc&gt;https://example.com/videos/some_video_landing_page.html&lt;/loc&gt;
  &lt;video:video&gt;
    &lt;video:thumbnail_loc&gt;
            https://example.com/thumbs/123.jpg
    &lt;/video:thumbnail_loc&gt;
    &lt;video:title&gt;Grilling steaks for summer&lt;/video:title&gt;
    &lt;video:description&gt;
        Bob shows you how to get perfectly done steaks every time
    &lt;/video:description&gt;
    &lt;video:player_loc&gt;
          https://example.com/player?video=123
    &lt;/video:player_loc&gt;
    &lt;video:restriction relationship="allow"&gt;ca mx&lt;/video:restriction&gt;
  &lt;/video:video&gt;
&lt;/url&gt;</pre></devsite-code>

<h2 id="safe-search">Optimize for SafeSearch</h2>

<p>SafeSearch is a setting in Google user accounts that specifies whether to show or block explicit
  images, videos, and websites in Google Search results. Make sure Google understands the nature of
  your site so that Google can apply SafeSearch filters to your site if appropriate.
  <a href="https://developers.google.com/search/docs/crawling-indexing/safesearch">Learn more about labeling SafeSearch pages</a>.</p>

<h2 id="monitor">Monitor video watch pages with Search Console</h2>

<p>
  The following Search Console reports and tools can help you monitor and optimize how your video content is performing on Google Search:
</p>

<ul>
<li><a href="https://support.google.com/webmasters/answer/9495631">Video indexing report</a>:
    See how many of your indexed watch pages contain an indexed video, and see reasons for why other
    videos didn't get indexed.
  </li>
<li><a href="https://support.google.com/webmasters/answer/7552505">Video rich result report</a>:
    Review and fix issues with your <code>VideoObject</code> structured data implementation.</li>
<li><a href="https://support.google.com/webmasters/answer/7576553#by_search_appearance&amp;zippy=%2Csearch-appearance">Performance report</a>:
    Use the Videos search appearance filter to monitor how your videos are performing in Google
    Search.</li>
</ul>

<h2 id="troubleshoot">Troubleshoot video issues</h2>

<p>
  You can troubleshoot video issues with Search Console. See the
  <a href="https://support.google.com/webmasters/answer/9495631#troubleshooting">video troubleshooting guide</a>
  for help.
</p>

<devsite-hats-survey></devsite-hats-survey>
