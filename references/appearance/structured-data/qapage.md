---
source: "https://developers.google.com/search/docs/appearance/structured-data/qapage"
title: "Q&A ( QAPage ) structured data"
last_updated: "2026-06-15 UTC"
fetched_at: "2026-06-19"
---

# Q&A ( QAPage ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/qapage
> Last updated: 2026-06-15 UTC
> Fetched: 2026-06-19

<img alt="An illustration of a question and answer rich result" src="https://developers.google.com/static/search/docs/images/qa-rich-result.png"/>

<p>Q&amp;A pages are web pages that contain data in a question and answer format, which is one question
  followed by its answers. For content that represents a question and its
  answers, you can mark up your data with the <a href="https://schema.org/">
  schema.org</a> <code>QAPage</code>, <code>Question</code>, and <code>Answer</code> types.
</p>

<p>Properly marked up pages are eligible to have a rich result displayed on the search results
  page. This rich treatment helps your site reach the right users on Search.
  For example, you might see a rich result for the user query "How do I remove a cable that is
  stuck in a USB port?" if the page has been marked up with answers to that question.
</p>

<p>
  In addition to enabling your content for the rich result treatment, marking up
  your Q&amp;A page helps Google generate a better
  <a href="https://developers.google.com/search/docs/appearance/snippet">snippet</a> for your page.
  The content from the answers may appear in the basic result if the rich
  result is not shown.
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

<h2 id="json-ld example">Examples</h2>

<p>The following markup example includes the <code>QAPage</code>, <code>Question</code>,
  and <code>Answer</code> type definitions in JSON-LD: </p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;How many ounces are there in a pound?&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "QAPage",
      "mainEntity": {
        "@type": "Question",
        "name": "How many ounces are there in a pound?",
        "text": "I have taken up a new interest in baking and keep running across directions in ounces and pounds. I have to translate between them and was wondering how many ounces are in a pound?",
        "answerCount": 3,
        "upvoteCount": 26,
        "datePublished": "2024-02-14T15:34-05:00",
        "author": {
          "@type": "Person",
          "name": "Mary Stone",
          "url": "https://example.com/profiles/mary-stone"
        },
        "acceptedAnswer": {
          "@type": "Answer",
          "text": "1 pound (lb) is equal to 16 ounces (oz).",
          "image": "https://example.com/images/conversion-chart.jpg",
          "upvoteCount": 1337,
          "url": "https://example.com/question1#acceptedAnswer",
          "datePublished": "2024-02-14T16:34-05:00",
          "author": {
            "@type": "Person",
            "name": "Julius Fernandez",
            "url": "https://example.com/profiles/julius-fernandez"
          }
        },
        "suggestedAnswer": [
          {
            "@type": "Answer",
            "text": "Are you looking for ounces or fluid ounces? If you are looking for fluid ounces there are 15.34 fluid ounces in a pound of water.",
            "upvoteCount": 42,
            "url": "https://example.com/question1#suggestedAnswer1",
            "datePublished": "2024-02-14T15:39-05:00",
            "author": {
              "@type": "Person",
              "name": "Kara Weber",
              "url": "https://example.com/profiles/kara-weber"
            },
            "comment": {
              "@type": "Comment",
              "text": "I'm looking for ounces, not fluid ounces.",
              "datePublished": "2024-02-14T15:40-05:00",
              "author": {
                "@type": "Person",
                "name": "Mary Stone",
                "url": "https://example.com/profiles/mary-stone"
              }
            }
          }, {
            "@type": "Answer",
            "text": " I can't remember exactly, but I think 18 ounces in a lb. You might want to double check that.",
            "upvoteCount": 0,
            "url": "https://example.com/question1#suggestedAnswer2",
            "datePublished": "2024-02-14T16:02-05:00",
            "author": {
              "@type": "Person",
              "name": "Joe Cobb",
              "url": "https://example.com/profiles/joe-cobb"
            }
          }
        ]
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;How many ounces are there in a pound?&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "QAPage",
      "mainEntity": {
        "@type": "Question",
        "name": "How many ounces are there in a pound?",
        "text": "I have taken up a new interest in baking and keep running across directions in ounces and pounds. I have to translate between them and was wondering how many ounces are in a pound?",
        "answerCount": 3,
        "upvoteCount": 26,
        "datePublished": "2024-02-14T15:34-05:00",
        "author": {
          "@type": "Person",
          "name": "Mary Stone",
          "url": "https://example.com/profiles/mary-stone"
        },
        "acceptedAnswer": {
          "@type": "Answer",
          "text": "1 pound (lb) is equal to 16 ounces (oz).",
          "image": "https://example.com/images/conversion-chart.jpg",
          "upvoteCount": 1337,
          "url": "https://example.com/question1#acceptedAnswer",
          "datePublished": "2024-02-14T16:34-05:00",
          "author": {
            "@type": "Person",
            "name": "Julius Fernandez",
            "url": "https://example.com/profiles/julius-fernandez"
          }
        },
        "suggestedAnswer": [
          {
            "@type": "Answer",
            "text": "Are you looking for ounces or fluid ounces? If you are looking for fluid ounces there are 15.34 fluid ounces in a pound of water.",
            "upvoteCount": 42,
            "url": "https://example.com/question1#suggestedAnswer1",
            "datePublished": "2024-02-14T15:39-05:00",
            "author": {
              "@type": "Person",
              "name": "Kara Weber",
              "url": "https://example.com/profiles/kara-weber"
            },
            "comment": {
              "@type": "Comment",
              "text": "I'm looking for ounces, not fluid ounces.",
              "datePublished": "2024-02-14T15:40-05:00",
              "author": {
                "@type": "Person",
                "name": "Mary Stone",
                "url": "https://example.com/profiles/mary-stone"
              }
            }
          }, {
            "@type": "Answer",
            "text": " I can't remember exactly, but I think 18 ounces in a lb. You might want to double check that.",
            "upvoteCount": 0,
            "url": "https://example.com/question1#suggestedAnswer2",
            "datePublished": "2024-02-14T16:02-05:00",
            "author": {
              "@type": "Person",
              "name": "Joe Cobb",
              "url": "https://example.com/profiles/joe-cobb"
            }
          }
        ]
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<form><input/><textarea>&lt;html&gt;
&lt;body itemscope itemtype="https://schema.org/QAPage"&gt;
&lt;div itemprop="mainEntity" itemscope itemtype="https://schema.org/Question"&gt;
   &lt;h2 itemprop="name"&gt;How many ounces are there in a pound?&lt;/h2&gt;
   &lt;div itemprop="upvoteCount"&gt;52&lt;/div&gt;
   &lt;div itemprop="text"&gt;I have taken up a new interest in baking and keep running across directions in ounces and pounds. I have to translate between them and was wondering how many ounces are in a pound?&lt;/div&gt;
   &lt;meta itemprop="datePublished" content="2024-02-14T15:34-05:00"/&gt;
   &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
     &lt;span itemprop="name"&gt;Mary Stone&lt;/span&gt;
   &lt;/div&gt;
&lt;div&gt;
    &lt;div&gt;&lt;span itemprop="answerCount"&gt;3&lt;/span&gt; answers&lt;/div&gt;
    &lt;div&gt;&lt;span itemprop="upvoteCount"&gt;26&lt;/span&gt; votes&lt;/div&gt;
    &lt;div id="acceptedAnswer" itemprop="acceptedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;1337&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       1 pound (lb) is equal to 16 ounces (oz).
       &lt;/div&gt;
      &lt;a itemprop="url" href="https://example.com/question1#acceptedAnswer"&gt;Answer Link&lt;/a&gt;
      &lt;meta itemprop="datePublished" content="2024-02-14T16:34-05:00"/&gt;
      &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
        &lt;span itemprop="name"&gt;Julius Fernandez&lt;/span&gt;
      &lt;/div&gt;
      &lt;/div&gt;
    &lt;div id="suggestedAnswer1" itemprop="suggestedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;42&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       Are you looking for ounces or fluid ounces? If you are looking for fluid ounces there are 15.34 fluid ounces in a pound of water.
       &lt;/div&gt;
       &lt;a itemprop="url" href="https://example.com/question1#suggestedAnswer1"&gt;Answer Link&lt;/a&gt;
       &lt;meta itemprop="datePublished" content="2024-02-14T15:39-05:00"/&gt;
       &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
         &lt;span itemprop="name"&gt;Kara Weber&lt;/span&gt;
       &lt;/div&gt;
       &lt;div itemprop="comment" itemscope itemtype="https://schema.org/Comment"&gt;
         &lt;div itemprop="text"&gt;I'm looking for ounces, not fluid ounces.&lt;/div&gt;
         &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
           &lt;span itemprop="name"&gt;Mary Stone&lt;/span&gt;
         &lt;/div&gt;
         &lt;meta itemprop="datePublished" content="2024-02-14T15:40-05:00"/&gt;
       &lt;/div&gt;
     &lt;/div&gt;
     &lt;div id="suggestedAnswer2" itemprop="suggestedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;0&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       I can't remember exactly, but I think 18 ounces in a lb. You might want to double check that.
       &lt;/div&gt;
       &lt;a itemprop="url" href="https://example.com/question1#suggestedAnswer2"&gt;Answer Link&lt;/a&gt;
       &lt;meta itemprop="datePublished" content="2024-02-14T16:02-05:00"/&gt;
       &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
         &lt;span itemprop="name"&gt;Joe Cobb&lt;/span&gt;
       &lt;/div&gt;
    &lt;/div&gt;
&lt;/div&gt;
&lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
&lt;body itemscope itemtype="https://schema.org/QAPage"&gt;
&lt;div itemprop="mainEntity" itemscope itemtype="https://schema.org/Question"&gt;
   &lt;h2 itemprop="name"&gt;How many ounces are there in a pound?&lt;/h2&gt;
   &lt;div itemprop="upvoteCount"&gt;52&lt;/div&gt;
   &lt;div itemprop="text"&gt;I have taken up a new interest in baking and keep running across directions in ounces and pounds. I have to translate between them and was wondering how many ounces are in a pound?&lt;/div&gt;
   &lt;meta itemprop="datePublished" content="2024-02-14T15:34-05:00"/&gt;
   &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
     &lt;span itemprop="name"&gt;Mary Stone&lt;/span&gt;
   &lt;/div&gt;
&lt;div&gt;
    &lt;div&gt;&lt;span itemprop="answerCount"&gt;3&lt;/span&gt; answers&lt;/div&gt;
    &lt;div&gt;&lt;span itemprop="upvoteCount"&gt;26&lt;/span&gt; votes&lt;/div&gt;
    &lt;div id="acceptedAnswer" itemprop="acceptedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;1337&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       1 pound (lb) is equal to 16 ounces (oz).
       &lt;/div&gt;
      &lt;a itemprop="url" href="https://example.com/question1#acceptedAnswer"&gt;Answer Link&lt;/a&gt;
      &lt;meta itemprop="datePublished" content="2024-02-14T16:34-05:00"/&gt;
      &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
        &lt;span itemprop="name"&gt;Julius Fernandez&lt;/span&gt;
      &lt;/div&gt;
      &lt;/div&gt;
    &lt;div id="suggestedAnswer1" itemprop="suggestedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;42&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       Are you looking for ounces or fluid ounces? If you are looking for fluid ounces there are 15.34 fluid ounces in a pound of water.
       &lt;/div&gt;
       &lt;a itemprop="url" href="https://example.com/question1#suggestedAnswer1"&gt;Answer Link&lt;/a&gt;
       &lt;meta itemprop="datePublished" content="2024-02-14T15:39-05:00"/&gt;
       &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
         &lt;span itemprop="name"&gt;Kara Weber&lt;/span&gt;
       &lt;/div&gt;
       &lt;div itemprop="comment" itemscope itemtype="https://schema.org/Comment"&gt;
         &lt;div itemprop="text"&gt;I'm looking for ounces, not fluid ounces.&lt;/div&gt;
         &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
           &lt;span itemprop="name"&gt;Mary Stone&lt;/span&gt;
         &lt;/div&gt;
         &lt;meta itemprop="datePublished" content="2024-02-14T15:40-05:00"/&gt;
       &lt;/div&gt;
     &lt;/div&gt;
     &lt;div id="suggestedAnswer2" itemprop="suggestedAnswer" itemscope itemtype="https://schema.org/Answer"&gt;
       &lt;div itemprop="upvoteCount"&gt;0&lt;/div&gt;
       &lt;div itemprop="text"&gt;
       I can't remember exactly, but I think 18 ounces in a lb. You might want to double check that.
       &lt;/div&gt;
       &lt;a itemprop="url" href="https://example.com/question1#suggestedAnswer2"&gt;Answer Link&lt;/a&gt;
       &lt;meta itemprop="datePublished" content="2024-02-14T16:02-05:00"/&gt;
       &lt;div itemprop="author" itemscope itemtype="https://schema.org/Person"&gt;
         &lt;span itemprop="name"&gt;Joe Cobb&lt;/span&gt;
       &lt;/div&gt;
    &lt;/div&gt;
&lt;/div&gt;
&lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>For your Q&amp;A page to be eligible for this rich treatment, you must follow
  these guidelines:</p>

<ul>
<li> <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a> </li>
<li> <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a> </li>
<li> <a href="https://developers.google.com#content-guidelines">Content Guidelines</a> </li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<ul>
<li>Only use the <code>QAPage</code> markup if your page has information in a question and answer format, which is
    one question followed by its answers. </li>
<li>Users must be able to submit answers to the question. Don't use <code>QAPage</code> markup for
    content that has only one answer for a given question with no way for users to add alternative
    answers. Here are some examples:
    <p><b>Valid use cases</b>:</p>
<ul>
<li>A forum page where users can submit answers to a single question</li>
<li>A product support page where users can submit answers to a single question</li>
</ul>
<p><b>Invalid use cases</b>:</p>
<ul>
<li>An FAQ page written by the site itself with no way for users to submit alternative answers</li>
<li>A product page where users can submit multiple questions and answers on a single page</li>
<li>A how-to guide that answers a question</li>
<li>A blog post that answers a question</li>
<li>An essay that answers a question</li>
</ul>
</li>
<li>Don't apply <code>QAPage</code> markup to all pages on a site or forum if not all the content is eligible.
    For example, a forum may have lots of questions posted, which are individually eligible for the markup. However,
    if the forum also has pages that are not questions, those pages are not eligible.</li>
<li>Don't use <code>QAPage</code> markup for FAQ pages or pages where there are multiple questions
  per page. <code>QAPage</code> markup is for pages where the focus of the page is a single question
  and its answers.</li>
<li>Don't use <code>QAPage</code> markup for advertising purposes. </li>
<li>Make sure each <code>Question</code> includes the entire text of the question and
    make sure each <code>Answer</code> includes the entire text of the answer. </li>
<li><code>Answer</code> markup is for answers to the question, not for comments on the question or
    comments on other answers. Instead, use the <code>comment</code> property and
    <code>Comment</code> type for this type of content.</li>
<li>Question and answer content may not be displayed as a rich result if it contains any of the
    following types of content: obscene, profane, sexually explicit, graphically violent,
    promotion of dangerous or illegal activities, or hateful or harassing language.</li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/education-qa">Education-related Q&amp;A pages</a>,
    where the primary focus is to provide a correct answer
    to a user-submitted homework question, may be eligible for a Q&amp;A carousel experience.
    These pages may only have a single answer that's provided or selected by in-house experts
    (instead of users).<br/>
<b>Example</b>: An education page where a user submitted a single question, and a top answer is
    selected by experts.
  </li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>This section describes the structured data types related to <code>QAPage</code>.</p>

<p>You must include the required properties for your content to be eligible for display as a rich result. You can also
include the recommended properties to add more information to your structured data, which could
provide a better user experience.</p>

<p>You can use Google's <a href="https://search.google.com/test/rich-results">Rich Results Test</a>
  to validate and preview your structured data.</p>

<h3 id="qa-page"><code>QAPage</code></h3>

<p>The <code>QAPage</code> type indicates that the
      page is focused on a specific question and its answer(s). We will only use <code>Question</code>
      structured data from pages with <code>QAPage</code> markup. There must only be one
      <code>QAPage</code> type definition per page.
</p>

<p>The full definition of <code>QAPage</code> is available at
  <a href="https://schema.org/QAPage">https://schema.org/QAPage</a>.</p>

<p>The following table describes the properties of the <code>QAPage</code> type that are used by Google Search.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="mainentity">
<code>mainEntity</code>
</h3></td>
<td><code><a href="https://developers.google.com#question">Question</a></code>
<p>The <code>Question</code> for this page must be nested under the
          <code>mainEntity</code> property of the <code>QAPage</code> item.
        </p>
</td>
</tr>
</tbody>
</table>

<h3 id="question"><code>Question</code></h3>

<p>The <code>Question</code> type defines the question that this page answers, and includes
the answers, if any, to that question. Exactly one <code>Question</code> type is expected on the
page, nested under the <code>mainEntity</code> property of the <code>schema.org/QAPage</code>. There
must only be one <code>Question</code> type definition per page.</p>

<aside> If your site doesn't support a recommended property, omit that property from your
structured data.</aside>

<p>The full definition of <code>Question</code> is available at <a href="https://schema.org/Question">https://schema.org/Question</a>. The Google-supported properties are the
  following:
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="answercount"><code>answerCount</code></h3></td>
<td><code><a href="https://schema.org/Integer">Integer</a></code>
<p>The total number of answers to the question. For example, if there are 15 answers, but only the first 10 are
        marked up due to pagination, this value would be 15. This may also be 0 for questions with no answers. <code>answerCount</code> +
            <code>commentCount</code> should equal the total number of replies of any type.</p>
</td>
</tr>
<tr>
<td>Either <code>acceptedAnswer</code> or <code>suggestedAnswer</code></td>
<td><code><a href="https://schema.org/Answer">Answer</a></code>
<p>To be eligible for the rich result, a question must have at least one answer – either an
          <code>acceptedAnswer</code> or a <code>suggestedAnswer</code>. However, questions may not
          have answers when they are first posted. For questions without answers, set
          the <code>answerCount</code> property to 0. Questions without answers aren't eligible for
          the rich result.
        </p>
<table>
<tr>
<td><h3 id="acceptedanswer"><code>acceptedAnswer</code></h3></td>
<td><code><a href="https://schema.org/Answer">Answer</a></code>
<p>A top answer to the question. There can be zero or more of these per question. This must
                represent answers that are accepted in some way on your site. For example, accepted as a
                top answer by question asker, a moderator, or a voting system. Other forms of sorting answers,
              such as most-recent, must not be used to identify top answers.</p>
</td>
</tr>
<tr>
<td><h3 id="suggestedanswer"><code>suggestedAnswer</code></h3></td>
<td><code><a href="https://schema.org/Answer">Answer</a></code>
<p>One possible answer, but not accepted as a top answer (<code>acceptedAnswer</code>).
                There can be zero or more of these per Question.</p>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td><h3 id="name"><code>name</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The full text of the short form of the question. For example, "How many teaspoons in a cup?".</p>
</td>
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
<td><h3 id="author"><code>author</code></h3></td>
<td><code><a href="https://schema.org/Person">Person</a></code> or <code><a href="https://schema.org/Organization">Organization</a></code>
<p>Information about the author of the question. To help Google best understand
          authors across various features, we recommend following the <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p>
<p>Include as many properties that make sense for the author, using the supported properties
          from <a href="https://developers.google.com/search/docs/appearance/structured-data/article#article-types">article</a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page</a>
          structured data as a guide.</p>
</td>
</tr>
<tr>
<td><h3 id="author.url"><code>author.url</code></h3></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the question, most likely a profile
          page of the Q&amp;A website.  We recommend marking up that page using
          <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
</td>
</tr>
<tr>
<td><code>comment</code></td>
<td><p><code><a href="https://schema.org/Comment">Comment</a></code></p>
<p>A comment pertaining to the question, if present. Ideally, this content isn't an answer:
            it's usually a clarification or discussion about the question.</p></td>
</tr>
<tr>
<td><code>commentCount</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of comments about this question, if applicable. <code>answerCount</code> +
            <code>commentCount</code> should equal the total number of replies of any type.</p></td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the answer was edited, if applicable, in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p></td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the question was posted in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p></td>
</tr>
<tr>
<td><code>digitalSourceType</code></td>
<td><p><code><a href="https://schema.org/IPTCDigitalSourceEnumeration">IPTCDigitalSourceEnumeration</a></code></p>
<p>The <code>digitalSourceType</code> property indicates the type of digital source
          associated with the content, if applicable. This property is particularly relevant for distinguishing
          between human and AI or other machine-generated content.  Google supports the following values:</p>
<ul>
<li><code>TrainedAlgorithmicMediaDigitalSource</code>: Indicates content created by a
              trained model, such as an LLM.</li>
<li><code>AlgorithmicMediaDigitalSource</code>: Indicates content created by a simpler
              algorithmic process, such as an automatic reply bot.</li>
</ul>
<p>If this property is not specified, Google will assume the content is human-generated.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/ImageObject">ImageObject</a></code> or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline images within the question, if applicable. If there aren't any images, don't
          include default, icon, placeholder, or author images in this field.</p></td>
</tr>
<tr>
<td><h3 id="text"><code>text</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The full text of the long form of the question. For example, "I'm cooking, and I need to know how many
          teaspoons are in a cup. How many teaspoons are in 1 cup?"</p>
</td>
</tr>
<tr>
<td><h3 id="upvotecount"><code>upvoteCount</code></h3></td>
<td><code><a href="https://schema.org/Integer">Integer</a></code>
<p>The total number of votes that this question has received. If the page supports upvotes and
        downvotes, then set the <code>upvoteCount</code> value to a single aggregate value that represents both upvotes and downvotes.
        For example, if there are 5 upvotes and 2 downvotes, the aggregate value used for <code>upvoteCount</code> is 3. If there
        are 5 upvotes and downvotes are not supported, then the value for <code>upvoteCount</code> is 5.</p>
</td>
</tr>
<tr>
<td><code>video</code></td>
<td><p><code><a href="https://schema.org/VideoObject">VideoObject</a></code></p>
<p>Any inline videos within the question, if applicable.</p></td>
</tr>
</tbody>
</table>

<h3 id="answer"><code>Answer</code></h3>

<p>The <code>Answer</code> type defines the suggested and accepted answers to the
<code>Question</code> on this page. Define <code>Answers</code> inside the <code>Question</code>,
as values for the <code>suggestedAnswer</code> and <code>acceptedAnswer</code> properties.</p>

<p>The following table describes the properties of the <code>Answer</code> type that is used within a
<code>Question</code>. </p>

<p>The full definition of <code>Answer</code> is available at
<a href="https://schema.org/Answer">https://schema.org/Answer</a>.</p>

<aside>If your site doesn't support a recommended property, omit that property from
your structured data.</aside>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="text_1"><code>text</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The full text of the answer. If only a portion is marked up, your
      content may not be shown and Google cannot determine the best text to display.</p>
</td>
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
<td><h3 id="author_1"><code>author</code></h3></td>
<td><code><a href="https://schema.org/Person">Person</a></code> or <code><a href="https://schema.org/Organization">Organization</a></code>
<p>Information about the author of the answer. To help Google best understand
          authors across various features, we recommend following the
          <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p>
<p>Include as many properties that makes sense for the author, using the supported properties
          from <a href="https://developers.google.com/search/docs/appearance/structured-data/articl#article-types">article</a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page</a>
          structured data as a guide.</p>
</td>
</tr>
<tr>
<td><h3 id="author.url_1"><code>author.url</code></h3></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the answer, most likely a profile
          page of the Q&amp;A website.  We recommend marking up that page using
          <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
</td>
</tr>
<tr>
<td><code>comment</code></td>
<td><p><code><a href="https://schema.org/Comment">Comment</a></code></p>
<p>A comment pertaining to the answer, usually a clarification or discussion about the answer,
            if applicable.</p></td>
</tr>
<tr>
<td><code>commentCount</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of comments about this answer, if applicable. This is particularly useful
            if they are not all present in the comment markup.</p></td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the answer was edited in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
            if applicable.</p></td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the question was answered in
            <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p></td>
</tr>
<tr>
<td><code>digitalSourceType</code></td>
<td><p><code><a href="https://schema.org/IPTCDigitalSourceEnumeration">IPTCDigitalSourceEnumeration</a></code></p>
<p>The <code>digitalSourceType</code> property indicates the type of digital source
          associated with the content, if applicable. This property is particularly relevant for distinguishing
          between human and AI or other machine-generated content.  Google supports the following values:</p>
<ul>
<li><code>TrainedAlgorithmicMediaDigitalSource</code>: Indicates content created by a
              trained model, such as an LLM.</li>
<li><code>AlgorithmicMediaDigitalSource</code>: Indicates content created by a simpler
              algorithmic process, such as an automatic reply bot.</li>
</ul>
<p>If this property is not specified, Google will assume the content is human-generated.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/ImageObject">ImageObject</a></code>
         or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline images within the answer, if applicable. If there aren't any images, don't
          include default, icon, placeholder, or author images in this field.</p></td>
</tr>
<tr>
<td><h3 id="upvotecount_1"><code>upvoteCount</code></h3></td>
<td><code><a href="https://schema.org/Integer">Integer</a></code>
<p>The total number of votes that this answer has received, if applicable. If the page supports upvotes and
        downvotes, then set the <code>upvoteCount</code> value to a single aggregate value that represents both upvotes and downvotes.
        For example, if there are 5 upvotes and 2 downvotes, the aggregate value used for <code>upvoteCount</code> is 3. If there
        are 5 upvotes and downvotes are not supported, then the value for <code>upvoteCount</code> is 5.</p>
</td>
</tr>
<tr>
<td><h3 id="url"><code>url</code></h3></td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>A URL that links directly to this answer. For example: <code>https://www.examplesite.com/question#answer1</code></p>
<aside>It is <b>strongly recommended</b> to provide a URL for each answer because
        it improves the user experience when the user clicks through to your site.</aside>
</td>
</tr>
<tr>
<td><code>video</code></td>
<td><p><code><a href="https://schema.org/VideoObject">VideoObject</a></code>
        or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline videos within the answer, if applicable.</p></td>
</tr>
</tbody>
</table>

<h3 id="comment"><code>Comment</code></h3>

<p>The <code>Comment</code> type can optionally be used to describe clarifications or discussions
about the question or answer which are neither question nor answer. Define <code>Comments</code>
inside the <code>Question</code> or <code>Answer</code>, as values for the <code>comment</code> property.</p>

<p>The full definition of <code>Comment</code> is available at
<a href="https://schema.org/Comment">https://schema.org/Comment</a>.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="text_2"><code>text</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The full text of the comment. If only a portion is marked up, Google might not be able
          to determine the best text to display.</p>
</td>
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
<td><h3 id="author_2"><code>author</code></h3></td>
<td><code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code>
<p>Information about the author of the comment. To help Google best understand authors across various features,
          we recommend following the <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p>
<p>Include as many properties that make sense for the author, using the supported properties
          from <a href="https://developers.google.com/search/docs/appearance/structured-data/articl#article-types">article</a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page</a>
          structured data as a guide.</p>
</td>
</tr>
<tr>
<td><h3 id="author.url_2"><code>author.url</code></h3></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the comment, most likely a profile
          page of the Q&amp;A website.  We recommend marking up that page using
          <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
</td>
</tr>
<tr>
<td><code>comment</code></td>
<td><p><code><a href="https://schema.org/Comment">Comment</a></code></p>
<p>A nested, threaded comment replying to the comment, if applicable.</p></td>
</tr>
<tr>
<td><code>commentCount</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of comments about this comment, if applicable. This is particularly useful
            if they are not all present in the comment markup.</p></td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the comment was edited in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
            if applicable.</p></td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the comment was written in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p></td>
</tr>
<tr>
<td><code>digitalSourceType</code></td>
<td><p><code><a href="https://schema.org/IPTCDigitalSourceEnumeration">IPTCDigitalSourceEnumeration</a></code></p>
<p>The <code>digitalSourceType</code> property indicates the type of digital source
          associated with the content, if applicable. This property is particularly relevant for distinguishing
          between human and AI or other machine-generated content.  Google supports the following values:</p>
<ul>
<li><code>TrainedAlgorithmicMediaDigitalSource</code>: Indicates content created by a
              trained model, such as an LLM.</li>
<li><code>AlgorithmicMediaDigitalSource</code>: Indicates content created by a simpler
              algorithmic process, such as an automatic reply bot.</li>
</ul>
<p>If this property is not specified, Google will assume the content is human-generated.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/ImageObject">ImageObject</a></code>
         or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline images within the comment, if applicable. If there aren't any images, don't
          include default, icon, placeholder, or author images in this field.</p></td>
</tr>
<tr>
<td><code>video</code></td>
<td><p><code><a href="https://schema.org/VideoObject">VideoObject</a></code> or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline videos within the comment, if applicable.</p></td>
</tr>
</tbody>
</table>

<h2 id="monitor">Monitor rich results with Search Console</h2>

<p>
   Search Console is a tool that helps you monitor how your pages perform in Google Search.
   You don't have to sign up for Search Console to be included in Google Search results,
   but it can help you understand and improve how Google sees your site. We
   recommend checking Search Console in the following cases:
  <ol>
<li><a href="https://developers.google.com#after-deploying">After deploying structured data for the first time</a></li>
<li><a href="https://developers.google.com#after-releasing">After releasing new templates or updating your code</a></li>
<li><a href="https://developers.google.com#analyzing-periodically">Analyzing traffic periodically</a></li>
</ol>

<h3 id="after-deploying">
    After deploying structured data for the first time
  </h3>
<p>
    After Google has indexed your pages, look for issues using the relevant
    <a href="https://support.google.com/webmasters/answer/7552505">Rich result status report</a>.
    Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues
    in your structured data:</p>
<ol>
<li><a href="https://developers.google.com#troubleshooting">Fix the invalid items</a>.</li>
<li><a href="https://support.google.com/webmasters/answer/9012289#test_live_page">Inspect a live URL</a> to check if the issue persists.</li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Request validation</a> using the status report.</li>
</ol>
<h3 id="after-releasing">
    After releasing new templates or updating your code
  </h3>
     When you make significant changes to your website, monitor for increases in structured data invalid items.
  <ul>
<li>If you see an <b>increase in invalid items</b>, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing
    template in a new and bad way.</li>
<li>If you see a <b>decrease in valid items</b> (not matched by an increase in invalid items), perhaps you are
      no longer embedding structured data in your pages. Use the <a href="https://support.google.com/webmasters/answer/9012289">
      URL Inspection tool</a> to learn what is causing the issue.</li>
</ul>
<h3 id="analyzing-periodically">
    Analyzing traffic periodically
  </h3>
    Analyze your Google Search traffic using the <a href="https://support.google.com/webmasters/answer/7576553">Performance Report</a>.
      The data will show you how often your page appears as a rich result in Search, how often users click on it and what is
      the average position you appear on search results. You can also automatically pull these
      results with the <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/how-tos/search_analytics">Search Console API</a>.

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
