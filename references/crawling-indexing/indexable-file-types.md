---
source: "https://developers.google.com/search/docs/crawling-indexing/indexable-file-types"
title: "File types indexable by Google"
last_updated: "2026-02-03 UTC"
fetched_at: "2026-06-19"
---

# File types indexable by Google

> Source: https://developers.google.com/search/docs/crawling-indexing/indexable-file-types
> Last updated: 2026-02-03 UTC
> Fetched: 2026-06-19

<p>
  Google can index the content of most text-based files and certain encoded document formats. The
  file type is determined by the <code>Content-Type</code> HTTP header returned when Google
  crawls the file, though in some cases Google may use the file extension or re-parse the file using
  a different parser if the <code>Content-Type</code> header is missing or incorrect.
</p>

<h2 id="flat-file-types">Supported flat file types</h2>

<p>
  The following flat file types are supported. These are files where the content is stored in plain,
  unencoded text (though they may use markup tags).
</p>

<ul>
<li>Comma-Separated Values (.csv)</li>
<li>Google Earth (.kml, .kmz)</li>
<li>GPS eXchange Format (.gpx)</li>
<li>HTML (.htm, .html, other file extensions)</li>
<li>Scalable Vector Graphics (.svg)</li>
<li>TeX/LaTeX (.tex)</li>
<li>
    Text (.txt, .text, other file extensions), including source code in common programming
    languages, such as:
    <ul>
<li>Basic source code (.bas)</li>
<li>C/C++ source code (.c, .cc, .cpp, .cxx, .h, .hpp)</li>
<li>C# source code (.cs)</li>
<li>Java source code (.java)</li>
<li>Perl source code (.pl)</li>
<li>Python source code (.py)</li>
</ul>
</li>
<li>Wireless Markup Language (.wml, .wap)</li>
<li>XML (.xml)</li>
</ul>

<h2 id="encoded-file-types">Supported encoded file types</h2>

<p>
  The following encoded file types are supported. These are binary files or complex containers that
  require a specific parser to extract the human-readable text.
</p>

<ul>
<li>Adobe Portable Document Format (.pdf)</li>
<li>Adobe PostScript (.ps)</li>
<li>Electronic Publication (.epub)</li>
<li>Hancom Hanword (.hwp)</li>
<li>Microsoft Excel (.xls, .xlsx)</li>
<li>Microsoft PowerPoint (.ppt, .pptx)</li>
<li>Microsoft Word (.doc, .docx)</li>
<li>OpenOffice presentation (.odp)</li>
<li>OpenOffice spreadsheet (.ods)</li>
<li>OpenOffice text (.odt)</li>
<li>Rich Text Format (.rtf)</li>
</ul>

<h2 id="media-file-types">Supported media formats</h2>

<p>
  Google can also index the following media formats:
</p>

<ul>
<li>
    Image formats: BMP, GIF, JPEG, PNG, WebP, SVG, and AVIF
  </li>
<li>
    Video formats: 3GP, 3G2, ASF, AVI, DivX, M2V, M3U, M3U8, M4V, MKV, MOV, MP4, MPEG, OGV, QVT, RAM, RM, VOB, WebM, WMV, and XAP
  </li>
</ul>

<h2 id="search-by-file-type">Search by file type</h2>

<p>
  You can use the <code>filetype:</code> operator in Google Search to limit results to a
  specific file type or file extension. For example,
  <code><a href="https://www.google.com/search?q=filetype:rtf+galway">filetype:rtf galway</a></code>
  will search for RTF files and URLs ending in <code>.rtf</code> whose content contains the term
  "galway".
</p>

<devsite-hats-survey></devsite-hats-survey>
