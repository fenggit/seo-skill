---
source: "https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript"
title: "Generate structured data with JavaScript"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Generate structured data with JavaScript

> Source: https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Modern websites use JavaScript to display lots of dynamic content. There are a
  few things you need to look out for when using JavaScript to generate structured data on your
  websites, and this guide covers best practices and implementation strategies. If you're new to
  structured data, you can learn more about
  <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
</p>

<p>There are different ways to generate structured data with JavaScript, but the most common are:</p>

<ul>
<li><a href="https://developers.google.com#use-google-tag-manager">Google Tag Manager</a></li>
<li><a href="https://developers.google.com#custom-javascript">Custom JavaScript</a></li>
</ul>

<aside><b>Using <code>Product</code> markup?</b> Be aware that dynamically-generated
  markup can make Shopping crawls less frequent and less reliable, which can be an issue for
  fast-changing content like product availability and price. If you're a merchant optimizing for
  all types of shopping results, make sure your server has enough computing resources to handle
  increased traffic from Google.
</aside>

<h2 id="use-google-tag-manager">Use Google Tag Manager to generate JSON-LD dynamically</h2>

<p><a href="https://tagmanager.google.com/">Google Tag Manager</a> is a
  platform that lets you manage tags on your website without editing the code. To generate structured
  data with Google Tag Manager, follow these steps:
</p>

<ol>
<li><a href="https://support.google.com/tagmanager/answer/6103696">Set up and install Google Tag Manager</a> on your site.</li>
<li>Add a new <b>Custom HTML</b> tag to the container.</li>
<li>Paste a <a href="https://developers.google.com/search/docs/guides/search-gallery">supported structured data</a> block into the tag content.</li>
<li>Install the container as shown in the <b>Install Google Tag Manager</b> section of your container's admin menu.</li>
<li>To add the tag to your website, publish your container in the Google Tag Manager interface.</li>
<li><a href="https://developers.google.com#testing">Test your implementation</a>.</li>
</ol>

<h3 id="using-variables-in-google-tag-manager">Using variables in Google Tag Manager</h3>

<p>Google Tag Manager (GTM) supports <a href="https://support.google.com/tagmanager/topic/7683268?ref_topic=3441647">variables</a>
  to use information on the page as part of your structured data. Use variables to extract
  the structured data from the page instead of duplicating the information in GTM. Duplicating the information in GTM increases
  the risk of having a mismatch between page content and the structured data inserted using GTM.
</p>

<p>For example, you can dynamically create
  a <a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a> JSON-LD block
  that uses the page title as the recipe name by creating the following custom variable named
  <code>recipe_name</code>:
</p>

<devsite-code><pre>function() { return document.title; }</pre></devsite-code>

<p>You can then use <code>{{recipe_name}}</code> in your custom tag HTML.</p>

<p>We recommend to create variables to collect all the necessary information from the page using variables.</p>

<p>Here is an example for the custom HTML tag content:</p>

<devsite-code><pre>&lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org/",
    "@type": "Recipe",
    "name": "{{recipe_name}}",
    "image": [ "{{recipe_image}}" ],
    "author": {
      "@type": "Person",
      "name": "{{recipe_author}}"
    }
  }
&lt;/script&gt;</pre></devsite-code>

<aside><b>Note:</b> The previous sample assumes that you defined the variables <code>recipe_name</code>, <code>recipe_image</code> and <code>recipe_author</code> in GTM.</aside>

<h2 id="custom-javascript">Generate structured data with custom JavaScript</h2>

<p>Another way you can generate structured data is by using JavaScript to either generate all of
  your structured data or add more information to the server-side rendered structured data. Either way,
  Google Search can understand and process structured data that's available in the DOM when it
  renders the page. To learn more about how Google Search processes JavaScript, check out the
  <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics">JavaScript basics guide</a>.
</p>

<p>Here is an example of JavaScript-generated structured data:</p>

<ol>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">Find the type of
    structured data</a> you are interested in.</li>
<li>Edit your website's HTML to include a JavaScript snippet like the following example (refer to
    the documentation from your CMS or hosting provider, or ask your developers).<br/>
<devsite-code><pre>fetch('https://api.example.com/recipes/123')
.then(response =&gt; response.text())
.then(structuredDataText =&gt; {
  const script = document.createElement('script');
  script.setAttribute('type', 'application/ld+json');
  script.textContent = structuredDataText;
  document.head.appendChild(script);
});</pre></devsite-code></li>
<li><a href="https://developers.google.com#testing">Test your implementation with the Rich Results Test</a>.</li>
</ol>

<h2 id="using-server-side-rendering">Using server-side rendering</h2>

<p>If you are using <a href="https://developers.google.com/web/updates/2019/02/rendering-on-the-web#server-rendering">server-side rendering</a>,
  you can also include the structured data in the rendered output. Check the documentation
  of your framework to find out how to generate the JSON-LD for <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">the type of structured data</a>
  you're interested in.
</p>

<h2 id="testing">Test your implementation</h2>

<p>To make sure Google Search can crawl and index your structured data, test your implementation:</p>

<ol>
<li>Open the <a href="https://goo.gle/richresults">Rich Results Test</a>.</li>
<li>Enter the URL that you want to test.
    <aside>We recommend that you use the URL input instead
      of the code input because there are JavaScript limitations when using the code input
      (for example, CORS restrictions).
    </aside>
</li>
<li>Click <b>Test URL</b>.
    <p><b>Success</b>: If you did everything correctly and your <a href="https://support.google.com/webmasters/answer/7445569">structured data type is supported in the tool</a>,
      you will see the message "Page is eligible for rich results".<br/>
      If you are testing a structured data type that is not supported by the Rich Results test, check the rendered HTML.
      If the rendered HTML contains the structured data, Google Search will be able to process it.
    </p>
<p><b>Try again</b>: If you see errors or warnings, it is most likely a syntax error or a missing property.
      Read the <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">documentation
      for your type of structured data</a> and make sure you've added all the properties. If your problem
      persists, make sure to also check the guide on <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript">
      fixing search-related JavaScript problems</a>.
    </p>
</li>
</ol>

<devsite-hats-survey></devsite-hats-survey>
