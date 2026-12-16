import json
import re
from html import escape
from pathlib import Path
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

ROOT=Path(__file__).resolve().parents[1]
P=json.loads((ROOT/"content/portfolio.json").read_text())
# Use the selected portfolio headshot as soon as its public asset is available.
portrait_filename = "1000199425.png"
if not P.get("portrait") and (ROOT / "frontend/public/art" / portrait_filename).is_file():
    P["portrait"] = f"/art/{portrait_filename}"

NAV=[
("about","About",""),("projects","Projects",""),("experience","Leadership",""),
("skills","Skills",""),("certifications","Credentials",""),("github","Activity",""),
("blog","Journal",""),("contact","Contact","")]
def code(source,lang,*_):
    try:return highlight(source,get_lexer_by_name(lang),HtmlFormatter(nowrap=True))
    except ClassNotFound:return escape(source)
def posts(directory=ROOT/"content/blogs"):
    result=[]
    md=MarkdownIt("commonmark",{"html":False,"highlight":code})
    for file in directory.glob("*.md"):
        meta,body=file.read_text().split("\n",1)
        item=json.loads(meta)
        if item["status"]!="published" or not item.get("date"):continue
        tokens=md.parse(body);toc=[]
        for i,t in enumerate(tokens):
            if t.type=="heading_open":
                title=tokens[i+1].content
                anchor=f"section-{len(toc)+1}"
                t.attrSet("id",anchor);toc.append((anchor,title))
        result.append({**item,"toc":toc,"html":md.renderer.render(tokens,md.options,{}),"minutes":max(1,(len(body.split())+199)//200)})
    return sorted(result,key=lambda a:a["date"],reverse=True)
