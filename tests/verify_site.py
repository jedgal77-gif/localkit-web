import json, pathlib, re, sys
PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
htmls = sorted(PUB.glob('*.html'))
assert len(htmls) == 61, f'Expected 61 HTML files, got {len(htmls)}'
for f in htmls:
    t = f.read_text(encoding='utf-8')
    assert not re.search(r'<script[^>]+src=["\']https?://', t, re.I), f'CDN in {f.name}'
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    assert m, f'Missing JSON-LD in {f.name}'
    json.loads(m.group(1))
    tm = re.search(r'<title>(.*?)</title>', t)
    assert tm and len(tm.group(1)) <= 70, f'Title >70ch in {f.name}'
assert (PUB / 'sitemap.xml').exists() and (PUB / 'robots.txt').exists()
print(f'LOCALKIT SITE VERIFIED: {len(htmls)} zero-CDN HTML pages + sitemap.xml + robots.txt PASS')
