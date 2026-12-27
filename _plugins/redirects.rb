# frozen_string_literal: true

# Writes a forwarding page for every "old: new" pair in _data/redirects.yml.
class RedirectsGenerator < Jekyll::Generator
  safe true
  priority :low

  def generate(site)
    (site.data["redirects"] || {}).each do |from, to|
      path = from.end_with?("/") ? "#{from}index.html" : from
      url = "#{site.config["baseurl"]}#{to}"
      page = Jekyll::PageWithoutAFile.new(site, site.source, File.dirname(path), File.basename(path))
      page.data.merge!("layout" => nil, "permalink" => from, "sitemap" => false)
      page.content = <<~HTML
        <!DOCTYPE html>
        <html lang="en">
        <head>
        <meta charset="utf-8">
        <title>Page moved</title>
        <meta name="robots" content="noindex">
        <link rel="canonical" href="#{url}">
        <meta http-equiv="refresh" content="0; url=#{url}">
        </head>
        <body><p>This page has moved: <a href="#{url}">open the new page</a>.</p></body>
        </html>
      HTML
      site.pages << page
    end
  end
end
