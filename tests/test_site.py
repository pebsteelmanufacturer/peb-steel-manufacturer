import json
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

import build


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.titles = 0
        self.h1_count = 0
        self.canonicals = []
        self.schema = []
        self.links = []
        self._in_title = False
        self.title_text = []
        self._in_schema = False
        self._schema_text = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "title":
            self.titles += 1
            self._in_title = True
        if tag == "h1":
            self.h1_count += 1
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.append(attributes.get("href"))
        if tag == "script" and attributes.get("type") == "application/ld+json":
            self._in_schema = True
            self._schema_text = []
        if tag == "a" and attributes.get("href"):
            self.links.append(attributes["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_schema:
            self.schema.append(json.loads("".join(self._schema_text)))
            self._in_schema = False

    def handle_data(self, data):
        if self._in_title:
            self.title_text.append(data)
        if self._in_schema:
            self._schema_text.append(data)


class GeneratedSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(Path(build.__file__))], check=True)
        cls.output = build.OUT

    def test_requested_public_sections_are_generated(self):
        self.assertTrue((self.output / "index.html").is_file())
        self.assertTrue((self.output / "services/peb-manufacturer/index.html").is_file())
        self.assertTrue((self.output / "industries/automotive/index.html").is_file())
        self.assertTrue((self.output / "locations/puducherry/index.html").is_file())
        self.assertTrue((self.output / "locations/chennai/ambattur/index.html").is_file())
        self.assertTrue((self.output / "blog/peb-vs-rcc-cost/index.html").is_file())
        self.assertTrue((self.output / "cost-calculator/index.html").is_file())
        self.assertTrue((self.output / "request-quote/index.html").is_file())
        self.assertTrue((self.output / "sitemap.xml").is_file())
        self.assertTrue((self.output / "robots.txt").is_file())
        self.assertTrue((self.output / "llms.txt").is_file())

    def test_alternate_city_names_are_consolidated(self):
        self.assertFalse((self.output / "locations/pondicherry").exists())
        self.assertFalse((self.output / "locations/trichy").exists())
        pages = json.loads((self.output / "keyword-map.json").read_text())
        self.assertEqual(pages["cities"]["Pondicherry"], "/locations/puducherry/")
        self.assertEqual(pages["cities"]["Trichy"], "/locations/tiruchirappalli/")

    def test_every_generated_page_has_canonical_metadata_and_one_h1(self):
        html_pages = list(self.output.glob("**/index.html"))
        self.assertGreaterEqual(len(html_pages), 130)
        titles = set()
        for path in html_pages:
            parser = PageParser()
            parser.feed(path.read_text(encoding="utf-8"))
            self.assertEqual(parser.titles, 1, str(path))
            self.assertEqual(parser.h1_count, 1, str(path))
            self.assertEqual(len(parser.canonicals), 1, str(path))
            self.assertTrue(parser.canonicals[0].startswith(build.SITE_URL), str(path))
            self.assertTrue(parser.schema, str(path))
            title = "".join(parser.title_text).strip()
            self.assertNotIn(title, titles, str(path))
            titles.add(title)

    def test_internal_navigation_and_sitemap_are_complete(self):
        base = f"/{build.BASE_PATH}/" if build.BASE_PATH else "/"
        for path in self.output.glob("**/index.html"):
            parser = PageParser()
            parser.feed(path.read_text(encoding="utf-8"))
            for href in parser.links:
                if not href.startswith(base):
                    continue
                relative = href[len(base):].split("#", 1)[0].split("?", 1)[0]
                target = self.output / relative
                if not relative or href.endswith("/"):
                    target = target / "index.html" if target.is_dir() else target
                self.assertTrue(target.is_file(), f"{path}: broken internal link {href}")
        sitemap = (self.output / "sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual(sitemap.count("<url><loc>"), len(list(self.output.glob("**/index.html"))))
        robots = (self.output / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {build.SITE_URL}/sitemap.xml", robots)
        self.assertIn(f"Disallow: {build.asset_url('keyword-map.json')}", robots)

    def test_keyword_mapping_targets_generated_pages(self):
        mapping = json.loads((self.output / "keyword-map.json").read_text())
        self.assertGreaterEqual(len(mapping["services_buildings_and_advanced"]), 50)
        for group in mapping.values():
            for target in group.values():
                target_file = self.output / target.strip("/") / "index.html"
                self.assertTrue(target_file.is_file(), target)


if __name__ == "__main__":
    unittest.main()
