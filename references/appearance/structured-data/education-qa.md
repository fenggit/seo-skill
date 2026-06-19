---
source: "https://developers.google.com/search/docs/appearance/structured-data/education-qa"
title: "Education Q&A ( Quiz , Question , and Answer ) structured data"
last_updated: "2026-01-06 UTC"
fetched_at: "2026-06-19"
---

# Education Q&A ( Quiz , Question , and Answer ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/education-qa
> Last updated: 2026-01-06 UTC
> Fetched: 2026-06-19

<p>
      If you have flashcard pages, you can help students better find answers to educational
      questions by adding <code>Quiz</code> structured data to your flashcard pages. Adding structured data makes
      your content eligible to appear in the Q&amp;A carousel in Google Search results,
      Google Assistant, and Google Lens results.
    </p>

<img alt="Example of an education Q&amp;A rich result" src="https://developers.google.com/static/search/docs/images/education-qa-rich-result.png"/>

<p>
      The following page types are eligible for the education Q&amp;A carousel:
    </p>

<ul>
<li><b>Flashcard page</b>: A page that contains flashcards that typically have a question on
        one side and an answer on the other side. To mark up flashcard pages, continue reading
        this guide to learn <a href="https://developers.google.com#add-structured-data">how to add education Q&amp;A schema</a>.</li>
<li><b>Single Q&amp;A page</b>: A page that only contains one question and is followed by
        user-submitted answers. To mark up single Q&amp;A pages, add
        <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage"><code>QAPage</code> markup</a> instead.</li>
</ul>

<h2 id="feature-availability">
      Feature availability
    </h2>

<p>
      The education Q&amp;A carousel is only available when searching for education-related topics on desktop
      and mobile. For example, try searching for queries like "the measure of
      three angles of a quadrilateral are 80 90 and 103 degrees" or "the
      ratio of surface energy to surface area is".
    </p>

<p>
      The education Q&amp;A carousel is available in the following languages and regions:
    </p>

<table>
<tr>
<th>Language</th>
<th>Available regions</th>
</tr>
<tr>
<td>
          English
        </td>
<td>
          All regions where Google Search is available
        </td>
</tr>
<tr>
<td>Portuguese</td>
<td>
          All regions where Google Search is available
        </td>
</tr>
<tr>
<td>
          Spanish
        </td>
<td>
          Mexico
        </td>
</tr>
<tr>
<td>
          Vietnamese
        </td>
<td>
          All regions where Google Search is available
        </td>
</tr>
</table>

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

<h2 id="examples">
      Examples
    </h2>

<p>
      Here's an example of a flashcard page with education Q&amp;A structured data.
    </p>

<form>
<input/>
<textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cell Transport&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Quiz",
      "about": {
        "@type": "Thing",
        "name": "Cell Transport"
      },
      "educationalAlignment": [
        {
          "@type": "AlignmentObject",
          "alignmentType": "educationalSubject",
          "targetName": "Biology"
        }
      ],
      "hasPart": [
        {
          "@context": "https://schema.org/",
          "@type": "Question",
          "eduQuestionType": "Flashcard",
          "text": "This is some fact about receptor molecules.",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "receptor molecules"
          }
        },
        {
          "@context": "https://schema.org/",
          "@type": "Question",
          "eduQuestionType": "Flashcard",
          "text": "This is some fact about the cell membrane.",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "cell membrane"
          }
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
&lt;/html&gt;</textarea>
</form>

<br/>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cell Transport&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "Quiz",
      "about": {
        "@type": "Thing",
        "name": "Cell Transport"
      },
      "educationalAlignment": [
        {
          "@type": "AlignmentObject",
          "alignmentType": "educationalSubject",
          "targetName": "Biology"
        }
      ],
      "hasPart": [
        {
          "@context": "https://schema.org/",
          "@type": "Question",
          "eduQuestionType": "Flashcard",
          "text": "This is some fact about receptor molecules.",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "receptor molecules"
          }
        },
        {
          "@context": "https://schema.org/",
          "@type": "Question",
          "eduQuestionType": "Flashcard",
          "text": "This is some fact about the cell membrane.",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "cell membrane"
          }
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>For your page to be eligible for the education Q&amp;A rich result, you must follow these guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical guidelines</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content guidelines</a></li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Put structured data on the most detailed leaf page possible. Don't add structured data to pages without questions.</li>
<li>All questions must use the <code>Flashcard</code> value for the <code>eduQuestionType</code> property.
      Pages that contain other question types are not eligible for the education Q&amp;A carousel.
</li>
<li>
      Ensure that Googlebot can
      <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#improve_crawl_efficiency">crawl your site efficiently</a>.
    </li>
<li>The questions on your site should be immediately visible to users on the page, meaning that the questions aren't held only
        in a data file or PDF.</li>
<li>If your page has only one question followed by several user-submitted answers, use
      <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage"><code>QAPage</code> markup</a> instead.</li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<p>
      We created these education Q&amp;A content guidelines to ensure that our users are connected with
      learning resources that are relevant. If we find content that violates these guidelines, we'll
      respond appropriately, which may include taking <a href="https://support.google.com/webmasters/answer/9044175">manual action</a>
      and not displaying your content in the education Q&amp;A rich result on Google.
    </p>

<ul>
<li>Education Q&amp;A pages must follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage#content-guidelines">same content guidelines for Q&amp;A pages</a>.</li>
<li>Your page must contain education related questions and answers. There must be at least one
        question and answer pairing on your page, and the answer must be related to and answer the
        user's question.</li>
<li>You are responsible for the accuracy and quality of your education Q&amp;A pages through this
        feature. If a certain amount of your content is found to be inaccurate based on quality
        and pedagogical review processes, then all or a subset of your Q&amp;A pages may not be
        eligible for this feature until you resolve the issues.</li>
</ul>

<h2 id="mark-up-educational-standards">
      Mark up educational standards
    </h2>

<p>
      Learning standards are the learning goals for what students should know and be able to do at
      each grade level. Learning standards have multiple uses, such as linking to content or making
      up a part of a learning progression. Marking up the standards (found under the
      <a href="https://developers.google.com#educational-alignment"><code>educationalAlignment</code></a> field) associated with online learning
      material helps Google organize and surface the information in the most useful way to people
      who may Search for learning content based on these standards. Here's a high-level overview of the schema:
    </p>

<p>
      Here are a few examples of standards:
    </p>

<ul>
<li>Common Core State Standards</li>
<li>Texas Essential Knowledge and Skills (TEKS)</li>
<li>Virginia Standards of Learning (SOL)</li>
<li>BC Performance Standards</li>
<li>Alberta Programs of Studies</li>
<li>The Australian Curriculum (ACARA)</li>
<li>The Victorian Curriculum (F-10)</li>
<li>UK National Curriculum</li>
</ul>

<h2 id="structured-data-type-definitions">
      Structured data type definitions
    </h2>

<p>
      You must include the required properties for your content to be eligible for display as a rich
      result. You can also include the recommended properties to add more information about your
      content, which could provide a better user experience.
    </p>

<h3 id="quiz">
      Quiz
    </h3>

<p>
      A <code>Quiz</code> is a set of flashcards (one or more), which are typically about the same concept or subject.
    </p>

<p>
      The full definition of <a href="https://schema.org/Quiz">Quiz</a> is provided on schema.org.
      The Google-supported properties are the following:
    </p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>hasPart</code></td>
<td><p><code><a href="https://schema.org/Question">Question</a></code></p>
<p>Nested information about the specific flashcard question for the quiz. Use one <code>hasPart</code>
          property to represent a single flashcard.</p>
<p>
          To include multiple flashcards, repeat this property.
        </p>
<devsite-code><pre>{
  "@type": "Quiz",
  "hasPart": {
    "@type": "Question"
  }
}</pre></devsite-code>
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
<td><code>about</code></td>
<td><p><code><a href="https://schema.org/Thing">Thing</a></code></p>
<p>Nested information about the underlying concept behind the <code>Quiz</code>. </p>
<devsite-code><pre>{
  "@type": "Quiz",
  "about": {
    "@type": "Thing"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>about.name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Nested information about the underlying concept behind the <code>Quiz</code>. Multiple entries of this property are allowed.</p>
<devsite-code><pre>{
  "@type": "Quiz",
  "about": {
    "@type": "Thing",
    "name": "Cell transport"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>educationalAlignment</code></td>
<td><p><code><a href="https://schema.org/AlignmentObject">AlignmentObject</a></code></p>
<p>The quiz's alignment to an established educational framework. This property can be repeated
          to align the quiz with a field of study or domain, and the target grade or
          <a href="https://developers.google.com#mark-up-educational-standards">educational standard</a>.</p>
<devsite-code><pre>{
  "@type": "Quiz",
  "educationalAlignment": []
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>educationalAlignment.alignmentType</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A category of alignment between the learning resource and the framework node for the quiz.
          Google Search uses the <a href="https://www.dublincore.org/specifications/lrmi/lrmi_1/">LRMI standard</a>.</p>
<p>
          Repeat the <code>alignmentType</code> property to specify both the field of study and the target grade or educational standard.
        </p>
<ul>
<li>To specify the field of study or domain of the quiz, set the <code>alignmentType</code> property to the <code>educationalSubject</code> value.</li>
<li>To specify the target grade or educational standard of the quiz, set the <code>alignmentType</code> property to the <code>educationalLevel</code> value.</li>
</ul>
<p>
          Here's how to specify both the <code>educationalSubject</code> and <code>educationalLevel</code> properties.
        </p>
<devsite-code><pre>{
  "@type": "Quiz",
  "educationalAlignment": [
     {
       "@type": "AlignmentObject",
       "alignmentType": "educationalSubject",
       "targetName": "Biology"
     },
     {
       "@type": "AlignmentObject",
       "alignmentType": "educationalLevel",
       "targetName": "Fifth grade"
     }

  ]
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>educationalAlignment.targetName</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of a node of an established educational framework. For example: "Grade 7: Cell Structure". </p>
<devsite-code><pre>{
  "@type": "Quiz",
  "educationalAlignment": [
     {
       "@type": "AlignmentObject",
       "targetName": "Grade 7: Cell Structure"
     }
  ]
}</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<h3 id="question">
      Question
    </h3>

<p>
      Each question corresponds to one flashcard, nested under the <code>hasPart</code> property of
      <a href="https://schema.org/Quiz"><code>Quiz</code></a>. Note that these <code>Question</code> requirements are different from the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage#question">Question requirements for <code>QAPage</code></a>.
    <p>
      The full definition of <a href="https://schema.org/Question">Question</a>
      is provided on schema.org. The Google-supported properties are the following:
    </p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>acceptedAnswer</code></td>
<td><p><code><a href="https://schema.org/Answer">Answer</a></code></p>
<p>The full text of the answer to a flashcard. There must only be one <code>acceptedAnswer</code>
          property per <code>Question</code> type.</p>
<devsite-code><pre>{
  "@type": "Question",
  "acceptedAnswer": {
    "@type": "Answer",
    "text": "cell membranes"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>eduQuestionType</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The type of question. You must use this fixed value: <code>Flashcard</code>.</p>
<devsite-code><pre>{
  "@type": "Question",
  "eduQuestionType": "Flashcard”
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>text</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The full text of the flashcard question.</p>
<devsite-code><pre>{
  "@type": "Question",
  "text": "A protein on the surface of HIV can attach to proteins on the surface of healthy human cells. What are the attachment sites on the surface of the cells known as?"
}</pre></devsite-code>
</td>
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
</p></p>
