"""Generate the portfolio's self-hosted 1200 x 630 social sharing image."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
def generate():
    profile=json.loads((ROOT/'content/portfolio.json').read_text())
    image=Image.new('RGB',(1200,630));draw=ImageDraw.Draw(image)
    for x in range(1200):
        ratio=x/1199
        draw.line((x,0,x,630),fill=tuple(round(a+(b-a)*ratio) for a,b in zip((17,18,24),(35,29,49))))
    def font(name,size):
        try:return ImageFont.truetype(name,size)
        except OSError:return ImageFont.load_default(size=size)
    ink='#f0eff8';accent='#c0adff';muted='#aaaabb';cyan='#90d8dc'
    draw.text((80,65),'SOFTWARE DEVELOPER',font=font('DejaVuSans.ttf',19),fill=accent)
    draw.text((75,155),'Alisha',font=font('DejaVuSans.ttf',100),fill=ink)
    draw.text((75,270),'Pandit.',font=font('DejaVuSerif-Italic.ttf',112),fill=accent)
    draw.text((82,452),'Software. Systems. A little wonder.',font=font('DejaVuSans.ttf',24),fill=ink)
    draw.text((82,505),profile['tagline'],font=font('DejaVuSerif-Italic.ttf',24),fill=muted)
    draw.ellipse((785,130,1115,460),outline='#544668',width=2)
    draw.ellipse((815,160,1085,430),outline='#37545a',width=1)
    draw.text((951,295),'AP',anchor='mm',font=font('DejaVuSerif-Italic.ttf',90),fill=accent)
    draw.ellipse((808,177,820,189),fill=cyan)
    draw.line((80,570,1120,570),fill='#393442',width=1)
    image.save(ROOT/'frontend/public/art/social.png',optimize=True)
if __name__=='__main__':generate()
