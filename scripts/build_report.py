#!/usr/bin/env python3
"""Build a visual report from Markdown with local images.

No third-party Python packages required. Produces HTML and DOCX; PDF is optional
when Chrome/Chromium is available.

Usage:
  python scripts/build_report.py report.md --out-dir deliverables --name report-v1 --pdf
"""
from pathlib import Path
import argparse, html, re, zipfile, struct, shutil, subprocess

parser = argparse.ArgumentParser()
parser.add_argument('markdown')
parser.add_argument('--out-dir', default=None)
parser.add_argument('--name', default=None)
parser.add_argument('--pdf', action='store_true')
args = parser.parse_args()

MD = Path(args.markdown).expanduser().resolve()
OUT = Path(args.out_dir).expanduser().resolve() if args.out_dir else MD.parent
OUT.mkdir(parents=True, exist_ok=True)
NAME = args.name or MD.stem
HTML = OUT / f'{NAME}.html'
DOCX = OUT / f'{NAME}.docx'
PDF = OUT / f'{NAME}.pdf'

text = MD.read_text(encoding='utf-8')

def clean_inline(s):
    s = html.escape(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    return s

def plain(s):
    s = re.sub(r'`([^`]+)`', r'\1', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    return s

def blocks(md):
    lines = md.splitlines(); i = 0; out = []
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1; continue
        if line.strip() == '---':
            out.append(('hr',)); i += 1; continue
        m = re.match(r'^(#{1,6})\s+(.*)', line)
        if m:
            out.append(('heading', len(m.group(1)), m.group(2).strip())); i += 1; continue
        m = re.match(r'^!\[(.*?)\]\((.*?)\)', line.strip())
        if m:
            out.append(('image', m.group(2).strip(), m.group(1).strip())); i += 1; continue
        if line.startswith('>'):
            q=[]
            while i < len(lines) and lines[i].startswith('>'):
                q.append(lines[i].lstrip('>').strip()); i += 1
            out.append(('quote',' '.join(q))); continue
        if line.strip().startswith('|'):
            rows=[]
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.match(r'^:?-{3,}:?$', c) for c in cells): rows.append(cells)
                i += 1
            out.append(('table', rows)); continue
        if re.match(r'^\s*[-*]\s+', line):
            items=[]
            while i < len(lines) and re.match(r'^\s*[-*]\s+', lines[i]):
                items.append(re.sub(r'^\s*[-*]\s+', '', lines[i]).strip()); i += 1
            out.append(('ul', items)); continue
        if re.match(r'^\s*\d+\.\s+', line):
            items=[]
            while i < len(lines) and re.match(r'^\s*\d+\.\s+', lines[i]):
                items.append(re.sub(r'^\s*\d+\.\s+', '', lines[i]).strip()); i += 1
            out.append(('ol', items)); continue
        p=[]
        while i < len(lines):
            l=lines[i].rstrip()
            if (not l or l.strip()=='---' or re.match(r'^(#{1,6})\s+', l) or l.strip().startswith('|') or
                re.match(r'^!\[(.*?)\]\((.*?)\)', l.strip()) or re.match(r'^\s*[-*]\s+', l) or
                re.match(r'^\s*\d+\.\s+', l) or l.startswith('>')):
                break
            p.append(l); i += 1
        out.append(('p',' '.join(p)))
    return out

B = blocks(text)

def rel_to_html(src):
    return src

parts=[]
for b in B:
    t=b[0]
    if t=='heading': parts.append(f'<h{min(b[1],4)}>{clean_inline(b[2])}</h{min(b[1],4)}>')
    elif t=='p': parts.append(f'<p>{clean_inline(b[1])}</p>')
    elif t=='quote': parts.append(f'<blockquote>{clean_inline(b[1])}</blockquote>')
    elif t=='ul': parts.append('<ul>'+''.join(f'<li>{clean_inline(x)}</li>' for x in b[1])+'</ul>')
    elif t=='ol': parts.append('<ol>'+''.join(f'<li>{clean_inline(x)}</li>' for x in b[1])+'</ol>')
    elif t=='image': parts.append(f'<figure><img src="{html.escape(rel_to_html(b[1]))}" alt="{clean_inline(b[2])}"><figcaption>{clean_inline(b[2])}</figcaption></figure>')
    elif t=='table' and b[1]:
        rows=b[1]
        s='<table><thead><tr>'+''.join(f'<th>{clean_inline(c)}</th>' for c in rows[0])+'</tr></thead><tbody>'
        for r in rows[1:]: s += '<tr>'+''.join(f'<td>{clean_inline(c)}</td>' for c in r)+'</tr>'
        parts.append(s+'</tbody></table>')
    elif t=='hr': parts.append('<hr>')

HTML.write_text(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(NAME)}</title><style>
@page{{size:A4;margin:18mm 16mm}}body{{margin:0;background:#eef0f3;color:#202124;font-family:-apple-system,BlinkMacSystemFont,"Noto Sans CJK SC","Microsoft YaHei",Arial,sans-serif;line-height:1.72}}.report{{max-width:920px;margin:28px auto;background:#fff;padding:44px 56px;box-shadow:0 18px 60px rgba(0,0,0,.10)}}h1{{font-size:30px;line-height:1.25;margin:0 0 18px;color:#111827}}h2{{font-size:22px;margin:34px 0 14px;padding-top:8px;border-top:2px solid #111827}}h3{{font-size:18px;margin:26px 0 10px}}p{{margin:9px 0}}blockquote{{margin:16px 0 24px;padding:12px 16px;background:#f7f7f5;border-left:4px solid #b38b47;color:#4b5563}}figure{{margin:20px auto 26px;page-break-inside:avoid}}figure img{{display:block;max-width:100%;max-height:560px;margin:0 auto;border-radius:8px;box-shadow:0 8px 28px rgba(0,0,0,.13)}}figcaption{{text-align:center;font-size:13px;color:#6b7280;margin-top:8px;line-height:1.45}}table{{width:100%;border-collapse:collapse;margin:14px 0 22px;font-size:13.5px}}th,td{{border:1px solid #d1d5db;padding:7px 8px;vertical-align:top}}th{{background:#f3f4f6}}code{{background:#f3f4f6;padding:2px 5px;border-radius:4px}}@media print{{body{{background:#fff}}.report{{margin:0;max-width:none;padding:0;box-shadow:none}}}}
</style></head><body><main class="report">{''.join(parts)}</main></body></html>''', encoding='utf-8')

# Minimal DOCX
NSW='http://schemas.openxmlformats.org/wordprocessingml/2006/main'; NSR='http://schemas.openxmlformats.org/officeDocument/2006/relationships'

def esc(s): return html.escape(s, quote=False)
def run(s): return f'<w:r><w:t xml:space="preserve">{esc(plain(s))}</w:t></w:r>'
def para(s='', style=None, jc=None):
    ppr=''
    if style or jc: ppr='<w:pPr>'+(f'<w:pStyle w:val="{style}"/>' if style else '')+(f'<w:jc w:val="{jc}"/>' if jc else '')+'</w:pPr>'
    return f'<w:p>{ppr}{run(s)}</w:p>'

def img_size(p):
    data=Path(p).read_bytes()
    if data.startswith(b'\x89PNG'): return struct.unpack('>II', data[16:24])
    if data[:2]==b'\xff\xd8':
        i=2
        while i < len(data)-9:
            if data[i] != 0xff: i += 1; continue
            marker=data[i+1]; i += 2
            if marker in [0xd8,0xd9]: continue
            length=struct.unpack('>H', data[i:i+2])[0]
            if 0xc0 <= marker <= 0xc3:
                h,w=struct.unpack('>HH', data[i+3:i+7]); return w,h
            i += length
    return 1200,675

rels=[]; media=[]; img_no=1

def image_xml(src, cap):
    global img_no
    p=(MD.parent/src).resolve() if not Path(src).is_absolute() else Path(src)
    if not p.exists(): return para(f'[Missing image: {cap}]')
    ext=p.suffix.lower().lstrip('.') or 'jpg'; rid=f'rId{10+img_no}'; target=f'media/image{img_no}.{ext}'
    rels.append((rid,target,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')); media.append((p,target))
    w,h=img_size(p); cx=5400000; cy=int(cx*h/w)
    if cy>3600000: cy=3600000; cx=int(cy*w/h)
    n=img_no; img_no += 1
    drawing=f'<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:drawing><wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Picture {n}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="0" name="{esc(p.name)}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
    return drawing + para(cap, style='Caption', jc='center')

def table_xml(rows):
    out=['<w:tbl><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4" w:color="D1D5DB"/><w:left w:val="single" w:sz="4" w:color="D1D5DB"/><w:bottom w:val="single" w:sz="4" w:color="D1D5DB"/><w:right w:val="single" w:sz="4" w:color="D1D5DB"/><w:insideH w:val="single" w:sz="4" w:color="D1D5DB"/><w:insideV w:val="single" w:sz="4" w:color="D1D5DB"/></w:tblBorders></w:tblPr>']
    for r in rows:
        out.append('<w:tr>'+''.join(f'<w:tc>{para(c)}</w:tc>' for c in r)+'</w:tr>')
    return ''.join(out)+'</w:tbl>'

body=[]
for b in B:
    if b[0]=='heading': body.append(para(b[2], style={1:'Title',2:'Heading1',3:'Heading2'}.get(b[1],'Heading3')))
    elif b[0]=='p': body.append(para(b[1]))
    elif b[0]=='quote': body.append(para(b[1], style='Quote'))
    elif b[0]=='ul': body.extend(para('• '+x) for x in b[1])
    elif b[0]=='ol': body.extend(para(f'{i}. {x}') for i,x in enumerate(b[1],1))
    elif b[0]=='image': body.append(image_xml(b[1], b[2]))
    elif b[0]=='table' and b[1]: body.append(table_xml(b[1]))
    elif b[0]=='hr': body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

document=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{NSW}" xmlns:r="{NSR}"><w:body>{"".join(body)}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr></w:body></w:document>'
styles=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="{NSW}"><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:rPr><w:rFonts w:eastAsia="Microsoft YaHei"/><w:sz w:val="21"/></w:rPr><w:pPr><w:spacing w:after="120" w:line="360" w:lineRule="auto"/></w:pPr></w:style><w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:rPr><w:b/><w:sz w:val="36"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:rPr><w:b/><w:sz w:val="30"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:rPr><w:b/><w:sz w:val="25"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:rPr><w:b/><w:sz w:val="22"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Caption"><w:name w:val="Caption"/><w:rPr><w:i/><w:color w:val="6B7280"/><w:sz w:val="18"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/><w:rPr><w:color w:val="4B5563"/></w:rPr><w:pPr><w:ind w:left="360"/></w:pPr></w:style></w:styles>'
rels_xml='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+''.join(f'<Relationship Id="{r}" Type="{typ}" Target="{t}"/>' for r,t,typ in rels)+'</Relationships>'
root_rels='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'
ctypes='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="jpeg" ContentType="image/jpeg"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>'
with zipfile.ZipFile(DOCX,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', ctypes); z.writestr('_rels/.rels', root_rels); z.writestr('word/document.xml', document); z.writestr('word/styles.xml', styles); z.writestr('word/_rels/document.xml.rels', rels_xml)
    for src,target in media: z.write(src, 'word/'+target)

print('HTML:', HTML)
print('DOCX:', DOCX, f'({len(media)} images)')

if args.pdf:
    chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
    if not chrome:
        print('PDF skipped: Chrome/Chromium not found')
    else:
        url = HTML.as_uri()
        # Keep exported PDFs clean for formal reports: no browser URL/path/date headers or footers.
        # Chromium versions have used both flag names; pass both for compatibility.
        cmd = [
            chrome,
            '--headless=new',
            '--no-sandbox',
            '--disable-gpu',
            '--allow-file-access-from-files',
            '--no-pdf-header-footer',
            '--print-to-pdf-no-header',
            f'--print-to-pdf={PDF}',
            url,
        ]
        subprocess.run(cmd, check=True)
        print('PDF:', PDF)
