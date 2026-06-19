---
source: "https://developers.google.com/search/docs/appearance/structured-data/dataset"
title: "Dataset ( Dataset , DataCatalog , DataDownload ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Dataset ( Dataset , DataCatalog , DataDownload ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/dataset
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Datasets are easier to find in the <a href="https://toolbox.google.com/datasetsearch/">Dataset Search</a>
      tool when you provide supporting information such as their name, description, creator and distribution formats
      as structured data. Google's <a href="https://www.blog.google/products/search/making-it-easier-discover-datasets/">approach to dataset discovery</a>
      makes use of schema.org and other metadata standards that can be added to pages that describe datasets. The purpose of this markup is to
      improve discovery of datasets from fields such as life sciences, social sciences, machine
      learning, civic and government data, and more.
    </p>

<img alt="example of Dataset Search" src="https://developers.google.com/static/search/docs/images/dataset-search.png"/>

<aside>
<b>Note</b>: The actual appearance in search results might be different. You can
      preview most features with the
      <a href="https://support.google.com/webmasters/answer/7445569">Rich Results Test</a>.
    </aside>

<p>Here are some examples of what can qualify as a dataset:</p>

<ul>
<li>A table or a CSV file with some data</li>
<li>An organized collection of tables</li>
<li>A file in a proprietary format that contains data</li>
<li>A collection of files that together constitute some meaningful dataset</li>
<li>A structured object with data in some other format that you might want to load into a
          special tool for processing</li>
<li>Images capturing data</li>
<li>Files relating to machine learning, such as trained parameters or neural network structure definitions</li>
</ul>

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

<h2 id="delete-dataset">Deleting a dataset from Dataset Search results</h2>

<p>
     If you don't want a dataset to show up in Dataset Search results, <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#structureddata">use the robots <code>meta</code> tag</a> to control how your dataset is indexed. Keep in mind that it might take some time (days or weeks, depending on the crawl schedule) for the changes to be reflected on Dataset Search.
    </p>

<h2 id="approach">Our approach to dataset discovery</h2>

<p>
     We can understand structured data in web pages about datasets, using either <a href="https://schema.org/Dataset">schema.org <code>Dataset</code> markup</a>, or equivalent
     structures represented in <a href="https://www.w3.org/">W3C</a>'s  <a href="https://www.w3.org/TR/vocab-dcat/">Data Catalog Vocabulary (DCAT) format</a>. We also are exploring
     experimental support for structured data based on <a href="https://www.w3.org/TR/tabular-data-primer/">W3C CSVW</a>, and expect to evolve and adapt our approach as best practices for dataset description emerge. For more information about our
     approach to dataset discovery, see
       <a href="https://www.blog.google/products/search/making-it-easier-discover-datasets/">Making it easier to discover datasets</a>.
    </p>

<h2 id="example">Examples</h2>

<p>Here's an example for datasets using JSON-LD and schema.org syntax (preferred) in the
      Rich Results Test. The same schema.org vocabulary can also be used in RDFa 1.1 or Microdata syntaxes.
      You can also use the W3C DCAT vocabulary to describe the metadata. The following example is based on a
      <a href="https://catalog.data.gov/dataset/ncdc-storm-events-database-336e4">real-world
        dataset description</a>.</p>

<section>
<article>
<header>JSON-LD</header>
<p>Here's an example of a dataset in JSON-LD:</p>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;NCDC Storm Events Database&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context":"https://schema.org/",
      "@type":"Dataset",
      "name":"NCDC Storm Events Database",
      "description":"Storm Data is provided by the National Weather Service (NWS) and contain statistics on...",
      "url":"https://catalog.data.gov/dataset/ncdc-storm-events-database",
      "sameAs":"https://gis.ncdc.noaa.gov/geoportal/catalog/search/resource/details.page?id=gov.noaa.ncdc:C00510",
      "identifier": ["https://doi.org/10.1000/182",
                     "https://identifiers.org/ark:/12345/fk1234"],
      "keywords":[
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; CYCLONES",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; DROUGHT",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; FOG",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; FREEZE"
      ],
      "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
      "isAccessibleForFree" : true,
      "hasPart" : [
        {
          "@type": "Dataset",
          "name": "Sub dataset 01",
          "description": "Informative description of the first subdataset...",
          "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
          "creator":{
             "@type":"Organization",
             "name": "Sub dataset 01 creator"
          }
        },
        {
          "@type": "Dataset",
          "name": "Sub dataset 02",
          "description": "Informative description of the second subdataset...",
          "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
          "creator":{
             "@type":"Organization",
             "name": "Sub dataset 02 creator"
          }
        }
      ],
      "creator":{
         "@type":"Organization",
         "url": "https://www.ncei.noaa.gov/",
         "name":"OC/NOAA/NESDIS/NCEI &gt; National Centers for Environmental Information, NESDIS, NOAA, U.S. Department of Commerce",
         "contactPoint":{
            "@type":"ContactPoint",
            "contactType": "customer service",
            "telephone":"+1-828-271-4800",
            "email":"ncei.orders@noaa.gov"
         }
      },
      "funder":{
         "@type": "Organization",
         "sameAs": "https://ror.org/00tgqzw13",
         "name": "National Weather Service"
      },
      "includedInDataCatalog":{
         "@type":"DataCatalog",
         "name":"data.gov"
      },
      "distribution":[
         {
            "@type":"DataDownload",
            "encodingFormat":"CSV",
            "contentUrl":"https://www.ncdc.noaa.gov/stormevents/ftp.jsp"
         },
         {
            "@type":"DataDownload",
            "encodingFormat":"XML",
            "contentUrl":"https://gis.ncdc.noaa.gov/all-records/catalog/search/resource/details.page?id=gov.noaa.ncdc:C00510"
         }
      ],
      "temporalCoverage":"1950-01-01/2013-12-18",
      "spatialCoverage":{
         "@type":"Place",
         "geo":{
            "@type":"GeoShape",
            "box":"18.0 -65.0 72.0 172.0"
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
    &lt;title&gt;NCDC Storm Events Database&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context":"https://schema.org/",
      "@type":"Dataset",
      "name":"NCDC Storm Events Database",
      "description":"Storm Data is provided by the National Weather Service (NWS) and contain statistics on...",
      "url":"https://catalog.data.gov/dataset/ncdc-storm-events-database",
      "sameAs":"https://gis.ncdc.noaa.gov/geoportal/catalog/search/resource/details.page?id=gov.noaa.ncdc:C00510",
      "identifier": ["https://doi.org/10.1000/182",
                     "https://identifiers.org/ark:/12345/fk1234"],
      "keywords":[
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; CYCLONES",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; DROUGHT",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; FOG",
         "ATMOSPHERE &gt; ATMOSPHERIC PHENOMENA &gt; FREEZE"
      ],
      "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
      "isAccessibleForFree" : true,
      "hasPart" : [
        {
          "@type": "Dataset",
          "name": "Sub dataset 01",
          "description": "Informative description of the first subdataset...",
          "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
          "creator":{
             "@type":"Organization",
             "name": "Sub dataset 01 creator"
          }
        },
        {
          "@type": "Dataset",
          "name": "Sub dataset 02",
          "description": "Informative description of the second subdataset...",
          "license" : "https://creativecommons.org/publicdomain/zero/1.0/",
          "creator":{
             "@type":"Organization",
             "name": "Sub dataset 02 creator"
          }
        }
      ],
      "creator":{
         "@type":"Organization",
         "url": "https://www.ncei.noaa.gov/",
         "name":"OC/NOAA/NESDIS/NCEI &gt; National Centers for Environmental Information, NESDIS, NOAA, U.S. Department of Commerce",
         "contactPoint":{
            "@type":"ContactPoint",
            "contactType": "customer service",
            "telephone":"+1-828-271-4800",
            "email":"ncei.orders@noaa.gov"
         }
      },
      "funder":{
         "@type": "Organization",
         "sameAs": "https://ror.org/00tgqzw13",
         "name": "National Weather Service"
      },
      "includedInDataCatalog":{
         "@type":"DataCatalog",
         "name":"data.gov"
      },
      "distribution":[
         {
            "@type":"DataDownload",
            "encodingFormat":"CSV",
            "contentUrl":"https://www.ncdc.noaa.gov/stormevents/ftp.jsp"
         },
         {
            "@type":"DataDownload",
            "encodingFormat":"XML",
            "contentUrl":"https://gis.ncdc.noaa.gov/all-records/catalog/search/resource/details.page?id=gov.noaa.ncdc:C00510"
         }
      ],
      "temporalCoverage":"1950-01-01/2013-12-18",
      "spatialCoverage":{
         "@type":"Place",
         "geo":{
            "@type":"GeoShape",
            "box":"18.0 -65.0 72.0 172.0"
         }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>RDFa</header>
<p>Here's an example of a dataset in RDFa using the DCAT vocabulary (not supported in Rich Results Test):</p>
<devsite-code><pre>&lt;article about="/node/1234" typeof="dcat:Dataset"&gt;
    &lt;dl&gt;
      &lt;dt&gt;Name:&lt;/dt&gt;
      &lt;dd property="dc:title"&gt;ACME Inc Cash flow data&lt;/dd&gt;
      &lt;dt&gt;Identifiers:&lt;/dt&gt;
      &lt;dd property="dc:identifier"&gt;https://doi.org/10.1000/182&lt;/dd&gt;
      &lt;dd property="dc:identifier"&gt;https://identifiers.org/ark:/12345/fk1234&lt;/dd&gt;
      &lt;dt&gt;Description:&lt;/dt&gt;
      &lt;dd property="dc:description"&gt;Financial Statements - Consolidated Statement of Cash Flows&lt;/dd&gt;
      &lt;dt&gt;Category:&lt;/dt&gt;
      &lt;dd rel="dc:subject"&gt;Financial&lt;/dd&gt;
      &lt;dt class="field-label"&gt;Downloads:&lt;/dt&gt;
      &lt;dd&gt;
        &lt;ul&gt;
          &lt;li&gt;
            &lt;a rel="dcat:distribution" href="Consolidated_Statement_of_Cash_Flows_en.csv"&gt;&lt;span property="dcat:mediaType" content="text/csv" &gt;Consolidated_Statement_of_Cash_Flows_en.csv&lt;/span&gt;&lt;/a&gt;
          &lt;/li&gt;
         &lt;li&gt;
            &lt;a rel="dcat:distribution"  href="files/Consolidated_Statement_of_Cash_Flows_en.xls"&gt;&lt;span property="dcat:mediaType" content="application/vnd.ms-excel"&gt;Consolidated_Statement_of_Cash_Flows_en.xls&lt;/span&gt;&lt;/a&gt;
          &lt;/li&gt;
          &lt;li&gt;
            &lt;a rel="dcat:distribution"  href="files/consolidated_statement_of_cash_flows_en.xml"&gt;&lt;span property="dcat:mediaType" content="application/xml"&gt;consolidated_statement_of_cash_flows_en.xml&lt;/span&gt;&lt;/a&gt;
          &lt;/li&gt;
        &lt;/ul&gt;
      &lt;/dd&gt;
    &lt;/dl&gt;
  &lt;/article&gt;</pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>Sites must follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">structured data
       guidelines</a>. In addition to the structured data guidelines, we recommend the following
       <a href="https://developers.google.com#sitemap">sitemap</a> and <a href="https://developers.google.com#source-provenance">source and provenance</a>
       best practices.</p>

<h3 id="sitemap">Sitemap best practices</h3>

<p>Use a <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">sitemap file</a> to help
      Google find your URLs. Using sitemap files and <code>sameAs</code> markup helps document how
      dataset descriptions are published throughout your site.</p>

<p>If you have a dataset repository, you likely have at least two types of pages: the canonical
  ("landing") pages for each dataset and pages that list multiple datasets (for example, search
  results, or some subset of datasets). We recommend that you add structured data about a dataset to
      the canonical pages. Use the <a href="https://schema.org/sameAs"><code>sameAs</code></a>
      property to link to the canonical page if you add structured data to multiple copies of the
      dataset, such as listings in search results pages.</p>

<aside>Google doesn't need every mention of the same dataset to be explicitly marked
      up, but if you do so for other reasons, we strongly encourage the use of
      <a href="https://schema.org/sameAs"><code>sameAs</code></a>.</aside>

<h3 id="source-provenance">Source and provenance best practices</h3>

<p>It is common for open datasets to be republished, aggregated, and to be based on other datasets.
  This is an initial outline of our approach to representing situations in which a dataset is a copy
  of, or otherwise based upon, another dataset.</p>

<ul>
<li>Use the <code><a href="https://schema.org/sameAs">sameAs</a></code>
        property to indicate the most canonical URLs for the original in cases when the dataset or
        description is a simple republication of materials published elsewhere. The value of
        <code><a href="https://schema.org/sameAs">sameAs</a></code> needs to
        unambiguously indicate the dataset's identity - in other words, don't use the same
        <code><a href="https://schema.org/sameAs">sameAs</a></code>
        value for two different datasets.</li>
<li>Use the <code><a href="https://schema.org/isBasedOn">isBasedOn</a></code> property
        in cases where the republished dataset (including its metadata) has been changed
        significantly.</li>
<li>When a dataset derives from or aggregates several originals, use the
        <code><a href="https://schema.org/isBasedOn">isBasedOn</a></code> property.</li>
<li>Use the <a href="https://pending.webschemas.org/identifier"><code>identifier</code></a>
        property to attach any relevant <a href="https://en.wikipedia.org/wiki/Digital_object_identifier">Digital Object identifiers</a> (DOIs) or
        <a href="https://doi.org/10.1038/sdata.2018.29">Compact Identifiers</a>. If
        the dataset has more than one identifier, repeat the <code>identifier</code> property. If
        using JSON-LD, this is represented using JSON list syntax.
      </li>
</ul>

<p>We hope to improve our recommendations based on feedback, in particular around the description of
  provenance, versioning, and the dates associated with time series publication. Please join in
  <a href="https://github.com/schemaorg/schemaorg/issues">community discussions</a>.
</p>

<h3 id="textprop-recs">Textual property recommendations</h3>

<p>
We recommend limiting all textual properties to 5000 characters or less. Google Dataset Search only uses the first 5000 characters of any textual property. Names and titles are typically a few words or a short sentence.
</p>

<h2 id="knownerrors">Known Errors and Warnings</h2>

<p>
    You may experience errors or warnings in Google's <a href="https://search.google.com/test/rich-results">Rich Results Test</a> and other validation systems. Specifically, validation systems may
      suggest that organizations must have contact information including a <code>contactType</code>; useful values include
    <code>customer service</code>, <code>emergency</code>, <code>journalist</code>, <code>newsroom</code>, and <code>public engagement</code>.
      You can also ignore errors for  <code>csvw:Table</code> being an unexpected value for the <code>mainEntity</code> property.

    </p>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a rich result.
    You can also include the recommended properties to add more information about your content,
    which could provide a better user experience.</p>

<p>You can use the <a href="https://search.google.com/test/rich-results">Rich Results Test</a> to validate your markup.</p>

<p>The focus is on describing information about a dataset (its metadata) and representing its
     contents. For example, dataset metadata states what the dataset is about, which variables it
     measures, who created it, and so on. It does not, for example, contain specific values for the
     variables.</p>

<h3 id="dataset"><code>Dataset</code></h3>

<p>The full definition of <code>Dataset</code> is available at
      <a href="https://schema.org/Dataset">schema.org/Dataset</a>.</p>

<p>You can describe additional information about the publication of the dataset, such as the
     license, when it was published, its
     <a href="https://en.wikipedia.org/wiki/Digital_object_identifier">DOI</a>,
     or a <code>sameAs</code> pointing to a canonical version of the dataset in a different
     repository. Add <code>identifier</code>, <code>license</code>, and <code>sameAs</code> for
     datasets that provide provenance and license information.</p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>description</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>A short summary describing a dataset.</p>
<p><b>Guidelines</b></p>
<ul>
<li>The summary must be between 50 and 5000 characters long.</li>
<li>The summary may include Markdown syntax. Embedded images need to use absolute path URLs
             (instead of relative paths).</li>
<li>When using the JSON-LD format, denote new lines with <code>\n</code> (two characters: backslash and lower case
             letter "n").</li>
</ul>
</td>
</tr>
<tr>
<td><code>name</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>A descriptive name of a dataset. For example, "Snow depth in the Northern Hemisphere".</p>
<p><b>Guidelines</b></p>
<ul>
<li>Use unique names for distinct datasets whenever possible.</li>
<p><b>Recommended</b>: <code>
               "Snow depth in the Northern Hemisphere"</code> and <code>"Snow depth in the Southern Hemisphere"</code> for two different datasets.</p>
<p><b>Not recommended</b>: <code>"Snow depth"</code> and <code>"Snow depth"</code> for two different datasets.</p>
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
<td>
<code>alternateName</code>
</td>
<td>
<code><a href="https://schema.org/Text">Text</a></code>
<p>Alternative names that have been used to refer to this dataset, such as aliases or
          abbreviations. Example (in JSON-LD format):</p>
<devsite-code><pre>"name": "The Quick, Draw! Dataset"
"alternateName": ["Quick Draw Dataset", "quickdraw-dataset"]</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>creator</code>
</td>
<td>
<code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code>
<p>The creator or author of this dataset. To uniquely identify individuals, use
          <a href="https://orcid.org">ORCID ID</a> as the value of the <code>sameAs</code> property
          of the <code>Person</code> type. To uniquely identify institutions and organizations, use
          <a href="https://ror.org">ROR ID</a>.
          Example (in JSON-LD format):</p>
<devsite-code><pre>"creator": [
  {
    "@type": "Person",
    "sameAs": "https://orcid.org/0000-0000-0000-0000",
    "givenName": "Jane",
    "familyName": "Foo",
    "name": "Jane Foo"
  },
  {
    "@type": "Person",
    "sameAs": "https://orcid.org/0000-0000-0000-0001",
    "givenName": "Jo",
    "familyName": "Bar",
    "name": "Jo Bar"
  },
  {
    "@type": "Organization",
    "sameAs": "https://ror.org/xxxxxxxxx",
    "name": "Fictitious Research Consortium"
  }
]</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>citation</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code>
<p>Identifies academic articles that are recommended by the data provider be cited in addition to the
         dataset itself. Provide the citation for the dataset itself with other properties, such as <code>name</code>, <code>identifier</code>,
         <code>creator</code>, and <code>publisher</code> properties.
         For example, this property can uniquely identify a related academic publication such as a
         data descriptor, data paper, or an article for which this dataset is supplementary
         material for. Examples (in JSON-LD format):</p>
<devsite-code><pre>"citation": "https://doi.org/10.1111/111"</pre></devsite-code>
<devsite-code><pre>"citation": "https://identifiers.org/pubmed:11111111"</pre></devsite-code>
<devsite-code><pre>"citation": "https://identifiers.org/arxiv:0111.1111v1"</pre></devsite-code>
<devsite-code><pre>"citation":
 "Doe J (2014) Influence of X ... https://doi.org/10.1111/111"</pre></devsite-code>
<p><b>Additional guidelines</b></p>
<ul>
<li>Don't use this property to provide citation information for the dataset itself. It is
             intended to identify related academic articles, not the dataset itself. To provide
             information necessary to cite the dataset itself use <code>name</code>,
             <code>identifier</code>, <code>creator</code>, and <code>publisher</code> properties
             instead.</li>
<li>
             When populating the citation property with a citation snippet, provide the
             article identifier (such as a DOI) whenever possible.
             <p><b>Recommended</b>: <code> "Doe J (2014) Influence of X.
               Biomics 1(1). https://doi.org/10.1111/111"</code></p>
<p><b>Not recommended</b>: <code>"Doe J (2014) Influence of X.
               Biomics 1(1)."</code></p>
</li>
</ul>
</td>
</tr>
<tr>
<td>
<code>funder</code>
</td>
<td>
<code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code>
<p>A person or organization that provides financial support for this dataset. To uniquely identify individuals, use
          <a href="https://orcid.org">ORCID ID</a> as the value of the <code>sameAs</code> property
          of the <code>Person</code> type. To uniquely identify institutions and organizations, use
          <a href="https://ror.org">ROR ID</a>.
          Example (in JSON-LD format):</p>
<devsite-code><pre>"funder": [
  {
    "@type": "Person",
    "sameAs": "https://orcid.org/0000-0000-0000-0002",
    "givenName": "Jane",
    "familyName": "Funder",
    "name": "Jane Funder"
  },
  {
    "@type": "Organization",
    "sameAs": "https://ror.org/yyyyyyyyy",
    "name": "Fictitious Funding Organization"
  }
]</pre></devsite-code>
</td>
</tr>
<tr>
<td>
<code>hasPart</code> or <code>isPartOf</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code> or
        <code><a href="https://schema.org/Dataset">Dataset</a></code>
<p>If the dataset is a collection of smaller datasets, use the <code>hasPart</code> property
          to denote such relationship. Conversly, if the dataset is part of a larger
          dataset, use <code>isPartOf</code>. Both properties can take the form of a URL
          or a <code>Dataset</code> instance. In case <code>Dataset</code> is used as a value it has
          to include all of the properties required for a standalone <code>Dataset</code>.
          Examples:</p>
<devsite-code><pre>"hasPart" : [
  {
    "@type": "Dataset",
    "name": "Sub dataset 01",
    "description": "Informative description of the first subdataset...",
    "license": "https://creativecommons.org/publicdomain/zero/1.0/",
    "creator": {
      "@type":"Organization",
      "name": "Sub dataset 01 creator"
    }
  },
  {
    "@type": "Dataset",
    "name": "Sub dataset 02",
    "description": "Informative description of the second subdataset...",
    "license": "https://creativecommons.org/publicdomain/zero/1.0/",
    "creator": {
      "@type":"Organization",
      "name": "Sub dataset 02 creator"
    }
  }
]</pre></devsite-code>
<devsite-code><pre>"isPartOf" : "https://example.com/aggregate_dataset"</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>identifier</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code>, <code><a href="https://schema.org/Text">Text</a></code>, or <code><a href="https://schema.org/PropertyValue">PropertyValue</a></code>
<p>An identifier, such as a DOI or a Compact Identifier. If the dataset has more than one
     identifier, repeat the <code>identifier</code> property. If using JSON-LD, this is represented
     using JSON list syntax.</p>
</td>
</tr>
<tr>
<td><code>isAccessibleForFree</code>
</td>
<td><code><a href="https://schema.org/Boolean">Boolean</a></code>
<p>Whether the dataset is accessible without payment.</p>
</td>
</tr>
<tr>
<td><code>keywords</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>Keywords summarizing the dataset.</p>
</td>
</tr>
<tr>
<td><code>license</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code> or <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code>
<p>A license under which the dataset is distributed. For example:</p>
<devsite-code><pre>"license" : "https://creativecommons.org/publicdomain/zero/1.0/"</pre></devsite-code>
<devsite-code><pre>"license" : {
  "@type": "CreativeWork",
  "name": "Custom license",
  "url": "https://example.com/custom_license"
  }</pre></devsite-code>
<p><b>Additional guidelines</b></p>
<ul>
<li>
             Provide a URL that unambiguously identifies a specific version of the license used.
             <p><b>Recommended</b></p>
<devsite-code><pre>"license" : "https://creativecommons.org/licenses/by/4.0"</pre></devsite-code>
<p><b>Not recommended</b></p>
<devsite-code><pre>"license" : "https://creativecommons.org/licenses/by"</pre></devsite-code>
</li>
</ul>
</td>
</tr>
<tr>
<td><code>measurementTechnique</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/URL">URL</a></code>
<p>The technique, technology, or methodology used in a dataset, which can correspond to the variable(s) described in <code>variableMeasured</code>.</p>
<aside>The <a href="https://pending.webschemas.org/measurementTechnique"><code>measurementTechnique</code></a>
          property is proposed and pending standardization at schema.org. We encourage publishers to
          share any feedback on this property with the schema.org community.</aside>
</td>
</tr>
<tr>
<td><code>sameAs</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>The URL of a reference web page that unambiguously indicates the dataset's identity.</p>
</td>
</tr>
<tr>
<td><code>spatialCoverage</code></td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/Place">Place</a></code>
<p>You can provide a single point that describes the spatial aspect of the dataset. Only
         include this property if the dataset has a spatial dimension. For example,
         a single point where all the measurements were collected, or the coordinates of a bounding
         box for an area.</p>
<p><b>Points</b></p>
<devsite-code><pre>"spatialCoverage:" {
  "@type": "Place",
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 39.3280,
    "longitude": 120.1633
  }
}</pre></devsite-code>
<p><b>Shapes</b></p>
<p>Use <a href="https://schema.org/GeoShape"><code>GeoShape</code></a> to describe areas of different shapes. For example, to specify a bounding box.</p>
<devsite-code><pre>"spatialCoverage:" {
  "@type": "Place",
  "geo": {
    "@type": "GeoShape",
    "box": "39.3280 120.1633 40.445 123.7878"
  }
}</pre></devsite-code>
<p><b>Points inside <code>box</code>, <code>circle</code>, <code>line</code>, or
         <code>polygon</code> properties must be expressed as a space separated pair of two
         values corresponding to latitude and longitude (in that order).</b>
</p>
<p><b>Named locations</b></p>
<devsite-code><pre>"spatialCoverage:" "Tahoe City, CA"</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>temporalCoverage</code></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The data in the dataset covers a specific time interval. Only include this property if the
         dataset has a temporal dimension. Schema.org uses the ISO 8601 standard
         to describe time intervals and time points. You can describe dates differently depending
         upon the dataset interval. Indicate open-ended intervals with two decimal points (<code>..</code>).

       <p><b>Single date</b></p>
<devsite-code><pre>"temporalCoverage" : "2008"</pre></devsite-code>
<p><b>Time period</b></p>
<devsite-code><pre>"temporalCoverage" : "1950-01-01/2013-12-18"</pre></devsite-code>
<p><b>Open-ended time period</b></p>
<devsite-code><pre>"temporalCoverage" : "2013-12-19/.."</pre></devsite-code>
</p></td>
</tr>
<tr>
<td><code>variableMeasured</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/PropertyValue">PropertyValue</a></code>
<p>The variable that this dataset measures. For example, temperature or pressure.</p>
<aside>The <a href="https://pending.webschemas.org/variableMeasured"><code>variableMeasured</code></a>
          property is proposed and pending standardization at schema.org. We encourage publishers to
          share any feedback on this property with the schema.org community.</aside>
</td>
</tr>
<tr>
<td><code>version</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/Number">Number</a></code>
<p>The version number for the dataset.</p>
</td>
</tr>
<tr>
<td><code>url</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>Location of a page describing the dataset.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="publication"><code>DataCatalog</code></h3>

<p>The full definition of <code>DataCatalog</code> is available at
      <a href="https://schema.org/DataCatalog">schema.org/DataCatalog</a>.</p>

<p>
   Datasets are often published in repositories that contain many other
   datasets. The same dataset can be included in more than one such repository. You
   can refer to a data catalog that this dataset belongs to by referencing it
   directly by using the following properties:
   </p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>includedInDataCatalog</code>
</td>
<td><code><a href="https://schema.org/DataCatalog">DataCatalog</a></code>
<p>
   The catalog to which the dataset belongs.<p>
</p></p></td>
</tr>
</tbody>
</table>

<h3 id="download"><code>DataDownload</code></h3>

<p>The full definition of <code>DataDownload</code> is available at
      <a href="https://schema.org/DataDownload">schema.org/DataDownload</a>. In addition to Dataset properties,
      add the following properties for datasets that provide download options.</p>

<p>
   The <code>distribution</code> property describes how to get the dataset itself because the URL
     often points to the landing page describing the dataset. The <code>distribution</code>
   property describes where to get the data and in what format. This property can
   have several values: for instance, a CSV version has one URL and an Excel
   version is available at another.
   </p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>distribution.contentUrl</code>
</td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>
   The link for the download.</p>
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
<td><code>distribution</code>
</td>
<td><code><a href="https://schema.org/DataDownload">DataDownload</a></code>
<p>The description of the location for download of the dataset and the file format for
   download.<p>
</p></p></td>
</tr>
<tr>
<td><code>distribution.encodingFormat</code>
</td>
<td><code><a href="https://schema.org/Text">Text</a></code> or <code><a href="https://schema.org/URL">URL</a></code>
<p>
         The file format of the distribution.<p>
</p></p></td>
</tr>
</tbody>
</table>

<h3 id="tabular">Tabular datasets</h3>

<aside><b>Beta</b>: This approach is currently in beta and therefore subject to change.</aside>

<p>
      A <a href="https://www.w3.org/TR/tabular-data-model/#intro">tabular dataset</a> is one organized primarily in terms of a grid of rows and columns.
      For pages that embed tabular datasets, you can also create more explicit markup, building on the <a href="https://developers.google.com#approach">basic approach</a>. At this time we understand a variation of
      CSVW ("CSV on the Web", see <a href="https://www.w3.org/2013/csvw/wiki/Main_Page">W3C</a>), provided in parallel to user-oriented tabular content on the HTML page.
    </p>

<p>Here is an example showing a small table encoded in CSVW JSON-LD format. There are some <a href="https://developers.google.com#knownerrors">known errors</a> in the Rich Results Test.</p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;American Humane Association&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": ["https://schema.org", {"csvw": "https://www.w3.org/ns/csvw#"}],
      "@type": "Dataset",
      "name":"AMERICAN HUMANE ASSOCIATION",
      "description": "ProPublica's Nonprofit Explorer lets you view summaries of 2.2 million tax returns from tax-exempt organizations and see financial details such as their executive compensation and revenue and expenses. You can browse raw IRS data released since 2013 and access over 9.4 million tax filing documents going back as far as 2001.",
      "publisher": {
        "@type": "Organization",
        "name": "ProPublica"
      },
      "mainEntity" : {
        "@type" : "csvw:Table",
        "csvw:tableSchema": {
          "csvw:columns": [
            {
              "csvw:name": "Year",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "2024",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "2024",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization name",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "AMERICAN HUMANE ASSOCIATION",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "AMERICAN HUMANE ASSOCIATION",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization address",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "1400 16TH STREET NW",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "1400 16TH STREET NW",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization NTEE Code",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "D200",
                  "csvw:notes": "Animal Protection and Welfare",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "D200",
                  "csvw:notes": "Animal Protection and Welfare",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Total functional expenses ($)",
              "csvw:datatype": "integer",
              "csvw:cells": [
                {
                  "csvw:value": "13800212",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "13800212",
                  "csvw:primaryKey": "2024"
                }]
            }]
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
    &lt;title&gt;American Humane Association&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": ["https://schema.org", {"csvw": "https://www.w3.org/ns/csvw#"}],
      "@type": "Dataset",
      "name":"AMERICAN HUMANE ASSOCIATION",
      "description": "ProPublica's Nonprofit Explorer lets you view summaries of 2.2 million tax returns from tax-exempt organizations and see financial details such as their executive compensation and revenue and expenses. You can browse raw IRS data released since 2013 and access over 9.4 million tax filing documents going back as far as 2001.",
      "publisher": {
        "@type": "Organization",
        "name": "ProPublica"
      },
      "mainEntity" : {
        "@type" : "csvw:Table",
        "csvw:tableSchema": {
          "csvw:columns": [
            {
              "csvw:name": "Year",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "2024",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "2024",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization name",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "AMERICAN HUMANE ASSOCIATION",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "AMERICAN HUMANE ASSOCIATION",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization address",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "1400 16TH STREET NW",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "1400 16TH STREET NW",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Organization NTEE Code",
              "csvw:datatype": "string",
              "csvw:cells": [
                {
                  "csvw:value": "D200",
                  "csvw:notes": "Animal Protection and Welfare",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "D200",
                  "csvw:notes": "Animal Protection and Welfare",
                  "csvw:primaryKey": "2024"
                }]
            },
            {
              "csvw:name": "Total functional expenses ($)",
              "csvw:datatype": "integer",
              "csvw:cells": [
                {
                  "csvw:value": "13800212",
                  "csvw:primaryKey": "2024"
                },
                {
                  "csvw:value": "13800212",
                  "csvw:primaryKey": "2024"
                }]
            }]
        }
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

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
<h3 id="dataset-missing">Specific dataset isn't showing up in Dataset Search results</h3>
<p> <b>What caused the issue</b>: Your site doesn't have structured data on the page that describes the datasets or the page hasn't been crawled yet.
</p>
<p> <b>Fix the issue</b></p>
<ol>
<li>Copy the link for the page that you expect to see in Dataset Search results, and put it into the <a href="https://search.google.com/test/rich-results">Rich Results Test</a>. If the message "Page not eligible for rich results known by this test" or "Not all markup is eligible for rich results" appears, this means there's no dataset markup on the page or it's incorrect. You can fix it by referring to the <a href="https://developers.google.com#add-structured-data">How to add structured data</a> section.</li>
<li>If there is markup on the page, it may not have been crawled yet. You can <a href="https://support.google.com/webmasters/answer/7440203">check the crawl status</a> with Search Console.</li>
</ol>
<h3 id="logo-missing">Company logo is missing or not appearing correctly by results</h3>
<p> <b>What caused the issue</b>: Your page may be missing schema.org markup for organization logos or your business isn't established with Google.
</p>
<p> <b>Fix the issue</b></p>
<ol>
<li>Add <a href="https://developers.google.com/search/docs/appearance/structured-data/organization#logo">logo structured data</a> to your page.</li>
<li><a href="https://developers.google.com/search/docs/appearance/establish-business-details">Establish your business details</a> with Google.</li>
</ol>
<devsite-hats-survey></devsite-hats-survey>
</p>
