"""Regression fixture for a language switcher on a fictional static site."""
from html.parser import HTMLParser
from urllib.parse import urljoin
from unittest import TestCase, main


def pages():
    result = {}
    for key, en, fr in [('home', '', ''), ('permits', 'permits/', 'permis/'),
                        ('waste', 'collection/', 'collecte/')]:
        for lang, slug, other, peer in [('en', en, 'fr', fr), ('fr', fr, 'en', en)]:
            result[f'/{lang}/{slug}'] = (
                f'<html lang="{lang}"><body><main data-service="{key}">'
                f'<a hreflang="{other}" href="/{other}/{peer}">{other}</a>'
                '</main></body></html>')
    return result


class Page(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.lang = self.service = None
        self.links = []
        self.feed(markup)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if tag == 'main':
            self.service = a.get('data-service')
        if tag == 'a' and 'hreflang' in a:
            self.links.append((a['hreflang'], a.get('href', '')))


def audit(site):
    parsed = {url: Page(text) for url, text in site.items()}
    errors = []
    for url, page in parsed.items():
        if len(page.links) != 1:
            errors.append((url, 'expected one switch'))
            continue
        locale, href = page.links[0]
        target = parsed.get(urljoin(url, href))
        if not target:
            errors.append((url, 'missing target'))
        elif locale == page.lang or target.lang != locale:
            errors.append((url, 'wrong language'))
        elif not page.service or target.service != page.service:
            errors.append((url, 'different service'))
    return errors


class SwitchTest(TestCase):
    def test_edits(self):
        url = '/en/permits/'
        for replacement, error in [('/fr/', 'different service'),
                                   ('/fr/collecte/', 'different service'),
                                   ('/fr/gone/', 'missing target'),
                                   ('/en/permits/', 'wrong language')]:
            with self.subTest(link=replacement):
                site = pages()
                site[url] = site[url].replace('/fr/permis/', replacement)
                self.assertEqual(audit(site), [(url, error)])
                print(f'{url} -> {replacement}: {error}')

    def test_clean(self):
        self.assertEqual(len(pages()), 6)
        self.assertEqual(audit(pages()), [])
        print('Corrected fixture: all six links passed.')


if __name__ == '__main__':
    main()
