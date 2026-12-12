"""
Builds every v5 logo file (yellow rebrand, Dec 2026). Run by hand, then commit:
    python _build/brand/make_logos.py        (needs Pillow + Playwright with Chrome)

Sources: assets/logo.jpg (the 972px yellow logo) and mascot-cutout.png (the mascot cut out
of it). The key is our own drawing: the one in the old file carries a Canva preview
watermark. Bump V when the art changes: /assets/ is cached for a year.
"""
import base64,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); V="v5"
from playwright.sync_api import sync_playwright
P='data:image/png;base64,'+base64.b64encode(open(os.path.join(HERE,'mascot-cutout.png'),'rb').read()).decode()
F=os.path.join(ROOT,'assets','fonts','')
def ff(w): return f"@font-face{{font-family:Poppins;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(F+f'poppins-latin-{w}-normal.woff2','rb').read()).decode()})}}"
FONT=ff(800)+ff(600)
Y,N,N2='#d4aa00','#021b3a','#0a3063'
# shirt drawn fresh: the original one is hidden under the lettering
SHIRT=f'<path d="M236 650 L246 633 L318 639 C332 672 388 672 398 626 L487 611 L478 664 C486 700 482 760 470 840 L262 840 C256 780 252 720 250 690 Z" fill="{N}"/>'
WIDE=f'<path d="M318 632 C255 640 205 664 178 760 L178 900 L596 900 L596 760 C572 668 505 630 398 622 Z" fill="{N}"/>'
COLLAR=f'<path d="M310 636 C326 682 392 684 408 624" fill="none" stroke="{N2}" stroke-width="13"/>'
PERSON=f'<image href="{P}" x="0" y="0" width="972" height="981"/>'
HEADCLIP='<clipPath id="h"><path d="M170 190H600V418L578 420V540L530 566 478 606 396 628 390 664H322L318 632 240 590 170 520Z"/></clipPath>'
# new key (original drawing): bow, hole, straight blade with three bites
KEY=f'<g transform="translate(191 727) rotate(11)"><path fill="{N}" fill-rule="evenodd" d="M0-47a47 47 0 0 1 22 88.5V58l-9 9 9 10v14l-10 10 10 10v16l-8 9 8 10v24L4 178l-22-12V41.500A47 47 0 0 1 0-47ZM3-27a12.500 12.500 0 1 0 .01 0Z"/><path d="M-6 62v92" stroke="{Y}" stroke-width="3.500" stroke-linecap="round"/></g>'
def svg(vb,body,w,h=None,defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h or w}" viewBox="{vb}"><defs>{HEADCLIP}{defs}</defs>{body}</svg>'
# 1 full logo
PAD=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><circle r="34" fill="{N}"/><path d="M-9.500-4v-8a9.500 9.500 0 0 1 19 0v8" fill="none" stroke="{Y}" stroke-width="5.500"/><rect x="-18" y="-5" width="36" height="25" rx="4" fill="{Y}"/><path d="M0 1.500a4 4 0 0 1 2 7.500l1.300 6h-6.600l1.300-6a4 4 0 0 1 2-7.500Z" fill="{N}"/></g>'
ARC='<clipPath id="fist"><path d="M150 590H215L240 640 246 722H140V640Z"/></clipPath>'+'<path id="a" d="M140 497A342 342 0 0 1 824 497"/>'
ORIG='data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(ROOT,'assets','logo.jpg'),'rb').read()).decode()
FULL=f'''<image href="{ORIG}" width="972" height="981"/><rect width="972" height="3" fill="{Y}"/>
<path d="M139 676L160 662 246 690 249 712 247 752 244 910H136V770Z" fill="{Y}"/>{KEY}<path d="M168 632L214 622 236 655 208 702 176 660Z" fill="#dd9c66"/><g clip-path="url(#fist)">{PERSON}</g>'''
def face(bg=True,ring=0,cx=385,cy=452,r=258,square=False):
    vb=f'{cx-r} {cy-r} {2*r} {2*r}'
    clip=f'<clipPath id="c"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    inner=(f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="{Y}"/>' if bg else '')+f'{WIDE}{COLLAR}<g clip-path="url(#h)">{PERSON}</g>'
    body=inner if square else f'<g clip-path="url(#c)">{inner}</g>'
    if ring: body+=f'<circle cx="{cx}" cy="{cy}" r="{r-ring/2}" fill="none" stroke="{N}" stroke-width="{ring}"/>'
    return vb,body,clip
LOCK=lambda bg,fg,k:f'{bg}<path d="M172 232v-58a84 84 0 0 1 168 0v58" fill="none" stroke="{fg}" stroke-width="46"/><rect x="100" y="222" width="312" height="214" rx="30" fill="{fg}"/><path d="M256 270a34 34 0 0 1 17 63.500l11 52h-56l11-52A34 34 0 0 1 256 270Z" fill="{k}"/>'
items={}
items['badge']=svg('0 0 972 981'.replace('981','972'),f'<g transform="translate(0 -4)">{FULL}<rect y="975" width="972" height="10" fill="{Y}"/></g>',1280,defs=ARC)
vb,b,c=face(); items['head']=svg(vb,b,1024,defs=c)
vb,b,c=face(ring=16,r=264); items['head-ring']=svg(vb,b,1024,defs=c)
vb,b,c=face(square=True,r=300,cy=470); items['app']=svg(vb,b,1024,defs=c)
vb,b,c=face(r=232,cy=436); items['fav-face']=svg(vb,b,1024,defs=c)
items['fav-lock']=svg('0 0 512 512',LOCK(f'<circle cx="256" cy="256" r="256" fill="{Y}"/>',N,Y).replace('<path d="M172','<g transform="translate(46 50) scale(.82)"><path d="M172')+'</g>',1024)
MAS=f'<g>{WIDE.replace("M318 632 C255 640 205 664 178 760 L178 900 L596 900 L596 760 C572 668 505 630 398 622 Z","M236 650 L246 633 L318 639 C332 672 388 672 398 626 L487 611 L476 664 C492 720 496 790 496 900 L250 900 C250 800 248 720 246 690 Z")}{COLLAR}{KEY}<path d="M168 632L214 622 236 655 208 702 176 660Z" fill="#dd9c66"/>{PERSON}</g>'
items['mascot']=svg('130 205 640 700',MAS,1024,1120)
# mascot without the key, cropped at the chest: stands on the bottom edge of yellow sections
WAVE=f'<path d="M318 632C262 640 226 660 214 700 204 750 202 820 202 900H500C500 800 496 720 478 664L487 611 398 622Z" fill="{N}"/>{COLLAR}<g clip-path="url(#nofist)">{PERSON}</g>'
items['wave']=svg('180 212 590 560',WAVE,1180,1120,defs='<clipPath id="nofist"><path d="M170 190H800V700H476L480 618 398 628 392 668H322L318 632 250 590H170Z"/></clipPath>')


def export():
    from PIL import Image
    M=lambda k:Image.open(os.path.join(HERE,f"logo-{k}-{V}.png"))
    I=lambda n:os.path.join(ROOT,"assets","img",n)
    def w(k,n,px,h=None,**o):
        im=M(k).convert("RGBA").resize((px,h or px),Image.LANCZOS)
        (im.convert("RGB") if n.endswith(".jpg") else im).save(I(n),**({"quality":88,"method":6} if n.endswith(".webp") else {"quality":88,"optimize":True}|o if n.endswith(".jpg") else {"optimize":True}))
    for px in (60,120,180): w("head",f"logo-head-{V}-{px}.webp",px)
    w("head",f"logo-head-{V}-120.png",120)
    for px in (320,640): w("badge",f"logo-badge-{V}-{px}.webp",px)
    w("badge",f"logo-badge-{V}-640.jpg",640)
    w("app",f"apple-touch-icon-{V}.png",180); w("app",f"icon-{V}-192.png",192); w("app",f"icon-{V}-512.png",512)
    w("fav-face",f"favicon-{V}-32.png",32); w("fav-face",f"favicon-{V}-96.png",96)
    for px in (240,480): w("wave",f"mascot-{V}-{px}.webp",px,round(px*560/590))
    # .ico holds one picture per size: padlock at 16px (a face is mush there), face from 32px up
    f=lambda k,n:M(k).convert("RGBA").resize((n,n),Image.LANCZOS)
    for out in (I(f"favicon-{V}.ico"),os.path.join(ROOT,"favicon.ico")):
        f("fav-face",48).save(out,format="ICO",sizes=[(16,16),(32,32),(48,48)],append_images=[f("fav-lock",16),f("fav-face",32)])


if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome'); pg=b.new_page(viewport={'width':1400,'height':1400})
        for k,s in items.items():
            pg.set_content(f'<style>{FONT}body{{margin:0;background:transparent}}svg{{display:block}}</style>{s}'); pg.wait_for_timeout(250)
            pg.locator('svg').screenshot(path=os.path.join(HERE,f'logo-{k}-{V}.png'),omit_background=True)
        b.close()
    export()
