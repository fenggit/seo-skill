---
source: "https://developers.google.com/search/docs/appearance/structured-data/book"
title: "Book actions ( Book ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Book actions ( Book ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/book
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Book actions make Google Search an entry point to discover books and authors. This enables
      Search users to quickly buy or borrow the books that they find directly from Search results.
      For example, a user can search for <i>Charlotte's Web</i> and be presented with results that
      allow them to buy or borrow the book. As a provider of books, you can provide a feed of data to Google
      with the structured data schema provided here. Our specification provides
      <code>ReadAction</code> to let users buy a book and <code>BorrowAction</code> to borrow
      a book.</p>

<img alt="A book action in Search results" src="https://developers.google.com/static/search/docs/images/books01.png"/>

<aside>
<b>Note</b>: The actual appearance in search results might be different.
    </aside>

<aside><b>Note:</b> To ensure robust coverage and better serve Search users, this feature
      is currently limited to book providers with a wide selection of available books. If you'd
      like to participate,
      <a href="https://docs.google.com/forms/d/e/1FAIpQLSd0mg2Yu6kNzBjkFSWQuiu61WIXo2kBmwFuwaA3JHiw7MfCdg/viewform">
        register your interest</a>. If you indicate interest in this feature, it doesn't guarantee
      your participation.</aside>

<p>Read actions and borrow actions, which are incorporated into the panels, display options to
      buy or borrow the book. Through links you provide, read actions and borrow actions send users
      directly from the knowledge panel and other Google surfaces to a book page on your website or
      app.</p>

<p>The order of providers in the knowledge panel is personalized and dynamic to each user. This
      means different users see different orderings, and the same user might see different orderings
      at different times. There are a variety of factors that affect a given ordering. For example,
      if a user clicks a given provider link in the knowledge panel often, that provider is more
      likely to be positioned higher in an ordering. There's no way to control the order.</p>

<h2 id="get-started">Get started</h2>

<p>To successfully implement Book actions, you must build your feed in accordance with the Book
      actions <a href="https://developers.google.com#structured-data-type-definitions">structured data type definitions</a>,
      but first review the following sections:</p>

<ul>
<li><a href="https://developers.google.com#guidelines">Guidelines</a></li>
<li><a href="https://developers.google.com#create-your-feed">Create your feed</a></li>
<li><a href="https://developers.google.com#test-your-feed-with-the-data-feed-validation-tool">Test your feed with the Data
        Feed validation tool</a></li>
<li><a href="https://developers.google.com#host-your-feed-file">Host your feed file</a></li>
<li><a href="https://developers.google.com#submit-your-feed-file-for-review">Submit your feed file for review</a></li>
<li><a href="https://developers.google.com#update-your-feed-as-needed">Update your feed as needed</a></li>
</ul>

<h2 id="guidelines">Guidelines</h2>

<p>To ensure that your books can be reliably surfaced in Search, it's important that you're
      familiar with some important details and key concepts. Further, your feed must meet some
      standardized format specifications.</p>

<p>To help you do that, follow the guidelines described here, in addition to the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a> and the
      <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>. The guidelines are as follows:</p>

<ul>
<li><a href="https://developers.google.com#works-and-editions">Works and editions</a></li>
<li><a href="https://developers.google.com#library-systems-and-library-members">Library systems and library members</a></li>
<li><a href="https://developers.google.com#isbn-and-other-supported-identifiers">ISBN and other supported identifiers</a></li>
<li><a href="https://developers.google.com#links">Links</a></li>
</ul>

<h3 id="works-and-editions">Works and editions</h3>

<p>Throughout this documentation, we use two distinct terms when we talk about a book:</p>

<ul>
<li><b>Work</b>: The abstract concept of a book. Specifically, metadata such as the title, author,
        and original language are attributes for a work.</li>
<li><b>Edition</b>: A concrete copy of the book. Specifically, metadata such as the
        year of publication, name of the edition, and International Standard Book Number (ISBN) are
        attributes for the edition.</li>
</ul>

<p>For example, <i>Charlotte's Web</i> is a <i>work</i>, but every single variety it comes in is
      an edition. In this case, the work <i>Charlotte's Web</i> might have a first edition, second
      edition, abridged edition, French translation edition, and so on.</p>

<p>This distinction is especially important in the feed where it might not be immediately
      obvious. There are two <a href="https://developers.google.com#book-entity"><code>Book</code> entities</a>:</p>

<ul>
<li><a href="https://developers.google.com#book-work"><code>Book</code> (<code>Work</code>)</a> is the "top level" <code>Book</code>
        entity:
        <ul>
<li><code>workExample</code> is a property of <code>Work</code> and specifies one and only
            one instance of a <code>Book</code> (<code>Edition</code>).</li>
<li>There must be at least one <code>workExample</code> for each <code>Work</code>.</li>
</ul>
</li>
<li><a href="https://developers.google.com#book-edition"><code>Book</code> (<code>Edition</code>)</a> is the "lower level" <code>Book</code>
        entity.</li>
</ul>

<p>It helps to remember that there can be multiple editions of a work. We recommend that you
      group these editions together as much as possible. This helps Google systems leverage all of
      the relevant information about a book and surface it in Search. If you must, you can break
      them into multiple work records, but each work record must have the following:</p>

<ul>
<li>A different <code>@id</code>.</li>
<li>At least one edition with an ISBN or other supported identifier.</li>
</ul>

<h3 id="library-systems-and-library-members">Library systems and library members</h3>

<aside><b>Note:</b> This section is relevant for providers who lend books.</aside>

<p>The <a href="https://developers.google.com#library-entity"><code>Library entity</code></a> is
      the "top level" <code>Library</code> entity type. It's an abstract construct, which consists
      of a <a href="https://developers.google.com#librarysystem"><code>LibrarySystem</code></a> entity and each "lower level"
      <a href="https://developers.google.com#library-member"><code>Library (member)</code></a> entity of that library system.</p>

<p>The <code>LibrarySystem</code> entity is an abstraction and represents a collaborative
      network of library <i>members</i>. For example, Austin Public Library can be specified as a
      <code>LibrarySystem</code> entity. The <a href="https://library.austintexas.gov/locations">Austin Public
      Library website</a> describes themself as a public library <i>system</i> that serves Austin,
      Texas. It consists of their 20 affiliated libraries, or library <i>members</i>.</p>

<p>Every <code>LibrarySystem</code> entity requires at least one <code>Library (member)</code>
      entity, even if in real life the library isn't part of any library system. In this scenario,
      for the purpose of Book action implementation, the library is the sole library
      <i>member</i> of its own library <i>system</i>. For the purpose of Book action
      implementation, unlike a library <i>system</i>, a library <i>member</i> isn't an abstraction
      and therefore has a physical address.</p>

<p>Conversely, every <code>Library (member)</code> entity must belong to at least one
      <code>LibrarySystem</code> entity.</p>

<h3 id="isbn-and-other-supported-identifiers">ISBN and other supported identifiers</h3>

<p>The ISBN is the main reconciliation signal when Google
      Search matches your feed data to Google's data. You must provide an ISBN or other supported
      identifier for all the books you wish to have surfaced in Search results. Without it, it's
      likely that your books can't be matched and therefore won't be served.</p>

<p>Google Search prefers ISBN-13, but you can alternatively provide the following:</p>

<ul>
<li>Online Computer Library Center (OCLC) Number</li>
<li>Library of Congress Control Number (LCCN)</li>
<li>JP e-code</li>
</ul>

<aside><b>Warning:</b> Google Search doesn't accept ISBN-10. For books that have
      only ISBN-10 information, use an ISBN conversion tool to convert to ISBN-13 before you send
      your feed to Google.</aside>

<aside>
<p><b>Note:</b> For books without an ISBN, you can still provide those books in the feed.
        They might not be surfaced to users in Google Search. However, the
        following practices might help facilitate a correct match:</p>
<ul>
<li>Group all of the <a href="https://developers.google.com#book-edition"><code>Edition</code></a> entities under the same
          <a href="https://developers.google.com#book-work">Work</a>, and ensure at least one of the editions has an ISBN, OCLC
          Number, LCCN, or JP e-code. Google Search may be able to leverage the available ISBN or other
          supported identifier from another edition.</li>
<li>Add third-party identifiers. Google Search currently supports two widely used library
          control numbers: OCLC Number or LCCN. If you have either of these, provide them.</li>
</ul>
</aside>

<h3 id="links">Links</h3>

<p>To make sure people have the best experience finding your books, links in your feed must
      adhere to the following guidelines:</p>

<ul>
<li>If you have duplicate pages for the same content, the link must be the
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical URL</a> that contains the book title and other book
        information.</li>
<li>After a user clicks a read action or borrow action link, the user must be sent to a page
        that directly supports the purchase or borrowing of the book. Specifically, don't point
        action links to pages with more links that must be clicked in order to purchase or borrow
        the content. For example, don't send people to a search results page or a product summary
        page.</li>
</ul>

<h2 id="create-your-feed">Create your feed</h2>

<aside><b>Note:</b> The use of this feature is limited to book providers that have
      <a href="https://docs.google.com/forms/d/e/1FAIpQLSd0mg2Yu6kNzBjkFSWQuiu61WIXo2kBmwFuwaA3JHiw7MfCdg/viewform">filled out the interest form</a>
      and have been onboarded.</aside>

<p>If your site sells books for users to buy, you must upload your
      <a href="https://developers.google.com#book-entity"><code>Book</code></a> feed. A Google support team will reach out to you
      with details about how and where to upload your feed.</p>

<p>If your site lends books for users to borrow, you must upload two separate feeds: your
      <a href="https://developers.google.com#book-entity"><code>Book</code></a> feed and your
      <a href="https://developers.google.com#library-entity"><code>Library</code></a> feed. A Google support team will reach out
      to you with details about how and where to upload your feed.</p>

<h3 id="adhere-to-feed-file-size-quantity-and-format-requirements">Adhere to feed file size,
      quantity, and format requirements</h3>

<p>The requirements are as follows:</p>

<ul>
<li>Feed file size requirements:
        <ul>
<li>An uncompressed feed file's size must be less than 1 GB.</li>
<li>A feed file that's to be compressed must be less than 1 GB. If your
            uncompressed feed file exceeds 1 GB, you must split the uncompressed feed file
            into multiple files.</li>
</ul>
</li>
<li>You can compress feed files. They must be formatted into a zip, gz, tar, tar.gz, JAR,
        ar, arj, cpio, or dump archive file.</li>
<li>If you have multiple feed files, you can upload them as is, or if you prefer, you can
        include them as part of a
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps">sitemap index file</a>.</li>
<li>Single feed files must have the <code>.json</code> filename extension.</li>
</ul>

<h3 id="adhere-to-feed-content-requirements">Adhere to feed content requirements</h3>

<p>Be especially aware of the following feed content requirements that you must adhere to:</p>

<ul>
<li>The feed mustn't contain stale entities. Stale entities are entities with
        <code>availabilityEnds</code> set to a date that has passed or entities that are no longer
        available on your site.</li>
<li>All deep links, such as <code>urlTemplate</code>, and all URLs, such as
        <code>url</code>, that you include in your feed must be production URLs. Don't use QA,
        development, or any other type of non-production URL.</li>
<li>All URLs, such as <code>url</code>, must be
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical</a>.</li>
<li>Each entity in your feed must specify the following properties:
        <ul>
<li>A unique ID: <code>@id</code></li>
<li>A unique URL: <code>url</code></li>
<li>A unique deep link: <code>urlTemplate</code></li>
</ul>
</li>
</ul>

<h2 id="test-your-feed-with-the-data-feed-validation-tool">Test your feed with the Data Feed
      validation tool</h2>

<p>We recommend the following troubleshooting steps for resolving common errors and warnings
      on the <a href="https://actions.google.com/tools/feed-validator/u/0/">Data Feed validation tool</a>:

    <ul>
<li>
<p>Make sure that you have the correct option selected in the <b>Validate on</b> field.
          Select <b>Books Action</b> for the <code>Book</code> entity.</p>
</li>
<li>Verify that the value of <code>@type</code> is spelled correctly.</li>
<li>Make sure that the value of <code>@context</code> is set properly. Set
        <code>"@context": "https://schema.org"</code> for both <code>ReadAction</code> and
        <code>BorrowAction</code>.</li>
</ul>
<h2 id="host-your-feed-file">Host your feed file</h2>
<p>When your feed file is ready, host it at a secure location. Google fetches the feed
      regularly to ensure that your content is up-to-date.</p>
<h3 id="host-methods">Host methods</h3>
<p>The following feed hosting methods are supported:</p>
<table>
<thead>
<tr>
<th><b>Hosting</b></th>
<th><b>Authentication Support</b></th>
</tr>
</thead>
<tbody>
<tr>
<td>Google Cloud Storage</td>
<td><i>Storage Object Viewer</i> permission</td>
</tr>
<tr>
<td>HTTPS</td>
<td>Username+Password or
            <a href="https://web.dev/articles/enable-https">HTTP client certificates</a></td>
</tr>
<tr>
<td>SFTP</td>
<td>Password, Key+Phrase, or both</td>
</tr>
<tr>
<td>AWS S3</td>
<td>Key ID+Access Key</td>
</tr>
</tbody>
</table>
<h2 id="submit-your-feed-file-for-review">Submit your feed file for review</h2>
<p>For your content to be available on Google Search, a Google support team reviews the
      quality of the deep links in your feed. We strongly recommend that you manually test some of
      the deep links to confirm whether they open the page where users can buy or borrow the
      books.</p>
<aside><b>Note:</b> The successful use of this feature, along with the
      <a href="https://docs.google.com/forms/d/e/1FAIpQLSd0mg2Yu6kNzBjkFSWQuiu61WIXo2kBmwFuwaA3JHiw7MfCdg/viewform">interest form</a> you must use to submit your feed,
        is limited to partners.</aside>
<p>To request a review of your feed, provide the following:</p>
<ul>
<li><b>Host location:</b> The URL of your feed file.</li>
<li><b>Host authentication, if applicable:</b> The authentication credentials to allow
        Google to get the feed file from your host location.</li>
</ul>
<h2 id="update-your-feed-as-needed">Update your feed as needed</h2>
<p>We recommend that you update your feed daily, but this ultimately depends on how often your
      catalog changes. Be aware of the following conditions and tips:</p>
<ul>
<li>Google Search doesn't support real-time updates.</li>
<li>Google Search fetches your feed once a day and typically indexes the content within two days.</li>
<li>If there's a foreseeable change in an edition's availability, use
        <code>availabilityStarts</code> and <code>availabilityEnds</code>
        to set the exact dates. If the entity is no longer available, remove the entity completely</li>
</ul>
<h2 id="structured-data-type-definitions">Structured data type definitions</h2>
<p>You must include the required properties listed here for your content to be eligible for
      display in structured search results. You can also include the recommended properties to add
      more information about your content, which can provide a better user experience.</p>
<h3 id="datafeed-entity">DataFeed entity</h3>
<p>Every schema.org data feed file delivered to Google must contain one single entity of
      <a href="https://schema.org/DataFeed"><code>DataFeed</code></a> at the root level. All
      <a href="https://developers.google.com#book-entity"><code>Book</code></a> and
      <a href="https://developers.google.com#library-entity"><code>Library</code></a> entities must be listed under the
      <code>dataFeedElement</code> field of the <code>DataFeed</code> entity.</p>
<p>The Google-supported properties are the following:</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@context</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>https://schema.org</code>.</p>
</td>
</tr>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>DataFeed</code>.</p>
</td>
</tr>
<tr>
<td><code>dataFeedElement</code></td>
<td>
<p><a href="https://schema.org/Book"><code>Book</code></a> or
              <a href="https://schema.org/LibrarySystem"><code>LibrarySystem</code></a></p>
<p>Set to either a single
              <a href="https://schema.org/Book"><code>Book</code></a> entity or
              <a href="https://schema.org/LibrarySystem"><code>LibrarySystem</code></a>
              entity. Otherwise, set to an array of either only <code>Book</code> entities or
              <code>LibrarySystem</code> entities. Don't set this to an array that includes both
              <code>Book</code> entities and <code>LibrarySystem</code> entities.</p>
<p>Example use in a <code>Book</code> feed:</p>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "DataFeed",
  "dataFeedElement": [
    {
      "@context": "https://schema.org",
      "@type": "Book",
      "@id": "https://example.com/work/the_catcher_in_the_rye",
      "url": "https://example.com/work/the_catcher_in_the_rye",
      "name": "The Catcher in the Rye",
      "author": {
        "@type": "Person",
        "name": "J.D. Salinger"
      },
      "sameAs": "https://en.wikipedia.org/wiki/The_Catcher_in_the_Rye",
      "workExample": [
        {
          "@type": "Book",
          "@id": "https://example.com/edition/the_catcher_in_the_rye_paperback",
          "isbn": "9787543321724",
          "bookEdition": "Mass Market Paperback",
          "bookFormat": "https://schema.org/Paperback",
          "inLanguage": "en",
          ...
        },
        ...
      ]
   }
  ],
  "dateModified": "2018-09-10T13:58:26.892Z"
}</pre></devsite-code>
<p>Example use in a <code>LibrarySystem</code> feed:</p>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "DataFeed",
  "dataFeedElement": [
    {
      "@context": "https://schema.org",
      "@type": "LibrarySystem",
      "@id": "https://example.com/library-systems/100",
      "name": "Santa Clara County Library District",
      "additionalProperty": [
        {
          "@type": "PropertyValue",
          "name": "librarytype",
          "value": "public"
        }
      ],
      ...
    },
    ...
  ],
  "dateModified": "2018-09-10T13:58:26.892Z"
}</pre></devsite-code>
<aside>
<p><b>Warning:</b> As described in
                <a href="https://developers.google.com#create-your-feed">Create your feed</a>, if you have both a
                <a href="https://developers.google.com#book-entity"><code>Book</code></a> feed and a <a href="https://developers.google.com#library-entity"><code>Library</code></a>
                feed, they must be two separate feeds files. Therefore, for any given
                <code>DataFeed</code> entity, you can set its <code>dataFeedElement</code> property
                according to one and only one of the following conditions:</p>
<ul>
<li>Set <code>dataFeedElement</code> to either a single <code>Book</code> entity or
                  an array of <code>Book</code> entities.</li>
<li>Set <code>dataFeedElement</code> to either a single <code>LibrarySystem</code>
                  entity or an array of <code>LibrarySystem</code> entities.</li>
</ul>
</aside>
</td>
<tr>
<td><code>dateModified</code></td>
<td>
<p><a href="https://schema.org/DateTime"><code>DateTime</code></a></p>
<p>The date and time of the last update of the feed in the
              <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a> format.</p>
</td>
</tr>
</tr></tbody>
</table>
<h3 id="book-entity"><code>Book</code> entity</h3>
<p>While the full definition of <code>Book</code> is available at
      <a href="https://schema.org/Book">schema.org/Book</a>, you
      only need to consider the following properties. You must define the required properties for
      every book you choose to include in your feed. You can also define recommended properties to
      add more information about your content, which can provide a better user experience.</p>
<h4 id="book-work"><code>Book</code> (<code>Work</code>)</h4>
<p>This <code>Book</code> entity is the top level entity type. It represents a <i>work</i>.</p>
<aside><b>Key Point:</b> Read the
      <a href="https://developers.google.com#works-and-editions">Works and editions</a> guidelines to understand the difference
      between the two <code>Book</code> entities in your implementation.</aside>
<p>The Google-supported properties are the following:</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@context</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>https://schema.org</code>.</p>
</td>
</tr>
<tr>
<td><code>@id</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>A globally unique ID for the book in URL format. It must be unique to your
              organization. The ID must be stable and not change over time. URL format is suggested
              though not required. It doesn't have to be a working link. The domain used for the
              <code>@id</code> value must be owned by your organization.</p>
</td>
</tr>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>Book</code>.</p>
</td>
</tr>
<tr>
<td><code>author</code></td>
<td>
<p><a href="https://schema.org/Person"><code>Person</code></a> or
              <a href="https://schema.org/Organization"><code>Organization</code></a></p>
<p>The author(s) of the book.</p>
<aside><p><b>Note:</b> If the book doesn't have an author, but rather, one or more
              <i>contributors</i>, include these other contributors as defined in
              <a href="https://schema.org/Book">schema.org/Book</a>.
              For example, a book might have no known or recorded author, but might instead have a
              number of editors.</p>
<p>Conversely, if a book's author is an organization, define the author accordinly as
              defined in
              <a href="https://schema.org/Organization">schema.org/Organization</a>.
              For example, the author for a book titled "Fundamentals of fire fighting skills" might
              be the organization
              <code>National Fire Protection Association</code>.</p></aside>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The title of the book.</p>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The URL on your website where the book is introduced or described. This link helps
              accurately reconcile the content in your feed with the content in Google's
              databases. It can be the same as <code>workExample.target.urlTemplate</code>.</p>
<p>For the actual landing page, Google Search uses the URL provided in
              <code>workExample.target.urlTemplate</code>.</p>
</td>
</tr>
<tr>
<td><code>workExample</code></td>
<td>
<p><a href="https://schema.org/Book"><code>Book</code></a> <code>(Edition)</code></p>
<p>The edition(s) of the work.</p>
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
<td><code>sameAs</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The URL of a reference page that identifies the work. For example, a Wikipedia,
              Wikidata, VIAF, or Library of Congress page for the book.</p>
</td>
</tr>
</tbody>
</table>
<h4 id="book-edition"><code>Book</code> (<code>Edition</code>)</h4>
<p>The <code>workExample</code> property uses this <code>Book</code> entity. It represents an
      <i>edition</i> of a <i>work</i>.</p>
<aside><b>Key Point:</b> Read the
      <a href="https://developers.google.com#works-and-editions">Works and editions</a> guidelines to understand the difference
      between the two <code>Book</code> entities in your implementation.</aside>
<p>The Google-supported properties are the following:</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@id</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>A globally unique ID for the book in URL format. It must be unique to your
              organization. The ID must be stable and not change over time. URL format is suggested
              though not required. It doesn't have to be a working link. The domain used for the
              <code>@id</code> value must be owned by your organization.</p>
</td>
</tr>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>Book</code>.</p>
</td>
</tr>
<tr>
<td><code>bookFormat</code></td>
<td>
<p><a href="https://schema.org/Enumeration"><code>Enum</code></a></p>
<p>The format of the edition. The value of this must be one of the
              following:</p>
<ul>
<li><code>https://schema.org/AudiobookFormat</code></li>
<li><code>https://schema.org/EBook</code></li>
<li><code>https://schema.org/Hardcover</code></li>
<li><code>https://schema.org/Paperback</code></li>
</ul>
</td>
</tr>
<tr>
<td><code>inLanguage</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The main language of the content in the edition. Use one of the two-letter codes
              from the <a href="https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes">list
              of ISO 639-1 alpha-2 codes</a>.</p>
</td>
</tr>
<tr>
<td><code>isbn</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The ISBN-13 of the edition. If you have ISBN-10, convert it into ISBN-13.</p>
</td>
</tr>
<tr>
<td><code>potentialAction</code></td>
<td>
<p><a href="https://schema.org/ReadAction"><code>ReadAction</code></a> or <a href="https://schema.org/BorrowAction"><code>BorrowAction</code></a></p>
<p>The action to be triggered for users to purchase or download the book. For more
              details, refer to <a href="https://developers.google.com#readaction-potentialaction"><code>ReadAction</code></a> or
              <a href="https://developers.google.com#borrowaction-potentialaction"><code>BorrowAction</code></a>.</p>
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
<td><code>author</code></td>
<td>
<p><a href="https://schema.org/Person"><code>Person</code></a> or
              <a href="https://schema.org/Organization"><code>Organization</code></a></p>
<p>The author(s) of the edition.</p>
<aside><p><b>Note:</b> Only use this when the author of the edition is different from
              the work author information.</p>
<p>If the edition doesn't have an author, but rather, one or more
              <i>contributors</i>, include these other contributors as defined in
              <a href="https://schema.org/Book">schema.org/Book</a>.
              For example, an edition might have no known or recorded author, but might instead have
                a number of editors.</p>
<p>Conversely, if an edition's author is an organization, define the author as defined
              in
              <a href="https://schema.org/Organization">schema.org/Organization</a>.
              For example,
              <i>Publication manual of the American Psychological Association, 6th edition</i>'s
              author might be the organization
              <code>American Psychological Association</code>.</p></aside>
</td>
</tr>
<tr>
<td><code>bookEdition</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The edition information of the book. For example, <code>2nd Edition</code>.</p>
</td>
</tr>
<tr>
<td><code>datePublished</code></td>
<td>
<p><a href="https://schema.org/Date"><code>Date</code></a></p>
<p>The date of publication of the edition in <var>YYYY-MM-DD</var> or <var>YYYY</var>
              format. This can be either a specific date or only a specific year.</p>
</td>
</tr>
<tr>
<td><code>identifier</code></td>
<td>
<p><a href="https://schema.org/PropertyValue"><code>PropertyValue</code></a></p>
<p>The external or other ID that unambiguously identifies this edition. Multiple
              identifiers are allowed. For more details, refer to
              <a href="https://developers.google.com#propertyvalue-identifier"><code>PropertyValue</code> (<code>identifier</code>)</a>.</p>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The title of the edition. Only use this when the title of the edition is different
              from the title of the work.</p>
</td>
</tr>
<tr>
<td><code>sameAs</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The URL of a reference web page that unambiguously indicates the edition. For
              example, a Wikipedia page for this specific edition. Don't reuse the
              <code>sameAs</code> of the <code>Work</code>.</p>
</td>
</tr>
<tr>
<td><code>url</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The URL on your website where the edition is introduced or described. It can be the
              same as <code>workExample.target.urlTemplate</code>.</p>
</td>
</tr>
</tbody>
</table>
<p>Example <code>Book</code> (<code>Edition</code>):</p>
<devsite-code><pre>"workExample":
        {
          "@type": "Book",
          "@id": "https://example.com/book/100",
          "inLanguage": "en",
          "isbn": "9787543321724",
          "bookEdition": "20 Anniversary Edition",
          "datePublished": "2000-02-26",
          "bookFormat": "https://schema.org/Hardcover",
          "potentialAction": {...}
        }</pre></devsite-code>
<p>Example <code>Book</code> (<code>Edition</code>) with multiple <code>workExample</code> properties:</p>
<devsite-code><pre>"workExample": [
        {
          "@type": "Book",
          "@id": "https://example.com/book/200",
          "inLanguage": "zh",
          "isbn": "9787543321721",
          "bookEdition": "2nd Edition",
          "bookFormat": "https://schema.org/Hardcover",
          "potentialAction": {...}
        },
        {
          "@type": "Book",
          "@id": "https://example.com/book/300",
          "inLanguage": "zh",
          "isbn": "9787543321722",
          "bookEdition": "1st Edition",
          "bookFormat": "https://schema.org/EBook",
          "potentialAction": {...}
      }
 ]</pre></devsite-code>
<h3 id="person-or-organization-author"><code>Person</code> or <code>Organization</code> (<code>author</code>)</h3>
<p>The <code>author</code> property of the book uses the
      <code>Person</code> or <code>Organization</code> entity.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>Person</code> or <code>Organization</code>.</p>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The name of the person or organization.</p>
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
<td><code>sameAs</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The URL of a reference web page that unambiguously indicates the person or
              organization's identity. For example, a Wikipedia page for the person or organization.</p>
</td>
</tr>
</tbody>
</table>
<p>Example <code>author</code>:</p>
<devsite-code><pre>"author": {
  "@type": "Person",
  "name": "William Shakespeare"
}</pre></devsite-code>
<p>Example with multiple <code>author</code> properties:</p>
<devsite-code><pre>"author": [
  {
    "@type": "Person",
    "name": "William Shakespeare"
  },
  {
    "@type": "Person",
    "name": "Victor Hugo",
    "sameAs": "https://en.wikipedia.org/wiki/Victor_Hugo"
  }
]</pre></devsite-code>
<h3 id="propertyvalue-identifier">PropertyValue (identifier)</h3>
<p>The <code>identifier</code> property of the <code>Edition</code> uses the <code>PropertyValue</code>
      entity.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>PropertyValue</code>.</p>
</td>
</tr>
<tr>
<td><code>propertyID</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The type of ID. As described in
              <a href="https://developers.google.com#isbn-and-other-supported-identifiers">ISBN and other supported
                identifiers</a>, it must be either of the following:</p>
<ul>
<li><code>OCLC_NUMBER</code></li>
<li><code>LCCN</code></li>
<li><code>JP_E-CODE</code></li>
</ul>
</td>
</tr>
<tr>
<td><code>value</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The ID value. The external ID that unambiguously identifies this edition. Remove all
              non-numeric prefixes of the external ID.</p>
</td>
</tr>
</tbody>
</table>
<p>Example <code>identifier</code>:</p>
<devsite-code><pre>    "identifier": {
      "@type": "PropertyValue",
      "propertyID": "OCLC_NUMBER",
      "value":  "110123456"
    }</pre></devsite-code>
<p>Example with multiple <code>identifier</code> properties:</p>
<devsite-code><pre>    "identifier": [
    {
      "@type": "PropertyValue",
      "propertyID": "OCLC_NUMBER",
      "value":  "110123456"
    },
    {
      "@type": "PropertyValue",
      "propertyID": "LCCN",
      "value":  "220123456"
    },{
      "@type": "PropertyValue",
      "propertyID": "JP_E-CODE",
      "value":  "12345678901234567890"
    }]</pre></devsite-code>
<h3 id="example-readaction-book-feed-json-file">Example <code>ReadAction</code> <code>Book</code> feed JSON file</h3>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "DataFeed",
  "dataFeedElement": [
    {
      "@context": "https://schema.org",
      "@type": "Book",
      "@id": "https://example.com/work/the_catcher_in_the_rye",
      "url": "https://example.com/work/the_catcher_in_the_rye",
      "name": "The Catcher in the Rye",
      "author": {
        "@type": "Person",
        "name": "J.D. Salinger"
      },
      "sameAs": "https://en.wikipedia.org/wiki/The_Catcher_in_the_Rye",
      "workExample": [
        {
          "@type": "Book",
          "@id": "https://example.com/edition/the_catcher_in_the_rye_paperback",
          "isbn": "9787543321724",
          "bookEdition": "Mass Market Paperback",
          "bookFormat": "https://schema.org/Paperback",
          "inLanguage": "en",
          "url": "https://example.com/edition/the_catcher_in_the_rye_paperback",
          "datePublished": "1991-05-01",
          "identifier": {
            "@type": "PropertyValue",
            "propertyID": "OCLC_NUMBER",
            "value": "1057320822"
          },
          "potentialAction": {
            "@type": "ReadAction",
            "target": {
              "@type": "EntryPoint",
              "urlTemplate": "https://example.com/store/9787543321724",
              "actionPlatform": [
                "https://schema.org/DesktopWebPlatform",
                "https://schema.org/AndroidPlatform",
                "https://schema.org/IOSPlatform"
              ]
            },
            "expectsAcceptanceOf": {
              "@type": "Offer",
              "category": "purchase",
              "price": 6.99,
              "priceCurrency": "USD",
              "availabilityStarts": "2020-01-01T11:0:00-04:00",
              "availabilityEnds": "2050-06-30T23:59:00-04:00",
              "eligibleRegion": {
                "@type": "Country",
                "name": "US"
              }
            }
          }
        },
        {
          "@type": "Book",
          "@id": "https://example.com/edition/the_catcher_in_the_rye_hardcover",
          "isbn": "9780316769532",
          "bookEdition": "Hardcover",
          "bookFormat": "https://schema.org/Hardcover",
          "inLanguage": "en",
          "url": "https://example.com/edition/the_catcher_in_the_rye_hardcover",
          "datePublished": "1951-07-16",
          "potentialAction": {
            "@type": "ReadAction",
            "target": {
              "@type": "EntryPoint",
              "urlTemplate": "https://example.com/store/9780316769532",
              "actionPlatform": [
                "https://schema.org/DesktopWebPlatform",
                "https://schema.org/AndroidPlatform",
                "https://schema.org/IOSPlatform"
              ]
            },
            "expectsAcceptanceOf": [
              {
                "@type": "Offer",
                "category": "nologinrequired",
                "availabilityStarts": "2020-01-01T11:0:00-04:00",
                "availabilityEnds": "2050-06-30T23:59:00-04:00",
                "eligibleRegion": [
                  {
                    "@type": "Country",
                    "name": "US"
                  },
                  {
                    "@type": "Country",
                    "name": "GB"
                  }
                ]
              },
              {
                "@type": "Offer",
                "category": "Subscription",
                "availabilityStarts": "2020-01-01T11:0:00-04:00",
                "availabilityEnds": "2050-06-30T23:59:00-04:00",
                "eligibleRegion": {
                  "@type": "Country",
                  "name": "IN"
                }
              }
            ]
          }
        }
      ]
    }
  ],
  "dateModified": "2018-09-10T13:58:26.892Z"
}</pre></devsite-code>
<h3 id="example-borrowaction-book-feed-json-file">Example <code>BorrowAction</code> <code>Book</code> feed JSON file</h3>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "DataFeed",
  "dataFeedElement": [
    {
      "@context": "https://schema.org",
      "@type": "Book",
      "@id": "https://example.com/work/the_catcher_in_the_rye",
      "url": "https://example.com/work/the_catcher_in_the_rye",
      "name": "The Catcher in the Rye",
      "author": {
        "@type": "Person",
        "name": "J.D. Salinger"
      },
      "sameAs": "https://en.wikipedia.org/wiki/The_Catcher_in_the_Rye",
      "workExample": [
        {
          "@type": "Book",
          "@id": "https://example.com/edition/the_catcher_in_the_rye_paperback",
          "isbn": "9787543321724",
          "bookEdition": "Mass Market Paperback",
          "bookFormat": "https://schema.org/Paperback",
          "inLanguage": "en",
          "url": "https://example.com/edition/the_catcher_in_the_rye_paperback",
          "datePublished": "1991-05-01",
          "identifier": {
            "@type": "PropertyValue",
            "propertyID": "OCLC_NUMBER",
            "value": "1057320822"
          },
          "potentialAction": {
            "@type": "BorrowAction",
            "lender": {
              "@type": "LibrarySystem",
              "@id": "https://example.com/librarySystem/100"
            },
            "target": {
              "@type": "EntryPoint",
              "urlTemplate": "https://example.com/borrowpurchase?bookId=170",
              "actionPlatform": [
                "https://schema.org/DesktopWebPlatform",
                "https://schema.org/AndroidPlatform",
                "https://schema.org/IOSPlatform"
              ]
            }
          }
        },
        {
          "@type": "Book",
          "@id": "https://example.com/edition/the_catcher_in_the_rye_hardcover",
          "isbn": "9780316769532",
          "bookEdition": "Hardcover",
          "bookFormat": "https://schema.org/Hardcover",
          "inLanguage": "en",
          "url": "https://example.com/edition/the_catcher_in_the_rye_hardcover",
          "datePublished": "1951-07-16",
          "potentialAction": {
            "@type": "BorrowAction",
            "lender": {
              "@type": "LibrarySystem",
              "@id": "https://example.com/librarySystem/100"
            },
            "target": [
              {
                "@type": "EntryPoint",
                "urlTemplate": "https://example.com/borrowpurchase?bookId=170",
                "actionPlatform": [
                  "https://schema.org/DesktopWebPlatform"
                ]
              },
              {
                "@type": "EntryPoint",
                "urlTemplate": "https://example.com/mobile/borrowpurchase?bookId=170",
                "actionPlatform": [
                  "https://schema.org/AndroidPlatform",
                  "https://schema.org/IOSPlatform"
                ]
              }
            ]
          }
        }
      ]
    }
  ],
  "dateModified": "2018-09-10T13:58:26.892Z"
}</pre></devsite-code>
<h3 id="readaction-potentialaction"><code>ReadAction</code> (<code>potentialAction</code>)</h3>
<p>The <code>potentialAction</code> property uses the <code>ReadAction</code> entity.
      <code>ReadAction</code> defines your deep links to access the book, the retailer that stocks
      the book, and the criteria that the users must meet. Criteria might include membership status,
      login status, location, or anything else required to access the book.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>ReadAction</code>.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf</code></td>
<td>
<p><a href="https://schema.org/Offer"><code>Offer</code></a></p>
<p>The definition of user requirements to access this entity. If multiple
              <code>Offer</code> properties are present, a user matching <i>any</i> of the
              <code>Offer</code> criteria might be able to access the content.</p>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>Offer</code>.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.category</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The type of <code>Offer</code>. This must be one of the following values:</p>
<ul>
<li><code>nologinrequired</code>: The action is available to the user with no purchase
                or login to access content.</li>
<li><code>free</code>: The action is available with no purchase or paid subscription
                required of the user. The action does, however, require a user to log in.</li>
<li><code>subscription</code>: The book is included with a paid subscription to your
                service.</li>
<li><code>purchase</code>: The book is accessible through a purchase.</li>
<li><code>rental</code>: The book is accessible for a finite amount of time after the
                purchase.</li>
</ul>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.eligibleRegion</code></td>
<td>
<p><a href="https://schema.org/Country"><code>Country</code></a></p>
<p>The country that's eligible for this <code>Offer</code>. This can be used to control
              the country and region where this content is or isn't available.</p>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.eligibleRegion.@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>Country</code>.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.eligibleRegion.name</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2">ISO 3166-1 alpha-2</a> country code.</p>
</td>
</tr>
<tr>
<td><code>target</code></td>
<td>
<p><a href="https://schema.org/EntryPoint"><code>EntryPoint</code></a></p>
<p>The specifications of your deep link, which includes the supported platform
              information. There can be multiple <code>EntryPoint</code> properties to define
              different deep links for different platform sets.</p>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>target.@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>EntryPoint</code>.</p>
</td>
</tr>
<tr>
<td><code>target.actionPlatform</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The platform(s) that this deep link is valid for. Use one of the following
              values:</p>
<ul>
<li><code>https://schema.org/DesktopWebPlatform</code></li>
<li><code>https://schema.org/AndroidPlatform</code></li>
<li><code>https://schema.org/IOSPlatform</code></li>
</ul>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>target.urlTemplate</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The link that takes users directly to the content of your book's landing page.</p>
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
<td><code>expectsAcceptanceOf.availabilityEnds</code></td>
<td>
<p><a href="https://schema.org/DateTime"><code>DateTime</code></a></p>
<p>The end time of the availability window. This can be used to control the exact time
              when this book must no longer be exposed to users.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.availabilityStarts</code></td>
<td>
<p><a href="https://schema.org/DateTime"><code>DateTime</code></a></p>
<p>The start time of the availability window. This can be used to control the exact
              time when this book can be exposed to users.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.price</code></td>
<td>
<p><a href="https://schema.org/Number"><code>Number</code></a></p>
<p>The purchase price of the book. This is required when the <code>Offer</code>
              property's <code>category</code> is set to <code>purchase</code> or
              <code>rental</code>.</p>
</td>
</tr>
<tr>
<td><code>expectsAcceptanceOf.priceCurrency</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The currency of the price in three-letter
              <a href="https://en.wikipedia.org/wiki/ISO_4217">ISO
                4217</a> format.</p>
</td>
</tr>
</tbody>
</table>
<p>Example <code>ReadAction</code>:</p>
<devsite-code><pre>"potentialAction": {
  "@type": "ReadAction",
  "target": {
    "@type": "EntryPoint",
    "urlTemplate": "https://example.com/purchase?bookId=170",
    "actionPlatform": [
      "https://schema.org/DesktopWebPlatform",
      "https://schema.org/AndroidPlatform",
      "https://schema.org/IOSPlatform"
    ]
  },
  "expectsAcceptanceOf": {
    "@type": "Offer",
    "category": "purchase",
    "price": 9.99,
    "priceCurrency": "USD",
    "availabilityStarts": "2018-04-01T11:01:00-04:00",
    "availabilityEnds": "2018-06-30T23:59:00-04:00",
    "eligibleRegion": {
      "@type": "Country",
      "name": "US"
    }
  }
}</pre></devsite-code>
<p>Example <code>ReadAction</code> with multiple <code>EntryPoint</code> properties:</p>
<devsite-code><pre>"potentialAction": {
  "@type": "ReadAction",
  "target": [
    {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/purchase?bookId=170",
      "actionPlatform": [
        "https://schema.org/DesktopWebPlatform"
      ]
    },
    {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/mobile/purchase?bookId=170",
      "actionPlatform": [
        "https://schema.org/AndroidPlatform",
        "https://schema.org/IOSPlatform"
      ]
    }
  ],
  "expectsAcceptanceOf": [
    {
      "@type": "Offer",
      "category": "noLoginRequired",
      "availabilityStarts": "2018-04-01T11:01:00-04:00",
      "availabilityEnds": "2018-06-30T23:59:00-04:00",
      "eligibleRegion": [
        {
          "@type": "Country",
          "name": "US"
        },
        {
          "@type": "Country",
          "name": "GB"
        }
      ]
    },
    {
      "@type": "Offer",
      "category": "Subscription",
      "availabilityStarts": "2018-04-01T11:01:00-04:00",
      "availabilityEnds": "2018-06-30T23:59:00-04:00",
      "eligibleRegion": {
        "@type": "Country",
        "name": "IN"
      }
    }
  ]
}</pre></devsite-code>
<h3 id="borrowaction-potentialaction"><code>BorrowAction</code> (<code>potentialAction</code>)</h3>
<p>The <code>potentialAction</code> property uses the <code>BorrowAction</code> entity.
      <code>BorrowAction</code> defines your deep links to access the book, the library that stocks
      the book, and the criteria that the users must meet. Criteria might include membership status,
      login status, location, or anything else required to access the book.</p>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>BorrowAction</code>.</p>
</td>
</tr>
<tr>
<td><code>lender</code></td>
<td>
<p><a href="https://schema.org/LibrarySystem"><code>LibrarySystem</code></a></p>
<p>The library system that provides access to this edition.</p>
</td>
</tr>
<tr>
<td><code>lender.@id</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The ID references of the <code>LibrarySystem</code>, which must be fully described
              separately in the library feed.</p>
</td>
</tr>
<tr>
<td><code>lender.@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>LibrarySystem</code>.</p>
</td>
</tr>
<tr>
<td><code>target</code></td>
<td>
<p><a href="https://schema.org/EntryPoint"><code>EntryPoint</code></a></p>
<p>The specifications of your deep link, which includes the supported platform
              information. To define deep links for different platform sets, specify an
              <code>EntryPoint</code> array.</p>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>target.@type</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>Set to <code>EntryPoint</code>.</p>
</td>
</tr>
<tr>
<td><code>target.actionPlatform</code></td>
<td>
<p><a href="https://schema.org/Text"><code>Text</code></a></p>
<p>The platform(s) that this deep link is valid for. Use one of the following
              values:</p>
<ul>
<li><code>https://schema.org/DesktopWebPlatform</code></li>
<li><code>https://schema.org/AndroidPlatform</code></li>
<li><code>https://schema.org/IOSPlatform</code></li>
</ul>
<p>This property can be repeated.</p>
</td>
</tr>
<tr>
<td><code>target.urlTemplate</code></td>
<td>
<p><a href="https://schema.org/URL"><code>URL</code></a></p>
<p>The link that takes users directly to the content of your book's landing page.</p>
</td>
</tr>
</tbody>
</table>
<p>Example <code>BorrowAction</code>:</p>
<devsite-code><pre>"potentialAction": {
  "@type": "BorrowAction",
  "lender": {
    "@type": "LibrarySystem",
    "@id": "https://example.com/librarySystem/100"
  },
  "target": {
    "@type": "EntryPoint",
    "urlTemplate": "https://example.com/borrow?bookId=170",
    "actionPlatform": [
      "https://schema.org/DesktopWebPlatform",
      "https://schema.org/AndroidPlatform",
      "https://schema.org/IOSPlatform"
    ]
  }
}</pre></devsite-code>
<p>Example <code>BorrowAction</code> with multiple <code>EntryPoint</code> properties:</p>
<devsite-code><pre>"potentialAction": {
  "@type": "BorrowAction",
  "lender": {
    "@type": "LibrarySystem",
    "@id": "https://example.com/librarySystem/100"
  },
  "target": [
    {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/borrow?bookId=170",
      "actionPlatform": [
        "https://schema.org/DesktopWebPlatform"
      ]
    },
    {
      "@type": "EntryPoint",
`      "urlTemplate": "https://example.com/mobile/borrow?bookId=170",
      "actionPlatform": [
        "https://schema.org/AndroidPlatform",
        "https://schema.org/IOSPlatform"
      ]
    }
  ]
}</pre></devsite-code>
<h3 id="library-entity"><code>Library</code> entity</h3>
<p>While the full definition of <code>Library</code> is available at
      <a href="https://schema.org/Library">schema.org/Library</a>,
      you only need to consider the following properties. You must define the
      required properties for every library you choose to include in your feed.
      You can also define recommended properties to add more information about
      your content, which can provide a better user experience.</p>
<p>This <code>Library</code> entity is the top level <code>Library</code>
      entity type. It's an abstract construct, which consists of a
      <code>LibrarySystem</code> entity and each lower level
      <code>Library (member)</code> entity of that
      <code>LibrarySystem</code>.</p>
<p>The <code>Library</code> feed is distinct from the <code>Book</code> feed. Therefore, any <code>Library</code>
      feed you might implement must be entirely separate from your <code>Book</code> feed.
      For more information, refer to
      <a href="https://developers.google.com#create-your-feed">Create your feed</a>.</p>
<aside><b>Key Point:</b> Read the
      <a href="https://developers.google.com#library-systems-and-library-members">Library systems and library members</a>
      guidelines to understand the difference between the top level
      <code>Library</code> entity, the <code>LibrarySystem</code> entity, and
      the lower level <code>Library</code> entity in your
      implementation.</aside>
<h4 id="librarysystem">LibrarySystem</h4>
<p>The <code>LibrarySystem</code> entity represents a collaborative network
      of library <i>members</i>.</p>
<aside><b>Key Point:</b> Read the
      <a href="https://developers.google.com#library-systems-and-library-members">Library systems and library members</a>
      guidelines to understand the difference between the top level
      <code>Library</code> entity, the <code>LibrarySystem</code> entity, and
      the lower level <code>Library</code> entity in your
      implementation.</aside>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>@context</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>https://schema.org</code>.</p>
</td>
</tr>
<tr>
<td>
<code>@id</code>
</td>
<td>
<code><a href="https://schema.org/URL">URL</a></code>
<p>A globally unique ID for the library system in URL
            format. The ID must be stable and not change over time. It's treated
            as an opaque string and doesn't need to be a working link. The
            domain used for the <code>@id</code> value must be owned by your
            organization.</p>
</td>
</tr>
<tr>
<td>
<code>@type</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>LibrarySystem</code>.</p>
</td>
</tr>
<tr>
<td>
<code>additionalProperty</code>
</td>
<td>
<code><a href="https://schema.org/PropertyValue">PropertyValue</a></code>
<p>The additional property used to indicate the type of
          the library.</p>
</td>
</tr>
<tr>
<td>
<code>additionalProperty.@type</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>PropertyValue</code>.</p>
</td>
</tr>
<tr>
<td>
<code>additionalProperty.name</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>librarytype</code>.</p>
</td>
</tr>
<tr>
<td>
<code>additionalProperty.value</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The type of the library. Use one of the following
          values:</p>
<ul>
<li><code>public</code></li>
<li><code>academic</code></li>
<li><code>corporate</code></li>
<li><code>government</code></li>
<li><code>school</code></li>
<li><code>special</code></li>
</ul>
</td>
</tr>
<tr>
<td>
<code>member</code>
</td>
<td>
<code><a href="https://schema.org/Library">Library</a></code>
<p>The member(s) of the library system.</p>
</td>
</tr>
<tr>
<td>
<code>name</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The name of the library system. For example,
            <code>The Southwestern League of Libraries</code>.</p>
</td>
</tr>
<tr>
<td>
<code>url</code>
</td>
<td>
<code><a href="https://schema.org/URL">URL</a></code>
<p>The URL where the library system is introduced or
            described. Google Search uses this link to reconcile the content in
            your feed with the content in Google's databases. For the actual
            landing page, Google Search uses the URL provided in
            <code>workExample.target.urlTemplate</code>.</p>
</td>
</tr>
</tbody>
</table>
<h4 id="library-member"><code>Library</code> (<code>member</code>)</h4>
<p>The <code>member</code> property of the <code>LibrarySystem</code> entity
    uses the <code>Library (member)</code> entity.
    <code>Library (member)</code> represents a single library <i>member</i>
    of a given library <i>system</i>.</p>
<aside><b>Key Point:</b> Read the
    <a href="https://developers.google.com#library-systems-and-library-members">Library systems and library members</a>
    guidelines to understand the difference between the top level
    <code>Library</code> entity, the <code>LibrarySystem</code> entity, and
    the lower level <code>Library</code> entity in your
    implementation.</aside>
<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>@id</code>
</td>
<td>
<code><a href="https://schema.org/URL">URL</a></code>
<p>A globally unique ID for the library branch in URL
            format. The ID must be stable and not change over time. It's treated
            as an opaque string and doesn't need to be a working link. The
            domain used for the <code>@id</code> value must be owned by your
            organization.</p>
</td>
</tr>
<tr>
<td>
<code>@type</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>Library</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location</code>
</td>
<td>
<code><a href="https://schema.org/PostalAddress">PostalAddress</a></code>
<p>The street address of the library branch. Not all
          properties apply to every country. You must include as many as apply
          to the addresses of your libraries.</p>
<p>Example United States <code>location</code>:</p>
<devsite-code><pre>{
  "@type": "Library",
  "@id": "https://example.com/library-branches/1001",
  "name": "Campbell Library",
  "location": {
    "@type": "PostalAddress",
    "streetAddress": "77 Harrison Ave",
    "addressLocality": "Campbell",
    "addressRegion": "CA",
    "postalCode": "95008",
    "addressCountry": "US"
  }
}</pre></devsite-code>
<p>Example Japan <code>location</code>:</p>
<devsite-code><pre>{
  "@type": "Library",
  "@id": "https://example.com/library-branches/1003",
  "name": "Tokyo Metropolitan Central Library",
  "location": {
    "@type": "PostalAddress",
    "streetAddress": "７-13-5 Minamiazabu, Minato City",
    "addressLocality": "Tokyo",
    "postalCode": "106-0047",
    "addressCountry": "JP"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>location.@type</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Set to <code>PostalAddress</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location.addressCountry</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The country code in
            <a href="https://en.wikipedia.org/wiki/ISO_3166-1">ISO 3166-1</a>
            format. For example, <code>US</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location.addressLocality</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The locality. For example,
            <code>Mountain View</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location.addressRegion</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The region. For example, <code>CA</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location.postalCode</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The postal code. For example,
            <code>94043</code>.</p>
</td>
</tr>
<tr>
<td>
<code>location.streetAddress</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The street address. For example,
            <code>1600 Amphitheatre Pkwy</code>.</p>
</td>
</tr>
<tr>
<td>
<code>name</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>The name of the library branch.</p>
</td>
</tr>
</tbody>
</table>
<h3 id="example-librarysystem-feed-json-file">Example <code>LibrarySystem</code> feed JSON file</h3>
<devsite-code><pre>{
   "@context": "https://schema.org",
   "@type":"LibrarySystem",
   "@id":"https://example.com/library-systems/100",
   "name":"Santa Clara County Library District",
   "additionalProperty":[
      {
         "@type":"PropertyValue",
         "name":"librarytype",
         "value":"public"
      }
   ],
   "member":[
      {
         "@type":"Library",
         "@id":"https://example.com/library-branches/1001",
         "name":"Campbell Library",
         "location":{
            "@type":"PostalAddress",
            "streetAddress":"77 Harrison Ave",
            "addressLocality":"Campbell",
            "addressRegion":"CA",
            "postalCode":"95008",
            "addressCountry":"US"
         }
      },
      {
         "@type":"Library",
         "@id":"https://example.com/library-branches/1002",
         "name":"Gilroy Library",
         "location":{
            "@type":"PostalAddress",
            "streetAddress":"350 W 6th St",
            "addressLocality":"Gilroy",
            "addressRegion":"CA",
            "postalCode":"95020",
            "addressCountry":"US"
         }
      }
   ]
}</pre></devsite-code>
<devsite-hats-survey></devsite-hats-survey>
</p>
