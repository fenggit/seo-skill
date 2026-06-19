---
source: "https://developers.google.com/search/docs/appearance/structured-data/job-posting"
title: "Job posting ( JobPosting ) structured data for Job Search"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Job posting ( JobPosting ) structured data for Job Search

> Source: https://developers.google.com/search/docs/appearance/structured-data/job-posting
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>You can improve the job seeking experience by adding <code>JobPosting</code> structured data to your job
  posting web pages. Adding structured data makes your job postings eligible to appear in a special
  user experience in Google Search results. You can also integrate with Google by
  <a href="https://jobs.google.com/about/">using a third party job site</a>.</p>

<img alt="An illustration of how the job posting experience can appear in Google Search results" src="https://developers.google.com/static/search/docs/images/jobs-search-ui.png"/>

<p>For employers and job content site owners, this feature brings many benefits:</p>

<ul>
<li><b>More interactive results</b>: Your postings can be eligible to be displayed in
    the job search experience on Google, featuring your logo, reviews, ratings, and job details.</li>
<li><b>More, motivated applicants</b>: The new user experience enables job seekers to
    filter by various criteria like location or job title, meaning you're more likely to attract
    applicants who are looking exactly for that job.</li>
<li><b>Increased chances of discovery and conversion</b>: Job seekers will have a
    new avenue to interact with your postings and click through to your site.</li>
</ul>

<aside>
<b>Does your site provide reviews about other employers?</b> Add <a href="https://developers.google.com/search/docs/appearance/structured-data/employer-rating"><code>EmployerAggregateRating</code> structured data</a>.</aside>

<h2 id="add-structured data">How to add structured data</h2>

<p>
      Structured data is a standardized format for providing information about a page and classifying the page
    content. If you're new to structured data, you can learn more about
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
    </p>

<p>
    Here's an overview of how to build, test, and release structured data.</p>

<ol>
<li>
    Ensure that Googlebot can
    <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#improve_crawl_efficiency">crawl your site efficiently</a>.
  </li>
<li>If you have several copies of the same job posting on your site hosted under different
          URLs, <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">use canonical URLs</a>
        on each copy of the page.</li>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required and recommended properties</a>. Based on the
      format you're using, learn where to <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
    <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
      <br/>
<b>Using JavaScript?</b> Learn how to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.</aside></li>
<li>Follow the <a href="https://developers.google.com#technical-guidelines">technical guidelines</a> and <a href="https://developers.google.com#content-policies">job posting content policies</a>.</li>
<li>Validate your code using the
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.
      You can also preview how your structured data may look on Google Search.</li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
      accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
      login requirements. If the page looks okay, you can
      <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
    <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
      may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>Keep Google informed by using the Indexing API and submitting a sitemap.
      For job posting URLs, we recommend using the Indexing API instead of
      sitemaps because the Indexing API prompts Googlebot to crawl your page sooner. Use the <a href="https://developers.google.com/search/apis/indexing-api">Indexing API</a> to notify Google of a
      new URL to crawl or that content at a URL has been updated.
    <p>However, we still recommend <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">submitting a sitemap</a>
      for coverage of your entire site. We ingest the entire sitemap and recrawl the pages with <code>lastmod</code>
      times that are more recent than the last time those pages were crawled.</p>
</li>
</ol>

<h2 id="example">Examples</h2>

<h3 id="standard-job">
  Standard job posting
    </h3>

<p>Here's an example of an individual job posting using JSON-LD code.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "employmentType" : "CONTRACTOR",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "jobLocation": {
      "@type": "Place",
        "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Amphitheatre Pkwy",
        "addressLocality": "Mountain View",
        "addressRegion": "CA",
        "postalCode": "94043",
        "addressCountry": "US"
        }
      },
      "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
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
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "employmentType" : "CONTRACTOR",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "jobLocation": {
      "@type": "Place",
        "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Amphitheatre Pkwy",
        "addressLocality": "Mountain View",
        "addressRegion": "CA",
        "postalCode": "94043",
        "addressCountry": "US"
        }
      },
      "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="work-from-home-example">
  Work from home job posting
    </h3>

<p>Here's an example of a Work from home job posting using JSON-LD code.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "applicantLocationRequirements": {
        "@type": "Country",
        "name": "USA"
      },
      "jobLocationType": "TELECOMMUTE",
      "employmentType": "FULL_TIME",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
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
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "applicantLocationRequirements": {
        "@type": "Country",
        "name": "USA"
      },
      "jobLocationType": "TELECOMMUTE",
      "employmentType": "FULL_TIME",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="remove-job-postings">Remove a job posting</h2>

<aside>Jobs that are no longer open for applications must be expired in one of
      the following ways. Failure to take timely action on expired jobs may result in a <a href="https://support.google.com/webmasters/answer/2604824">manual action</a>.</aside>

<p><a></a>To remove a job posting that is no longer available, follow these steps:</p>

<ol>
<li>Make sure your page is removed by doing one of the following actions:
            <ul>
<li>Ensure the <code>validThrough</code> property is populated and in the past.</li>
<li>Remove the page entirely (so that requesting it returns a <code>404</code> or <code>410</code> status code).</li>
<li>Remove <code>JobPosting</code> structured data from the page.</li>
</ul>
</li>
<li>Keep Google informed of changes:
            <aside>For job posting URLs, we recommend using the Indexing API instead of
              sitemaps because the Indexing API prompts Googlebot to crawl your page sooner than
              removing the URL from the sitemap. However, we still recommend
              <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">submitting a sitemap</a>
              for coverage of your entire site.</aside>
<ul>
<li>Use the <a href="https://developers.google.com/search/apis/indexing-api">Indexing API</a> to request removal of
               a job posting URL from the Google Search index.
              <p>We ingest the entire sitemap and recrawl the pages with <code>lastmod</code> times that
                are more recent than the last time those pages were crawled.</p>
</li>
</ul>
</li>
</ol>

<h2 id="remote-jobs">Mark up work from home jobs</h2>

<p>
    To make it easier for job seekers to discover work-from-home and remote job opportunities, we
    encourage you to add structured data to your work from home jobs.
  </p>

<p>
   Here's how work from home jobs can appear in Google Search:
  </p>

<img alt="Work from home job posting example in Search results" src="https://developers.google.com/static/search/docs/images/job-work-from-home.png"/>

<p>
    You can also try it out in Google Search:
  </p>

<p>
<a href="https://www.google.com/search?q=work+from+home+jobs"> Work from home jobs</a>
</p>

<aside><b>Feature availability</b>: The actual appearance in search results might be
    different, and you may not see work from home jobs appearing in your region right away. To make
    your work from home jobs eligible for display in the feature, mark
    up your work from home jobs in advance.</aside>

<p>There are three properties that help Google understand which jobs
       can be performed from home:</p>

<ul>
<li><code><a href="https://developers.google.com#job-location-type">jobLocationType</a></code>: Use this property to
        specify that the job is a Work from home job.</li>
<li><code><a href="https://developers.google.com#applicant-location-requirements">applicantLocationRequirements</a></code>:
        Use this property to specify geographic location(s) in which employees may be located for
        work from home jobs. At least one country is required.</li>
<li><code><a href="https://developers.google.com#job-location">jobLocation</a></code>: Use this property to specify where
        the job can be physically performed. You don't need to use this property if there isn't a
        physical location where a job can be performed (for example, an office or construction
        site). Note that the <code>addressCountry</code> property must be specified if this property
        is used.</li>
</ul>

<p>Here are some common scenarios for work from home jobs:</p>

<ul>
<li>The job can be performed at home, but there are geographical restrictions for
        where the employee can be located. The employee doesn't have to go to a physical
        job location or office. Use <code>applicantLocationRequirements</code> and
        <code>jobLocationType</code>.
        <devsite-code><pre>"applicantLocationRequirements": {
  "@type": "Country",
  "name": "USA"
},
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
</li>
<li>The job can be performed at a physical work site located in Detroit, MI, or at home in
        the US. Use <code>jobLocation</code> and <code>jobLocationType</code>.
        <devsite-code><pre>"jobLocation": {
  "@type": "Place",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Detroit",
    "addressRegion": "MI",
    "addressCountry": "US"
  }
 },
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
</li>
<li>The job can be performed at a physical location in Detroit or at home in either
        Michigan or Texas. Use <code>jobLocation</code>, <code>jobLocationType</code>, and <code>applicantLocationRequirements</code>.
        <devsite-code><pre>"jobLocation": {
  "@type": "Place",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "555 Clancy St",
    "addressLocality": "Detroit",
    "addressRegion": "MI",
    "postalCode": "48201",
    "addressCountry": "US"
  }
 },
"applicantLocationRequirements": [{
    "@type": "State",
    "name": "Michigan, USA"
 },{
    "@type": "State",
    "name": "Texas, USA"
 }],
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
</li>
</ul>

<h2 id="company-logo">Update your company logo</h2>

<p>Google uses the same logo for your job postings as the image shown in your company's Knowledge
    Graph card. You can <a href="https://support.google.com/websearch/answer/6325583">suggest a change</a>
     if you prefer a different logo, or else indicate your preferred logo (for both your
    company's Google knowledge panel and its job postings)
    <a href="https://developers.google.com/search/docs/appearance/structured-data/organization#logo">using structured data</a>.</p>

<aside><b>Note</b>: In most cases, Google will review your request within a few
    days.</aside>

<p>If you have a third-party job site, you can provide a different logo for a given organization
    than the image shown in the organization's Google knowledge panel. Google will pick the best logo
    to display in Search results, whether it's the knowledge panel logo or the
    <code>hiringOrganization</code> logo. The <code>logo</code>
    property is only eligible to be shown on your job site, and isn't treated as the canonical logo
    for the organization. For more information, see <a href="https://developers.google.com#hiring">hiringOrganization</a>.</p>

<h2 id="technical-guidelines">Technical guidelines</h2>

<ul>
<li>Put structured data on the most detailed leaf page possible. Don't add structured data to
        pages intended to present a list of jobs (for example, search result pages). Instead, apply
        structured data to the most specific page describing a single job with its
        relevant details.</li>
<li>Add a <code>JobPosting</code> property for each job posting that you want to advertise. The structured
        data must appear on the same page as the job description that job seekers can read in their
        browser.</li>
<li>Most properties must only occur once in your job posting web page, unless the description
        specifically indicates that it can be added more than once.</li>
<li><p>If you choose to use sitemaps to keep Google informed of changes to job posting URLs,
        follow the <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines">general sitemap guidelines</a>.
         In addition, the following sitemap guidelines apply to job posting URLs.</p>
<ul>
<li>Make sure Googlebot can access the URLs in the sitemap. Be sure that the URLs you include in the
            sitemap are not behind a firewall or disallowed by your robots.txt file.</li>
<li>Use as accurate a time as possible for the <code>&lt;lastmod&gt;</code> (sitemap),
            <code>&lt;pubDate&gt;</code> (RSS), or <code>&lt;updated&gt;</code> (Atom) values to indicate
            when the page was added or changed. The value must be the last time that the content at the
            URL changed. It's important that you use accurate times; crawl bandwidth is limited and accurate
            times help us avoid re-crawling pages that haven't changed. In addition, the more Google has to
            crawl your pages, the more load will be placed on your servers.</li>
<li>Don't include search results pages, list pages, or other dynamic pages in the sitemap.</li>
<li>The URLs in the sitemap must include
            <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">the canonical page</a>
            for each job posting.</li>
</ul>
</li>
</ul>

<h2 id="content-policies">
      Job posting content policies
    </h2>

<p>
      We created the job posting content policies to ensure that our users are connected with jobs
      that are open, relevant, and easy to apply to. The
      <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a> and
      <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies for Google web search</a>
      also apply to job postings. If we find content that violates these
      policies, we'll respond appropriately, which may include taking
      <a href="https://support.google.com/webmasters/answer/9044175">manual action</a> and removing
      the job posting(s) from the job search experience on Google.</p>

<h3 id="irrelevant-content">Irrelevant content</h3>

<p>
      The <code>JobPosting</code> markup must only be used on pages that contain a single job
      posting. We don't allow the use of <code>JobPosting</code> markup in any other page, including
      pages that do not list any job.
    </p>

<h3 id="incomplete">
      Incomplete content
    </h3>

<p>
      We don't allow job postings with incomplete job descriptions.
    </p>

<h3 id="misrepresentation">Misrepresentation</h3>

<p>
      We don't allow job postings that attempt to impersonate another person or organization, or
      otherwise engage in activities intended to deceive, defraud, or mislead others. This includes
      falsely implying affiliation with, or endorsement by, another individual or organization. This
      also includes using multiple accounts to evade our policies, bypass blocks, or otherwise
      subvert restrictions placed on your account.
    </p>

<p>
      Policy violation examples include:
    </p>

<ul>
<li>Jobs or content that represent the employer in a way that is not accurate, realistic, or
        truthful.</li>
<li>Jobs posting for fake or non-existent jobs. This includes job postings with the primary
        purpose of collecting information about applicants, rather than seeking to employ these
        applicants.</li>
<li>Job titles, description, and other details that use <a href="https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing">keyword stuffing</a>
        to manipulate search rankings.</li>
<li>Providing false location data that does not match the actual location of the job.</li>
<li>Job postings on behalf of an organization or company without authorization.</li>
</ul>

<h3 id="profanity">Profanity and vulgar language </h3>

<p>
      We don't allow job postings that contain obscene, profane, or offensive language.
    </p>

<h3 id="advertisements">Advertisements disguised as a job posting</h3>

<p>
      We don't allow promotional content disguised as a job posting, such as those posted by a
      third party (for example, <a href="https://developers.google.com/search/docs/essentials/spam-policies#thin-affiliate-pages">affiliate programs</a>).
    </p>

<h3 id="legal-removal">Legal removal requests </h3>

<p>
      If Google receives a complaint that content in a job posting may violate the law,
      the job posting will be handled in accordance with <a href="https://support.google.com/legal/answer/3110420">Search policies</a>.
    </p>

<h3 id="expired-job-postings">Expired job postings</h3>

<p>
      We don't allow expired job postings. Ideally you should
      <a href="https://developers.google.com#remove-job-postings">remove expired job postings</a> from your website. If you
      prefer to not remove them, then you need to ensure the <code>validThrough</code> property is
      populated and in the past. This helps people review only the job postings that are still
      hiring.
    </p>

<h3 id="jobs-without-way-to-apply">Jobs without a way to apply</h3>

<p>
      We don't allow job postings that don't have a way to apply. This includes:
    </p>

<ul>
<li>Job postings that advertise events such as career fair invitations.</li>
<li>Job postings that require a login to view the job description. Users must be able to see
        the job posting details without the need to login. </li>
</ul>

<h3 id="resume-collection">Resume collection</h3>

<p>
      Publishers may solicit resume collections for open positions only. We may remove solicitations
      that collect candidate data, but are not currently hiring.
    </p>

<h3 id="job-requests">Job requests</h3>

<p>
      Job postings must describe the open position, include any qualifications needed, and include
      other information that would be relevant to a user looking for a job. We don't allow job
      postings where the job applicant is offering to perform a job.
    </p>

<h3 id="payment-required">Payment required</h3>

<p>
      We don't allow job postings that require payment from applicants.
    </p>

<h3 id="editorial">
      Editorial content
    </h3>

<p>
      To ensure our users can understand your content and can easily apply for the job, we don't
      allow content that spams the page with obstructive text and images, excessive and distracting
      ads, or content that doesn't add any value to the job posting.
    </p>

<p>
      We don't allow grammatically incorrect content. Follow basic grammar rules that are applicable to
      your content's language or writing system (such as using proper capitalization, avoiding
      writing text in all caps), and only use acronyms or abbreviations that are widely understood.
    </p>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>This section describes the structured data types related to job postings.</p>

<p>You must include the required properties for your content to be eligible for display in the job
    experience on Google Search. You can also include the recommended properties to add more
    information about your content, which could provide a better user experience.</p>

<h3 id="job-posting-definition"><code>JobPosting</code></h3>

<p>
      The full definition of <code>JobPosting</code> is available at
      <a href="https://schema.org/JobPosting">schema.org/JobPosting</a>.
      The Google-supported properties are:
    </p>

<table>
<colgroup>
<col/>
</colgroup>
<thead>
<tr>
<th>Required properties</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>datePosted</code></td>
<td><p><code><a href="https://schema.org/Date">Date</a></code></p>
<p>The original date that employer posted the job in
              <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
              For example, "2017-01-24" or "2017-01-24T19:33:17+00:00".</p>
<devsite-code><pre>"datePosted": "2016-02-18"</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The full description of the job in HTML format.</p>
<p>The <code>description</code> must be a complete representation of the job, including
              job responsibilities, qualifications, skills, working hours, education requirements, and
              experience requirements. The <code>description</code> can't be the same as the <code>title</code>.</p>
<p>Additional guidelines:</p>
<ul>
<li>You must format the description in HTML.</li>
<li>At minimum, add paragraph breaks using <code>&lt;br&gt;</code>, <code>&lt;p&gt;</code>,
                or <code>\n</code>.</li>
<li>The feature recognizes the following HTML tags: <code>&lt;p&gt;</code>,
                <code>&lt;ul&gt;</code>, and <code>&lt;li&gt;</code>.</li>
<li>The feature doesn't recognize header and character-level tags, such as
             <code>&lt;h1&gt;</code>, <code>&lt;strong&gt;</code>, and <code>&lt;em&gt;</code>.
             While the tags won't affect the formatting in the feature, you can safely include them on
             the page.</li>
</ul>
</td>
</tr>
<tr>
<td><code>hiringOrganization</code></td>
<td><p><code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The organization offering the job position. This must be the name of the company (for
              example, "Starbucks, Inc"), and not the specific location that is hiring (for example,
              "Starbucks on Main Street"). For example:</p>
<devsite-code><pre>"hiringOrganization": {
  "@type": "Organization",
  "name": "MagsRUs Wheel Company",
  "sameAs": "http://www.magsruswheelcompany.com"
}</pre></devsite-code>
<p>
              If the organization is hiring anonymously (for example, a staffing agency on behalf of
              an anonymous employer or an employer directly on your platform), use the <code>confidential</code>
              value for the <code>hiringOrganization.name</code> field. For example:
            </p>
<devsite-code><pre>"hiringOrganization": {
  "@type": "Organization",
  "name": "confidential"
}</pre></devsite-code>
<p><b>Logos on third-party job sites</b></p>
<p>If you have a third-party job site, you can provide a different logo for a given
              organization than the image shown in the organization's Google knowledge panel. To
              request a different logo for a hiring organization, add the logo property to the
              <code>hiringOrganization</code> array. For <code>JobPosting</code> structured data, the image width and height ratio must be between 0.75 and 2.5.
              Make sure that you follow the
              <a href="https://developers.google.com/search/docs/appearance/structured-data/organization#logo">logo image guidelines</a> and
              <a href="https://developers.google.com#company-logo">Company logo guidelines</a>. For example:
<devsite-code><pre>"hiringOrganization": {
  "@type": "Organization",
  "name": "MagsRUs Wheel Company",
  "sameAs": "http://www.magsruswheelcompany.com",
  "logo": "https://www.example.com/images/logo.png"
}</pre></devsite-code>
</p></td>
</tr>
<tr>
<td><code>jobLocation</code></td>
<td><p><code><a href="https://schema.org/Place">Place</a></code></p>
<p>The physical location(s) of the business where the employee will report to work (such as
          an office or worksite), not the location where the job was posted. Include as many properties
          as possible. The more properties you provide, the higher quality the job posting is to our
          users. Note that you must include the <code>addressCountry</code> property. For example:</p>
<devsite-code><pre>"jobLocation": {
  "@type": "Place",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "555 Clancy St",
    "addressLocality": "Detroit",
    "addressRegion": "MI",
    "postalCode": "48201",
    "addressCountry": "US"
  }
}</pre></devsite-code>
<p><b>Multiple physical locations</b></p>
<p>If the job has multiple locations, add multiple <code>jobLocation</code> properties in an array.
          Google will choose the best location to display based on the job seeker's query.</p>
<p><b>Remote jobs</b></p>
<p>For jobs in which the employee may or must work remotely 100% of the time, you must use
          <code><a href="https://developers.google.com#job-location-type">jobLocationType</a></code>. The <code>jobLocation
          </code> property isn't required if
          <code><a href="https://developers.google.com#applicant-location-requirements">applicantLocationRequirements</a></code>
          is present.</p>
</td>
</tr>
<tr>
<td><code>title</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The title of the job (not the title of the posting). For example, "Software Engineer" or
          "Barista". For example:</p>
<devsite-code><pre>"title": "Software Engineer"</pre></devsite-code>
<p>Best practices:</p>
<ul>
<li>This property must be the title of the job only.</li>
<li>Don't include job codes, addresses, dates, salaries, or company names in the <code>title</code> property.
          <p><b>Not recommended</b>: Apply now for IT job -FRENCH speaker in Bucharest</p>
<p><b>Recommended</b>: Market Specialist, French speaker</p>
</li>
<li>Provide concise, readable titles.</li>
<li>Don't overuse special characters such as <code>!</code> and <code>*</code>. Abusing special characters might
            cause your structured data to be considered as
            <a href="https://support.google.com/webmasters/answer/3498001?&amp;ref_topic=6003164">Spammy Structured Markup</a>. Numbers and characters such as <code>/</code> and <code>-</code> are acceptable.
          <p><b>Not recommended</b>: *** WAREHOUSE HIRING NOW!! ON A BUS ROUTE!! ***</p>
<p><b>Recommended</b>: Shipping and Receiving Warehouse Associate</p></li>
<li>Don't use <code>name</code> instead of <code>title</code>. The properties <code>title</code>
            and <code>name</code> aren't interchangeable.</li>
<li>If you're a third party job site, don't attempt to modify the job title to follow the
          <a href="https://developers.google.com#guidelines">guidelines</a>, as it can make the title unreadable. Instead, provide the title as you
          received it from the employer.</li>
</ul>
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
<td><code>applicantLocationRequirements</code></td>
<td><p><code><a href="https://schema.org/AdministrativeArea">AdministrativeArea</a></code></p>
<p>The geographic location(s) in which employees may be located for to be eligible for the
          Work from home job. The job description must clearly state that the applicant may be
          located in certain geographical location(s). This property is required if applicants may
          be located in one or more geographic locations and the job is 100% remote.</p>
<p>The following example suggests a job that can be done remotely anywhere within the United
          States:</p>
<devsite-code><pre>"applicantLocationRequirements": {
  "@type": "Country",
  "name": "USA"
},
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
<p>The following example suggests a job can either be done remotely from the country of
          Canada or executed at a physical location in Detroit, MI:</p>
<devsite-code><pre>"jobLocation": {
  "@type": "Place",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "555 Clancy St",
    "addressLocality": "Detroit",
    "addressRegion": "MI",
    "postalCode": "48201",
    "addressCountry": "US"
  }
 },
"applicantLocationRequirements": {
    "@type": "Country",
    "name": "Canada"
 },
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>baseSalary</code></td>
<td><p><code><a href="https://schema.org/MonetaryAmount">MonetaryAmount</a></code></p>
<p>The actual base salary for the job, as provided by the employer (not an estimate).
          <aside><b>Note</b>: Only employers can provide
            <code>baseSalary</code>.
        
        </aside>
<p>For the <code>unitText</code> of
          <code><a href="https://schema.org/QuantitativeValue">QuantitativeValue</a></code>, use one of the
          following case-sensitive values:</p>
<ul>
<li><code>HOUR</code></li>
<li><code>DAY</code></li>
<li><code>WEEK</code></li>
<li><code>MONTH</code></li>
<li><code>YEAR</code></li>
</ul>
<p>For example:</p>
<devsite-code><pre>"baseSalary": {
  "@type": "MonetaryAmount",
  "currency": "USD",
  "value": {
    "@type": "QuantitativeValue",
    "value": 40.00,
    "unitText": "HOUR"
  }
}</pre></devsite-code>
<p>To specify a salary range, define a <code>minValue</code> and a <code>maxValue</code>, rather
          than a single <code>value</code>. For example:</p>
<devsite-code><pre>"baseSalary": {
  "@type": "MonetaryAmount",
  "currency": "USD",
  "value": {
    "@type": "QuantitativeValue",
    "minValue": 40.00,
    "maxValue": 50.00,
    "unitText": "HOUR"
  }
}</pre></devsite-code>
</p></td>
</tr>
<tr>
<td><code>directApply</code></td>
<td><p><code><a href="https://schema.org/Boolean">Boolean</a></code></p>
<p>Indicates whether the URL that's associated with this job posting enables direct
          application for the job.</p>
<aside>Since we are still developing how we are using this information, you
          may not see any appearance or effect in Google Search right away.</aside>
<p>We define a direct apply experience in terms of the actions that
          are required from the user to apply to the job. This means that a user is
          offered a short and simple application process on your page without unnecessary
          intermediate steps. If the user has to click apply, complete an application form, sign
          in or log in more than once in the application journey, it means that you aren't offering
          a direct apply experience.</p>
<p>
          You likely offer a direct apply experience if you provide one of the following experiences:
        </p>
<ul>
<li>The user completes the application process on your site.</li>
<li>Once arriving at your page from Google, the user doesn't have to click apply and provide
            user information more than once to complete the application process</li>
<li>The job posting includes instructions on how to apply (for example, the job posting lists the email
            address, phone number, or physical address where they can submit the application) or directly
            schedule an interview with an employer. These instructions must be for directly contacting
            the actual company hiring for the job, or their representative.</li>
</ul>
</td>
</tr>
<tr>
<td><code>employmentType</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Type of employment. For example:</p>
<devsite-code><pre>"employmentType": "CONTRACTOR"</pre></devsite-code>
<p>Choose one or more of the following case-sensitive values:</p>
<ul>
<li><code>FULL_TIME</code>: The job is a full-time position.</li>
<li><code>PART_TIME</code>: The job is a part-time position.</li>
<li><code>CONTRACTOR</code>: The job is a contractor position.</li>
<li><code>TEMPORARY</code>: The job is a temporary position.</li>
<li><code>INTERN</code>: The job is an internship position.</li>
<li><code>VOLUNTEER</code>: The job is a volunteer position.</li>
<li><code>PER_DIEM</code>: The job is paid by the day.</li>
<li><code>OTHER</code>: The job is a different type of position that's not covered by the other possible values.</li>
</ul>
<p>You can include more than one <code>employmentType</code> property. For example:</p>
<devsite-code><pre>"employmentType": ["FULL_TIME", "CONTRACTOR"]</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>identifier</code></td>
<td><p><code><a href="https://schema.org/PropertyValue">PropertyValue</a></code><p>
<p>The hiring organization's unique identifier for the job.</p>
<p>For example:</p>
<devsite-code><pre>"identifier": {
  "@type": "PropertyValue",
  "name": "MagsRUs Wheel Company",
  "value": "1234567"
}</pre></devsite-code>
</p></p></td>
</tr>
<tr>
<td><code>jobLocationType</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Set this property with the value <code>TELECOMMUTE</code> for jobs in which the employee may
          or must work remotely 100% of the time (from home or another location of their choosing).
          In addition to adding <code>jobLocationType</code>, the job description must clearly state
          that the job is 100% remote. The <code>jobLocationType</code> property is required if the
          job is 100% remote.</p>
<p><b>Requirements</b></p>
<ul>
<li>Jobs marked as <code>TELECOMMUTE</code> must be fully remote. Don't mark up jobs that
            allow occasional work-from-home, jobs for which remote work is a negotiable benefit, or
            have other arrangements that are not 100% remote. The "gig economy" nature of a job
            doesn't imply that it is or is not remote.</li>
<li>You must specify a minimum of one country from which applicants are eligible to work,
            using
            <code><a href="https://developers.google.com#applicant-location-requirements">applicantLocationRequirements</a></code>
            (preferred), or a default to the
            country of a <code>jobLocation</code> (provided there is an option to work at a physical
            location as well). If a remote job doesn't contain
            <code>applicantLocationRequirements</code>, Google shows the job to anyone in the
            country specified in <code>jobLocation</code>.</li>
</ul>
<p>The following example shows that the employee can physically report to work at a job
         site located in Tucson, AZ OR can work remotely within the US:</p>
<devsite-code><pre>"jobLocation": {
  "@type": "Place",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Tucson",
    "addressRegion": "AZ",
    "addressCountry": "US"
  }
 },
"jobLocationType": "TELECOMMUTE"</pre></devsite-code>
<aside>Google continues to support <code>TELECOMMUTE</code> as an
          <code>additionalProperty</code> of <code>jobLocation</code>. While we don't have immediate
          plans to deprecate <code>additionalProperty</code>, we encourage the use of the new schema
          where possible.</aside>
</td>
</tr>
<tr>
<td><code>validThrough</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<aside><b>Note</b>: This is required for job postings that have an expiration date.</aside>
<p>The date when the job posting will expire in
          <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
          For example, "2017-02-24" or "2017-02-24T19:33:17+00:00".  For example:</p>
<devsite-code><pre>"validThrough": "2017-03-18T00:00"</pre></devsite-code>
<p>If a job posting never expires, or you do not know when the job will expire, do not
          include this property. If the job is filled before the expiration date occurs, <a href="https://developers.google.com#remove">remove the job posting</a>.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="education-and-experience-properties-beta">
      Education and experience properties (beta)
    </h3>

<p>
      In addition to the recommended <code>JobPosting</code> properties, you can add the following
      beta properties to add more information about the education and experience of a job posting.
      Since we are still developing how we are using this information, you may not see any
      appearance or effect in Google Search right away.
    </p>

<p>Here's an example of a job posting that requires a bachelor's degree and three years of experience.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "educationRequirements" : {
        "@type" : "EducationalOccupationalCredential",
        "credentialCategory" : "bachelor degree"
      },
      "experienceRequirements" : {
        "@type" : "OccupationalExperienceRequirements",
        "monthsOfExperience" : "36"
      },
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "employmentType" : "CONTRACTOR",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "jobLocation": {
        "@type": "Place",
        "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Amphitheatre Pkwy",
        "addressLocality": ", Mountain View",
        "addressRegion": "CA",
        "postalCode": "94043",
        "addressCountry": "US"
        }
      },
     "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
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
    &lt;title&gt;Software Engineer&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org/",
      "@type" : "JobPosting",
      "title" : "Software Engineer",
      "educationRequirements" : {
        "@type" : "EducationalOccupationalCredential",
        "credentialCategory" : "bachelor degree"
      },
      "experienceRequirements" : {
        "@type" : "OccupationalExperienceRequirements",
        "monthsOfExperience" : "36"
      },
      "description" : "&lt;p&gt;Google aspires to be an organization that reflects the globally diverse audience that our products and technology serve. We believe that in addition to hiring the best talent, a diversity of perspectives, ideas and cultures leads to the creation of better products and services.&lt;/p&gt;",
      "identifier": {
        "@type": "PropertyValue",
        "name": "Google",
        "value": "1234567"
      },
      "datePosted" : "2024-01-18",
      "validThrough" : "2024-03-18T00:00",
      "employmentType" : "CONTRACTOR",
      "hiringOrganization" : {
        "@type" : "Organization",
        "name" : "Google",
        "sameAs" : "https://www.google.com",
        "logo" : "https://www.example.com/images/logo.png"
      },
      "jobLocation": {
        "@type": "Place",
        "address": {
        "@type": "PostalAddress",
        "streetAddress": "1600 Amphitheatre Pkwy",
        "addressLocality": ", Mountain View",
        "addressRegion": "CA",
        "postalCode": "94043",
        "addressCountry": "US"
        }
      },
     "baseSalary": {
        "@type": "MonetaryAmount",
        "currency": "USD",
        "value": {
          "@type": "QuantitativeValue",
          "value": 40.00,
          "unitText": "HOUR"
        }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<table>
<colgroup>
<col/>
</colgroup>
<thead>
<tr>
<th>Recommended properties (beta)</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>educationRequirements</code></td>
<td>
<p><code><a href="https://schema.org/EducationalOccupationalCredential">EducationalOccupationalCredential</a></code> or
          <code><a href="https://schema.org/Text">Text</a></code></p>
<p>The educational background needed for the job posting. If there aren't any educational
          requirements, use the <code>no requirements</code> value. If you don't know the educational
          requirements, don't add this property.
        </p>
<p>
          This property can be repeated in an array. For example:
        </p>
<devsite-code><pre>"educationRequirements": [
  {
    "@type": "EducationalOccupationalCredential",
    "credentialCategory": "bachelor degree" },
  {
    "@type": "EducationalOccupationalCredential",
    "credentialCategory": "postgraduate degree"
  }
]</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>educationRequirements.credentialCategory</code></td>
<td>
<p>
<code><a href="https://schema.org/Text">Text</a></code></p>
<p>The level of education that's required for the job posting. Use one of the following values:</p>
<ul>
<li><code>high school</code>: The job requires high school education.</li>
<li><code>associate degree</code>: The job requires an associate degree.</li>
<li><code>bachelor degree</code>: The job requires a bachelor degree.</li>
<li><code>professional certificate</code>: The job requires a professional certificate.</li>
<li><code>postgraduate degree</code>: The job requires a postgraduate degree.</li>
</ul>
<aside>The list of values may not apply to all countries; you can pick the closest equivalent.</aside>
<p>
          In addition to adding this property, continue to describe the education requirements in
          the <a href="https://developers.google.com#description"><code>description</code></a> property.
        </p>
</td>
</tr>
<tr>
<td><code>experienceRequirements</code></td>
<td>
<p><code><a href="https://schema.org/OccupationalExperienceRequirements">OccupationalExperienceRequirements</a></code> or
          <code><a href="https://schema.org/Text">Text</a></code></p>
<p>The experience that's required for the job posting. If there aren't any
          requirements, use the <code>no requirements</code> value.</p>
<p>
          In addition to adding this property, continue to describe the experience requirements in
          the <a href="https://developers.google.com#description"><code>description</code></a> property.
        </p>
</td>
</tr>
<tr>
<td><code>experienceRequirements.monthsOfExperience</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The minimum number of months of experience that are required for the job posting.</p>
<p>
          If there are more complex experience requirements, use the experience that represents the minimum number that is required for a candidate. For example:</p>
<ul>
<li>
            12 months as a chef <b>or</b> 24 months as a sous chef: This implies that the candidate may have either experience of the two required options, and the minimum requirement is 12 months.
            </li>
<li>
            12 months as a chef <b>and</b> 24 months as a sous chef: This is implies that the candidate has to fulfill all given requirements, and the minimum requirement is 24 months.
            </li>
</ul>
</td>
</tr>
<tr>
<td><code>experienceInPlaceOfEducation</code></td>
<td>
<p>Boolean</p>
<p>If set to true, this property indicates whether a job posting will accept experience in
          place of its formal educational qualifications. If set to true, you must include both the
          <code>experienceRequirements</code> and <code>educationRequirements</code> properties.</p>
</td>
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

<p>If your job posting isn't appearing in the job search results or if you've received
      a manual action for
      <a href="https://support.google.com/webmasters/answer/3498001?&amp;ref_topic=6003164">Spammy
      Structured Markup</a> in Search Console, try to resolve the most common issues.
      If you're still experiencing issues, make sure you <a href="https://developers.google.com#guidelines">review our
      guidelines</a>.</p>

<h3 id="structured-data-is-on-the-wrong-page">Structured data is on the wrong page</h3>

<p> <b>What caused the issue</b>: A job listing page
      (a search results page that contains one or more job postings) has <code>JobPosting</code>
      structured data on the page. <code>JobPosting</code> structured data must only be on a
      job posting page (a page that contains a single job and isn't a search results page). You
      may have received the Search Console message: "Structured data policy violation - A list page
      should not include structured data for individual jobs".</p>

<p> <b>Fix the issue</b></p>

<ol>
<li>Remove <code>JobPosting</code> structured data from the listing page. Only place
          <code>JobPosting</code> structured data on pages that are dedicated to a single job posting.</li>
<li>After you resolve the issue,
          <a href="https://support.google.com/webmasters/answer/35843">submit your site for reconsideration</a>.</li>
</ol>

<h3 id="content-doesnt-match-the-structured-data">Content doesn't match the structured data</h3>

<p> <b>What caused the issue</b>: A page includes
      content that doesn't match the structured data on the page. For example, the title of a job on
      the page doesn't match the value listed for the <code>title</code> property. There may also be
      spammy content, like click-baity titles and descriptions, the job seems to be fake, or the
      <a href="https://developers.google.com#misrepresentation">job posting isn't representative</a> of the actual job.</p>

<p>
      Another example is when the job salary is in the markup but not on the job page. This is also
      a violation of the content guidelines, as all information in the markup
      must be visible on the job page.
    </p>

<p>
      For a full list of examples, see the examples in <a href="https://developers.google.com#content-policies">our content policies</a>.
      You may have received this Search Console message: "Structured data policy violation -
      Content on pages found to be different than structured data on the page".</p>

<p> <b>Fix the issue</b></p>

<ol>
<li>Verify that the structured data aligns with the actual content on the page, is
        representative of the job to be performed, and doesn't mislead users.</li>
<li>Use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
        to make sure that the content is visible on the rendered page (the rendered page is how
        Google sees your page).</li>
<li>After you resolve the issue,
        <a href="https://support.google.com/webmasters/answer/35843">submit your site for
          reconsideration</a>.</li>
</ol>

<h3 id="expired-jobs-are-still-live">Expired jobs are still live</h3>

<p> <b>What caused the issue</b>: Users can still
      access the page through the jobs experience on Google even though the job has expired. Usually,
      this is because of the following reasons:</p>

<ul>
<li>The <code>validThrough</code> property is missing or isn't set to the past.</li>
<li>The page is still live.</li>
<li>The job posting's apply option flow directs to an expired job posting page.</li>
<li><code>JobPosting</code> structured data is still present on the page even though the job
          has expired.</li>
</ul>

<p>You may have received this Search Console message: "Structured data policy violation -
      JobPosting structured data on expired job".</p>

<p> <b>Fix the issue</b>
<ol>
<li>Remove the expired job posting by doing one of the following:
          <ul>
<li>Ensure the <code>validThrough</code> property is populated and in the past.</li>
<li>Remove the page entirely (so that requesting it returns a <code>404</code> or <code>410</code> status code).</li>
<li>Remove <code>JobPosting</code> structured data from the page.</li>
</ul>
</li>
<li>Keep Google informed by using the <a href="https://developers.google.com/search/apis/indexing-api">Indexing API</a>.
          <aside>For job posting URLs, we recommend using the Indexing API instead of
            sitemaps because the Indexing API prompts Googlebot to crawl your page sooner than
            removing the URL from the sitemap. However, we still recommend
            <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">submitting a sitemap</a>
            for coverage of your entire site.</aside>
</li>
<li>After you resolve the issue,
           <a href="https://support.google.com/webmasters/answer/35843">submit your site for reconsideration</a>.</li>
</ol>
<h3 id="apply-option-is-missing">Apply option is missing</h3>
<p> <b>What caused the issue</b>: There's no way
      for the user to apply for the job on the job posting page. You may have received this Search
      Console message: "Structured data policy violation - Can't submit application on job offer page."</p>
<p> <b>Fix the issue</b></p>
<ol>
<li>Make sure there's a way for users to apply for the job on the page.</li>
<li>After you resolve the issue,
        <a href="https://support.google.com/webmasters/answer/35843">submit your site for
          reconsideration</a>.</li>
</ol>
<h3 id="logo-is-incorrect">Logo is incorrect</h3>
<p> <b>What caused the issue</b>: Your site doesn't
      have a Google knowledge panel or the knowledge panel shows an incorrect logo for your site. Google
      uses the same logo for your job postings as the image shown in your company's knowledge panel
      card. For more information about how Google selects your logo, see
      <a href="https://developers.google.com#company-logo">Update your company logo</a>.</p>
<p> <b>Fix the issue</b></p>
<p>There are two ways you can fix the issue:</p>
<ul>
<li><b>Make sure you specify the correct logo with the
        <code><a href="https://developers.google.com#hiring">hiringOrganization.logo</a></code> property.</b>
        Make sure that the image width and height ratio is between 0.75 and 2.5.
        Updating the structured data is faster than updating the Google knowledge panel and doesn't require you to be verified for
        your knowledge panel.</li>
<li><b><a href="https://support.google.com/posts/answer/7534842">Suggest a change</a> to your
        knowledge panel.</b> Updating your knowledge panel provides more control over how your organization
        appears on Google, but it may take longer to update. If you need to fix a logo issue quickly,
        add the <code><a href="https://developers.google.com#hiring">hiringOrganization.logo</a></code> property.</li>
</ul>
<h3 id="job-location-is-missing-or-incorrect">Job location is missing or incorrect</h3>
<p> <b>What caused the issue</b>: Google doesn't
      understand the value(s) provided for the <code>jobLocation</code>, <code>addressLocality</code>,
      or <code>addressRegion</code> properties. Google tries to match the location information to a
      physical location, and the location provided is either missing or incorrect.</p>
<p> <b>Fix the issue</b></p>
<ol>
<li>Make sure the structured data includes values for <code>jobLocation</code>,
        <code>addressLocality</code>, or <code>addressRegion</code> (depending on the location, not
        all of the location properties are applicable).
        <aside>We recommend that you include as many location properties as possible. The
          more properties you provide, the higher quality the job posting is to users.</aside>
</li>
<li>Validate the location fix:
    <ol>
<li>Open the <a href="https://search.google.com/test/rich-results">Rich Results Test</a>.</li>
<li>Enter the job posting URL in the Fetch URL box.</li>
<li>Click <b>Validate</b>.</li>
<li>Click <b>Preview</b>.
          <p><b>Success</b>: The Rich Results Test displays the correct
            job location in the Google Search Preview Tool.</p>
<p><b>Try again</b>: The Rich Results Test displays "false"
            for the job location in the Google Search Preview Tool. Make sure the
            location is a real location.</p>
</li>
</ol>
</li>
</ol>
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
    <h3 id="use-custom-utm-parameters-in-google-analytics">
      Use custom UTM parameters in Google Analytics
    </h3>
<p>Use our custom <a href="https://support.google.com/analytics/answer/1037445">
  UTM parameters</a> to track visits after a user is directed from the job detailed page to your
  site. You can use the parameters with
  <a href="https://google.com/analytics">Google Analytics</a>
  or other third-party tracking tools:</p>
<devsite-code><pre>utm_campaign=google_jobs_apply</pre></devsite-code>
<devsite-code><pre>utm_source=google_jobs_apply</pre></devsite-code>
<devsite-code><pre>utm_medium=organic</pre></devsite-code>
<p>If you're experiencing unexpected fluctuations or inconsistencies in your traffic, use the
  <a href="https://support.google.com/analytics/troubleshooter/7480067">
    troubleshooter</a> to identify and resolve the issues.</p>
<h2 id="region-availability">Region availability</h2>
<p>We are excited to bring the job search experience on Google to more regions around the world. The experience is currently available in the following regions.</p>
<ul>
<li><b>Asia</b>: Available in the following countries:
    <ul>
<li>Bangladesh</li>
<li>Hong Kong</li>
<li>India</li>
<li>Indonesia</li>
<li>Japan</li>
<li>Kazakhstan</li>
<li>Kyrgyzstan</li>
<li>Malaysia</li>
<li>Pakistan</li>
<li>Philippines</li>
<li>Singapore</li>
<li>Sri Lanka</li>
<li>Taiwan</li>
<li>Thailand</li>
<li>Uzbekistan</li>
<li>Vietnam</li>
</ul>
</li>
<li><b>Europe</b>: Available in the following countries:
    <ul>
<li>Austria</li>
<li>Belarus</li>
<li>Belgium</li>
<li>Denmark</li>
<li>France</li>
<li>Germany</li>
<li>Greece</li>
<li>Italy</li>
<li>Netherlands</li>
<li>Portugal</li>
<li>Russia</li>
<li>Spain</li>
<li>Switzerland</li>
<li>United Kingdom</li>
</ul>
</li>
<li><b>Latin America</b>: Available in the entire region</li>
<li><b>Middle East and North Africa</b>: Available in the following countries:
    <ul>
<li>Algeria</li>
<li>Bahrain</li>
<li>Egypt</li>
<li>Iraq</li>
<li>Jordan</li>
<li>Kuwait</li>
<li>Lebanon</li>
<li>Libya</li>
<li>Morocco</li>
<li>Oman</li>
<li>Palestine</li>
<li>Qatar</li>
<li>Saudi Arabia</li>
<li>Tunisia</li>
<li>United Arab Emirates</li>
</ul>
</li>
<li><b>North America</b>: Available in the entire region</li>
<li><b>Sub-Saharan Africa</b>: Available in the entire region</li>
</ul>
<devsite-hats-survey></devsite-hats-survey>
</p></p>
