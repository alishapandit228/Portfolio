"""Build the one-page, text-based résumé from shared portfolio content.

Requires reportlab>=4.4,<5. Run from the repository root.
"""
import json
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from html import escape
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether

ROOT=Path(__file__).resolve().parents[1]
def build():
    fonts=Path(reportlab.__file__).parent/'fonts'
    pdfmetrics.registerFont(TTFont('Resume',str(fonts/'Vera.ttf')))
    pdfmetrics.registerFont(TTFont('Resume-Bold',str(fonts/'VeraBd.ttf')))
    pdfmetrics.registerFontFamily('Resume',normal='Resume',bold='Resume-Bold',italic='Resume',boldItalic='Resume-Bold')
    d=json.loads((ROOT/'content/portfolio.json').read_text())
    out=ROOT/'frontend/public/media/resume.pdf'
    normal=ParagraphStyle('body',fontName='Resume',fontSize=8.5,leading=11.5,spaceAfter=3,textColor=colors.HexColor('#21212b'))
    title=ParagraphStyle('title',parent=normal,fontName='Resume-Bold',fontSize=23,leading=27,alignment=TA_CENTER,spaceAfter=4)
    center=ParagraphStyle('contact',parent=normal,alignment=TA_CENTER,fontSize=8.5,leading=11)
    heading=ParagraphStyle('heading',parent=normal,fontName='Resume-Bold',fontSize=10,leading=13,spaceBefore=8,spaceAfter=4,textColor=colors.HexColor('#65485f'))
    story=[]
    def para(s,style=normal): return Paragraph(s,style)
    def add(s,style=normal):story.append(para(s,style))
    def section(s):add(s,heading)
    def link(url,label):return f'<link href="{escape(url,quote=True)}" color="#65485f">{escape(label)}</link>'
    add(d['name'].upper(),title)
    add('ASPIRING CLOUD ENGINEER | BACKEND &amp; SOFTWARE ENGINEERING',center)
    add(link('mailto:'+d['email'],d['email'])+' | '+link(d['github'],'github.com/'+d['username']),center)
    add(escape(d['phone'])+' | '+link(d['linkedin'],'linkedin.com/in/alisha-pandit-379a7235a/'),center)
    section('PROFESSIONAL SUMMARY');add(escape(d['summary']))
    section('EDUCATION');e=d['education']
    add('<b>'+escape(e['degree'])+'</b> | '+escape(e['years']))
    add(escape(e['institution'])+' | CGPA: '+e['cgpa'])
    add(escape(e['school'])+' | Class XII (CBSE): '+e['class_xii']+' | Class X (CBSE): '+e['class_x'])
    section('TECHNICAL SKILLS')
    for category,nodes in d['skills']:
        groups={}
        for name,detail in nodes.items(): groups.setdefault(detail.split(' - ')[0],[]).append(name)
        add('<b>'+escape(category)+':</b> '+ '; '.join(escape(level)+': '+escape(', '.join(names)) for level,names in groups.items()))
    section('SELECTED PROJECTS')
    bullets={
      'deployhub':['Built a local GitHub-to-container workflow using FastAPI, Celery, PostgreSQL and Docker BuildKit.','Added candidate health checks and Caddy route switching before replacing a running deployment.'],
      'labquest':['Developed React/Monaco and FastAPI workflows for faculty assignments, private tests, student coding and attendance.','Implemented grading workflows; enforced Docker sandbox and live grading acceptance remain pending.'],
      'arogya-caller':['Built a FastAPI appointment-request assistant using a local Ollama model, input validation and SQLite persistence. Source is not shared.'],
      'ai-resume-analyser':['Built PDF/DOCX parsing and job matching with TF-IDF cosine similarity and weighted skill, experience, education, project and keyword scores.','Presented skill gaps, separate heuristic ATS feedback and a weekly learning roadmap in React.']}
    for p in d['projects']:
        label='<b>'+escape(p['name'])+'</b> | '+escape(p['status'])
        if p.get('source'):label+=' | '+link(p['source'],'GitHub')
        block=[para(label)]
        for line in bullets[p['slug']]:block.append(para('- '+escape(line)))
        story.append(KeepTogether(block))
    section('EXPERIENCE');e=d['experience']
    add('<b>'+escape(e['title']+' | '+e['organization'])+'</b> | '+escape(e['dates']))
    add(escape(e['detail'])+' Internship certificate: '+escape(e['certificate'])+'.')
    section('LEADERSHIP & ACHIEVEMENTS')
    add('Google Student Ambassador - GID 18447 | IEEE ITS Student Branch Chapter Vice Chair')
    add('HackBite 4.0 - Top 5 Finalist | Global Institute of Technology')
    section('CERTIFICATIONS');add(' | '.join(escape(x) for x in d['certifications']))
    SimpleDocTemplate(str(out),pagesize=A4,rightMargin=36,leftMargin=36,topMargin=28,bottomMargin=28,title='Alisha Pandit - Cloud Engineering Resume',author=d['name']).build(story)
    return out
if __name__=='__main__':print(build())
