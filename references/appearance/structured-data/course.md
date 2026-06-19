---
source: "https://developers.google.com/search/docs/appearance/structured-data/course"
title: "Course list ( Course ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Course list ( Course ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/course
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="An illustration of how a course list can appear in Google Search. It shows 3 different courses from the same website in a list format that users can explore and select a specific course" src="https://developers.google.com/static/search/docs/images/course-carousel-rich-result.png"/>

<p>
  With course list structured data, you can provide more information about your courses so that
  prospective students find your courses through Google Search. You can provide details including the course
  name, who's offering it, and a short description.</p>

<h2 id="feature-availability">Feature availability</h2>

<p>
  The course list rich result is available in English in all regions where Google Search is available.
</p>

<h2 id="add-structured-data">
    How to add structured data
  </h2>

<p>
    Structured data is a standardized format for providing information about a page and classifying the page
    content. If you're new to structured data, you can learn more about
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
    </p>

<p>
    Here's an overview of how to build, test, and release structured data.</p>

<ol>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required properties</a>. Based on the
      format you're using, learn where to <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
    <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
      <br/>
<b>Using JavaScript?</b> Learn how to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.</aside>
</li>
<li>Follow the <a href="https://developers.google.com#guidelines">guidelines</a>.</li>
<li>Validate your code using the
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a>
      and fix any critical errors. Consider also fixing any non-critical issues that may be flagged
      in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results). </li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
      accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
      login requirements. If the page looks okay, you can
      <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
    <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
      may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You can automate this with the
      <a href="https://developers.google.com/webmaster-tools/v1/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h2 id="examples">Examples</h2>

<h3 id="single-course-details-page">
  Single course details page
</h3>

<p>Here's an example of a single course details page. This page must be paired with a <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#summary-page">summary page</a>
  that contains the <a href="https://developers.google.com#item-list"><code>ItemList</code> markup</a>.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Introduction to Computer Science and Programming&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Course",
      "name": "Introduction to Computer Science and Programming",
      "description": "Introductory CS course laying out the basics.",
      "provider": {
        "@type": "Organization",
        "name": "University of Technology - Eureka",
        "sameAs": "https://www.example.com"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<aside>
  You may see errors for other rich result types in the Rich Results Test. To be eligible for the
  course list feature, pay attention to any warnings or errors that are in the <b>Course list item</b>
  section; you can ignore the other errors.
</aside>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Introduction to Computer Science and Programming&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "Course",
      "name": "Introduction to Computer Science and Programming",
      "description": "Introductory CS course laying out the basics.",
      "provider": {
        "@type": "Organization",
        "name": "University of Technology - Eureka",
        "sameAs": "https://www.example.com"
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="single,-all-in-one-page">
  Single, all-in-one page
</h3>

<p>Here's an example of a <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#all-in-one">single, all-in-one page</a>.
  This page setup includes both the list markup and the details for each course on the same page.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Computer Science Courses&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#intro-to-cs",
            "name": "Introduction to Computer Science and Programming",
            "description": "This is an introductory CS course laying out the basics.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Example",
              "sameAs": "https://www.example.com"
           }
          }
        },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#intermediate-cs",
            "name": "Intermediate Computer Science and Programming",
            "description": "This is a CS course that builds on the basics learned in the Introduction course.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Example",
              "sameAs": "https://www.example.com"
           }
         }
        },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#advanced-cs",
            "name": "Advanced Computer Science and Programming",
            "description": "This CS course covers advanced programming principles.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Eureka",
              "sameAs": "https://www.example.com"
           }
          }
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<aside>
  You may see errors for other rich result types in the Rich Results Test. To be eligible for the
  course list feature, pay attention to any warnings or errors that are in the <b>Course list item</b>
  and <b>Carousels</b> sections; you can ignore the other errors.
</aside>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Computer Science Courses&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#intro-to-cs",
            "name": "Introduction to Computer Science and Programming",
            "description": "This is an introductory CS course laying out the basics.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Example",
              "sameAs": "https://www.example.com"
           }
          }
        },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#intermediate-cs",
            "name": "Intermediate Computer Science and Programming",
            "description": "This is a CS course that builds on the basics learned in the Introduction course.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Example",
              "sameAs": "https://www.example.com"
           }
         }
        },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Course",
            "url":"https://www.example.com/courses#advanced-cs",
            "name": "Advanced Computer Science and Programming",
            "description": "This CS course covers advanced programming principles.",
            "provider": {
              "@type": "Organization",
              "name": "University of Technology - Eureka",
              "sameAs": "https://www.example.com"
           }
          }
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines to be eligible to appear in a course list.</p>

<aside><b>Warning:</b> If your site violates one or more of these guidelines, then
  Google may take <a href="https://support.google.com/webmasters/answer/2604824">manual action</a>
  against it. Once you have remedied the problem, you can submit your site for <a href="https://support.google.com/webmasters/answer/35843">reconsideration</a>.</aside>

<ul>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#guidelines">Carousel guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
</ul>

<h3 id="content-guidelines">
  Content guidelines
</h3>

<ul>
<li>Only use <code>Course</code> markup for educational content that fits the following definition of a course:
    A series or unit of curriculum that contains lectures, lessons, or modules in a particular
    subject and/or topic.</li>
<li>A course must have an explicit educational outcome of knowledge and/or
    skill in a particular subject and/or topic, and be led by one or more instructors with a roster of students.</li>
<li>A general public event such as "Astronomy Day" is not a course, and a single 2-minute "How
    to make a Sandwich Video" is not a course.</li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<p>
<p>You must mark up at least three courses. The courses can be on separate
  <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#details-page">detail pages</a>, or in
  an <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#all-in-one">all-in-one page</a>.</p>
<p>
  You must add <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#details-page">Carousel markup</a>
  to either a <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#summary">summary page</a>
  or an <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#all-in-one">all-in-one page</a>.
</p>
<p>Each course must have valid <a href="https://schema.org/name">name</a> and
    <a href="https://schema.org/provider">provider</a> properties. For example,
  the following naming practices are not valid:</p>
<ul>
<li>Promotional phrases: "Best school in the world"</li>
<li>Prices in course titles: "Learn ukulele - only $30!"</li>
<li>Using something other than a course for a title, such as:  "Make money fast with this class!"</li>
<li>Discounts or purchase opportunties, such as: "Leaders in their fields
      share their secrets — 25% off!"</li>
</ul>
<h2 id="structured-data-type-definitions">Structured data type definitions</h2>
<p>You must include the required properties for your content to be eligible for display as a rich result.
  You can also include the recommended properties to add more information about your content,
  which could provide a better user experience.</p>
<h3 id="course"><code>Course</code></h3>
<p>
  Use the following properties to mark up at least three courses. The courses can be on separate
  <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#details-page">detail pages</a>, or in
  an <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#all-in-one">all-in-one page</a>.
</p>
<p>The full definition of <code>Course</code> is available at
  <a href="https://schema.org/Course">schema.org/Course</a>.
  The Google-supported properties are the following:
</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>description</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A description of the course. Display limit of 60 characters.</p></td>
</tr>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The title of the course.</p></td>
</tr>
</tbody>
</table>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>provider</code></td>
<td><p><code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The organization that publishes the source content of the course. For example,
        UC Berkeley.</p></td>
</tr>
</tbody>
</table>
<h3 id="item-list"><code>ItemList</code></h3>
<p>In addition to <a href="https://developers.google.com#course"><code>Course</code> properties</a>, add the following
  properties to specify the list. You can add these properties to either a
  <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#summary">summary page</a> or an
  <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#all-in-one">all-in-one page</a>.
</p>
<p>The full definition of <code>ItemList</code> is
available at <a href="https://schema.org/ItemList">schema.org/ItemList</a>.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>itemListElement</code></td>
<td><p><code><a href="https://schema.org/ListItem">ListItem</a></code></p>
<p>Annotation for a single item page.</p></td>
</tr>
<tr>
<td><code>ListItem.position</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>Ordinal position of the item page in the list.</p></td>
</tr>
<tr>
<td><code>ListItem.url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The canonical URL of the item page. Every item must have a unique URL.</p></td>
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
<devsite-hats-survey></devsite-hats-survey>
</p>
