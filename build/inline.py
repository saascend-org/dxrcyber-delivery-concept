"""Inline src/ into build/index.plain.html (git-ignored; never commit it)."""
import pathlib
B = pathlib.Path(__file__).parent
S = B / 'src'
page = (S / 'page.html').read_text()
for marker, f in (('/*CSS*/', 'style.css'), ('/*DATA*/', 'data.js'), ('/*APP*/', 'app.js'), ('/*TOUR*/', 'tour.js')):
    assert marker in page, marker
    page = page.replace(marker, (S / f).read_text())
import base64
for ph, f in (('__LOGO_DXR__', 'dxr_black.png'), ('__LOGO_SAAS__', 'saascend_white.png')):
    page = page.replace(ph, 'data:image/png;base64,' + base64.b64encode((S / 'img' / f).read_bytes()).decode())
(B / 'index.plain.html').write_text(page)
print(f'wrote build/index.plain.html ({len(page):,} bytes)')
