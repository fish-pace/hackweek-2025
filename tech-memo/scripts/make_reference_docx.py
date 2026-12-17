"""Build tech-memo/reference.docx: pandoc's default reference doc restyled for SPO.

SPO recommends a serif body font and discourages color. Recent F/SPO memos
(256, 268) use Times New Roman body text with Cambria headings, so this sets
the theme fonts to those, turns every style color black (links get an
underline instead, so they stay visible in grayscale), and adds the custom
paragraph styles the draft uses.

Run from anywhere:  python tech-memo/scripts/make_reference_docx.py
Needs `quarto` (or `pandoc`) on PATH; uses only the standard library.
"""

import re
import shutil
import subprocess
import zipfile
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "reference.docx"

BODY_FONT = "Times New Roman"
HEADING_FONT = "Cambria"

# Custom styles referenced by custom-style="..." in the .qmd files.
# "Draft Note" marks gaps; none may remain when the memo goes to RPTS.
EXTRA_STYLES = """
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="DraftNote">
    <w:name w:val="Draft Note"/>
    <w:basedOn w:val="BodyText"/>
    <w:qFormat/>
    <w:pPr>
      <w:pBdr><w:left w:val="single" w:sz="18" w:space="6" w:color="000000"/></w:pBdr>
      <w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>
      <w:ind w:left="284"/>
    </w:pPr>
    <w:rPr><w:i/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="Centered">
    <w:name w:val="Centered"/>
    <w:basedOn w:val="BodyText"/>
    <w:qFormat/>
    <w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="center"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="TitlePageTitle">
    <w:name w:val="Title Page Title"/>
    <w:basedOn w:val="Title"/>
    <w:qFormat/>
    <w:pPr><w:spacing w:before="1440" w:after="480"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="44"/><w:szCs w:val="44"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="FrontMatterHeading">
    <w:name w:val="Front Matter Heading"/>
    <w:basedOn w:val="BodyText"/>
    <w:qFormat/>
    <w:pPr><w:keepNext/><w:spacing w:before="240" w:after="120"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="{h}" w:hAnsi="{h}"/><w:b/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr>
  </w:style>
""".replace("{h}", HEADING_FONT)


def default_reference() -> bytes:
    for exe in ("quarto", "pandoc"):
        if shutil.which(exe):
            cmd = [exe, "pandoc"] if exe == "quarto" else [exe]
            return subprocess.run(
                cmd + ["--print-default-data-file", "reference.docx"],
                check=True,
                capture_output=True,
            ).stdout
    raise SystemExit("need quarto or pandoc on PATH")


def restyle_theme(xml: str) -> str:
    xml = re.sub(
        r'(<a:majorFont>\s*<a:latin typeface=")[^"]*"', rf'\g<1>{HEADING_FONT}"', xml
    )
    xml = re.sub(
        r'(<a:minorFont>\s*<a:latin typeface=")[^"]*"', rf'\g<1>{BODY_FONT}"', xml
    )
    return xml


def restyle_styles(xml: str) -> str:
    xml = re.sub(r"<w:color [^>]*/>", '<w:color w:val="000000"/>', xml)
    # Headings bold so they read as headings in black.
    for sid in ("Heading1", "Heading2", "Heading3", "Title"):
        xml = re.sub(
            rf'(<w:style [^>]*w:styleId="{sid}".*?<w:rPr>)',
            r"\1<w:b/><w:bCs/>",
            xml,
            count=1,
            flags=re.S,
        )
    xml = re.sub(
        r'(<w:style [^>]*w:styleId="Hyperlink".*?<w:rPr>)',
        r'\1<w:u w:val="single"/>',
        xml,
        count=1,
        flags=re.S,
    )
    return xml.replace("</w:styles>", EXTRA_STYLES + "</w:styles>")


def main() -> None:
    src = OUT.with_suffix(".src.docx")
    src.write_bytes(default_reference())
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(
        OUT, "w", zipfile.ZIP_DEFLATED
    ) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                data = restyle_styles(data.decode("utf-8")).encode("utf-8")
            elif item.filename == "word/theme/theme1.xml":
                data = restyle_theme(data.decode("utf-8")).encode("utf-8")
            zout.writestr(item, data)
    src.unlink()
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
