---
source: "https://developers.google.com/search/docs/appearance/ad-network-and-translation"
title: "Enabling your ad network to work with translation-related Google Search features"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Enabling your ad network to work with translation-related Google Search features

> Source: https://developers.google.com/search/docs/appearance/ad-network-and-translation
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
      Google Search offers several <a href="https://developers.google.com/search/docs/appearance/translated-results">translation-related features</a>
      that enable users to access translated content. If you run an ad network and your ads aren't
      working properly on translated web pages, you'll need to follow the steps in this guide to
      make sure your ads render or attribute correctly.
    </p>

<h2 id="our-approach">Our approach</h2>

<p>
      When users access translated content provided by <a href="https://translate.google.com/about/">Google
      Translate</a> from within search results, Google retrieves the page from the publisher, rewrites
      the source URL, and translates the web page after the user clicks the translated result.
    </p>

<h2 id="convert-the-google-translate-url-to-the-original-url">Convert the Google Translate URL to the original URL</h2>

<p>
    If you run an ad network that relies on the publisher’s source URL, you'll need to convert the
      Google Translate URL to make sure your ads are working properly. Follow these steps to decode the publisher’s hostname:
    </p>

<ol>
<li>Extract the domain prefix from the hostname, by removing the <code>.translate.goog</code> suffix.
      <li>Split the <code>_x_tr_enc</code> parameter by the <code>,</code> (comma) character and save it as <code>encoding_list</code>.
      <li>Prepend the value of the <code>_x_tr_hp</code> parameter to the domain prefix, if it exists.
      <li>If <code>encoding_list</code> contains <code>1</code> and the output begins with <code>1-</code>, remove the <code>1-</code> prefix from the output of step 2.
      <li>If <code>encoding_list</code> contains <code>0</code> and the output begins with <code>0-</code>, remove the <code>0-</code> prefix from the output of step 3. If you removed the prefix, set <code>is_idn</code> to <code>true</code>. Otherwise, set <code>is_idn</code> to <code>false</code>.
      <li>Replace <code>/\b-\b/</code> (regex) with the <code>.</code> (dot) character.
      <li>Replace the <code>--</code> (double hyphen) character with the <code>-</code> (hyphen) character.
      <li>If <code>is_idn</code> is set to <code>true</code>, add the punycode prefix <code>xn--</code>.
      <li><b>Optional</b>: Convert to Unicode.
      </li>
</li></li></li></li></li></li></li></li></ol>

<h3 id="sample-javascript-code-for-decoding-the-hostname-from-a-google-translate-url">
      Sample JavaScript code for decoding the hostname from a Google Translate URL
    </h3>

<devsite-code><pre>function decodeHostname(proxyUrl) {
  const parsedProxyUrl = new URL(proxyUrl);
  const fullHost = parsedProxyUrl.hostname;
  // 1. Extract the domain prefix from the hostname, by removing the
        ".translate.goog" suffix
  let domainPrefix = fullHost.substring(0, fullHost.indexOf('.'));

  // 2. Split _x_tr_enc parameter by "," (comma), save as encodingList
  const encodingList = parsedProxyUrl.searchParams.has('_x_tr_enc') ?
      parsedProxyUrl.searchParams.get('_x_tr_enc').split(',') :
      [];

  // 3. Prepend value of _x_tr_hp parameter to the domain prefix, if it exists
  if (parsedProxyUrl.searchParams.has('_x_tr_hp')) {
    domainPrefix = parsedProxyUrl.searchParams.get('_x_tr_hp') + domainPrefix;
  }

  // 4. Remove '1-' prefix from the output of step 2 if encodingList contains
  //    '1' and the output begins with '1-'.
  if (encodingList.includes('1') &amp;&amp; domainPrefix.startsWith('1-')) {
    domainPrefix = domainPrefix.substring(2);
  }

  // 5. Remove '0-' prefix from the output of step 3 if encodingList contains
  //    '0' and the output begins with '0-'.
  //    Set isIdn to true if removed, false otherwise.
  let isIdn = false;
  if (encodingList.includes('0') &amp;&amp; domainPrefix.startsWith('0-')) {
    isIdn = true;
    domainPrefix = domainPrefix.substring(2);
  }

  // 6. Replace /\b-\b/ (regex) with '.' (dot) character.
  // 7. Replace '--' (double hyphen) with '-' (hyphen).
  let decodedSegment =
      domainPrefix.replaceAll(/\b-\b/g, '.').replaceAll('--', '-');

  // 8. If isIdn equals true, add the punycode prefix 'xn--'.
  if (isIdn) {
    decodedSegment = 'xn--' + decodedSegment;
  }
  return decodedSegment;
}</pre></devsite-code>

<h2 id="reconstruct-the-url">Reconstruct the URL</h2>

<ol>
<li>Using the original page URL, replace the hostname with the decoded hostname.</li>
<li>Remove all <code>_x_tr_*</code> parameters.</li>
</ol>

<h2 id="test-your-code">Test your code</h2>

<p>
      You can create unit tests for your code using the following table. Given a <code>proxyUrl</code>,
      the <code>decodeHostname</code> must match the expected value.
    </p>

<p>
      The following table can only be used to test the hostname decoding. You’ll need to ensure that
      the path, fragment, and original parameters of the URL are preserved as is.
    </p>

<table>
<tr>
<th><code>proxyUrl</code>
</th>
<th><code>decodeHostname</code>
</th>
</tr>
<tr>
<td><code>https://example-com.translate.goog</code>
</td>
<td><code>example.com</code>
</td>
</tr>
<tr>
<td><code>https://foo-example-com.translate.goog</code>
</td>
<td><code>foo.example.com</code>
</td>
</tr>
<tr>
<td><code>https://foo--example-com.translate.goog</code>
</td>
<td><code>foo-example.com</code>
</td>
</tr>
<tr>
<td><code>https://0-57hw060o-com.translate.goog/?_x_tr_enc=0</code>
</td>
<td><code>xn--57hw060o.com (⚡😊.com)</code>
</td>
</tr>
<tr>
<td><code>https://1-en--us-example-com/?_x_tr_enc=1</code>
</td>
<td><code>en-us.example.com</code>
</td>
</tr>
<tr>
<td><code>https://0-en----w45as309w-com.translate.goog/?_x_tr_enc=0</code>
</td>
<td><code>xn--en--w45as309w.com (en-⚡😊.com)</code>
</td>
</tr>
<tr>
<td><code>https://1-0-----16pw588q-com.translate.goog/?_x_tr_enc=0,1</code>
</td>
<td><code>xn----16pw588q.com (⚡-😊.com)</code>
</td>
</tr>
<tr>
<td><code>https://lanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch-co-uk.translate.goog/?_x_tr_hp=l</code>
</td>
<td><code>llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch.co.uk</code>
</td>
</tr>
<tr>
<td><code>https://lanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch-co-uk.translate.goog/?_x_tr_hp=www-l</code>
</td>
<td><code>www.llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch.co.uk</code>
</td>
</tr>
<tr>
<td><code>https://a--aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-com.translate.goog/?_x_tr_hp=a--xn--xn--xn--xn--xn--------------------------a</code>
</td>
<td><code>a-xn-xn-xn-xn-xn-------------aa-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.com</code>
</td>
</tr>
<tr>
<td><code>https://g5h3969ntadg44juhyah3c9aza87iiar4i410avdl8d3f1fuq3nz05dg5b-com.translate.goog/?_x_tr_enc=0&amp;_x_tr_hp=0-</code>
</td>
<td><code>xn--g5h3969ntadg44juhyah3c9aza87iiar4i410avdl8d3f1fuq3nz05dg5b.com (💖🌲😊💞🤷‍♂️💗🌹😍🌸🌺😂😩😉😒😘💕🐶🐱🐭🐹🐰🐻🦊🐇😺.com)</code>
</td>
</tr>
</table>

<devsite-hats-survey></devsite-hats-survey>
