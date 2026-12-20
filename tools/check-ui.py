#!/usr/bin/env python3
"""UI checks for the Components library. Run before every commit that touches c/, r/ or index.html.

    python3 tools/check-ui.py          report problems, exit 1 if any
    python3 tools/check-ui.py --fix    also apply the two safe automatic fixes:
                                       hover rules gated behind a fine pointer, and 44px touch hit areas

The rules behind each check are in DESIGN.md.
"""
import re,glob,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
import re,sys
HM='@media (hover:hover) and (pointer:fine)'
def split_sel(s):
    out=[];d=0;cur=''
    for ch in s:
        if ch in '([':d+=1
        elif ch in ')]':d-=1
        if ch==',' and d==0: out.append(cur);cur=''
        else: cur+=ch
    out.append(cur);return [x.strip() for x in out if x.strip()]
def match_brace(css,i):
    d=0
    while i<len(css):
        c=css[i]
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if d==0:return i
        elif c=='"' or c=="'":
            j=css.index(c,i+1);i=j
        i+=1
    raise ValueError('unbalanced')
def fix(css,in_hover=False):
    out=[];i=0;n=0
    while i<len(css):
        j=css.find('{',i)
        if j<0: out.append(css[i:]);break
        # comments before
        pre=css[i:j]
        k=match_brace(css,j)
        head=pre;body=css[j+1:k]
        stripped=head.strip()
        lead=head[:len(head)-len(head.lstrip())]
        # handle comments inside head
        cm=''
        while stripped.startswith('/*'):
            e=stripped.index('*/')+2;cm+=stripped[:e];stripped=stripped[e:].lstrip()
        if stripped.startswith('@media') or stripped.startswith('@supports') or stripped.startswith('@layer') or stripped.startswith('@container'):
            inner_h=in_hover or bool(re.search(r'hover:\s*hover',stripped))
            nb,c=fix(body,inner_h);n+=c
            out.append(head+'{'+nb+'}')
        elif stripped.startswith('@'):
            out.append(head+'{'+body+'}')
        else:
            sels=split_sel(stripped)
            hv=[s for s in sels if ':hover' in s and not re.search(r':(?:not|is|where|has)\([^)]*:hover',s)]
            if hv and not in_hover:
                rest=[s for s in sels if s not in hv]
                n+=1
                block=f'{HM}{{{",".join(hv)}{{{body}}}}}'
                if rest: out.append(f'{lead}{cm}{",".join(rest)}{{{body}}}{block}')
                else: out.append(f'{lead}{cm}{block}')
            else:
                out.append(head+'{'+body+'}')
        i=k+1
    return ''.join(out),n
def fix_doc(t,is_css):
    if is_css:
        return fix(t)
    tot=0
    def rep(m):
        nonlocal tot
        b,c=fix(m.group(2));tot+=c;return m.group(1)+b+m.group(3)
    t=re.sub(r'(<style[^>]*>)(.*?)(</style>)',rep,t,flags=re.S)
    return t,tot
def process(css):
    added=[]
    for m in re.finditer(r'(?:^|[}\n])([^{}@]+)\{([^{}]*)\}',css):
        sel=m.group(1).strip();body=m.group(2)
        if ',' in sel or ':' in sel or '[' in sel: continue
        h=re.search(r'(?:^|;)height:(\d+)px',body)
        if not h or 'cursor:pointer' not in body: continue
        n=int(h.group(1))
        if n>=44 or n<18: continue
        if re.search(re.escape(sel)+r'::(?:before|after)',css): continue
        pos=re.search(r'(?:^|;)position:(\w+)',body)
        v=(44-n)//2
        rule=(f'{sel}{{position:relative}}' if not pos else '')+f'{sel}::before{{content:"";position:absolute;inset:-{v}px -4px}}'
        added.append((sel,n,rule))
    return added

def styles(t,f): return t if f.endswith('.css') else '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',t,re.S))
def strip_media(css,q):
    out=[];i=0
    while True:
        m=re.search(r'@media[^{]*'+q+r'[^{]*\{',css[i:])
        if not m: out.append(css[i:]);break
        s=i+m.start();out.append(css[i:s]);j=i+m.end();d=1
        while d:
            d+={'{':1,'}':-1}.get(css[j],0);j+=1
        i=j
    return ''.join(out)
def check(f):
    t=open(f,encoding='utf-8').read();css=styles(t,f);p=[]
    if re.search(r'transition:\s*all\b',css): p.append('transition: all (name the properties)')
    if re.search(r'\bease-in\b(?!-out)',css): p.append('ease-in on UI motion (use var(--out))')
    for m in re.finditer(r'([^{}]*)\{[^}]*(?:scale\(0\)|scale:0[;}])',css):
        if 'keyframes' not in m.group(1) and '%' not in m.group(1): p.append(f'starts from scale 0: {m.group(1).strip()[-40:]} (start at .5 to .95 with opacity 0)')
    if ':hover' in strip_media(css,r'hover:\s*hover'): p.append('hover rule outside @media (hover:hover) and (pointer:fine) (sticks on touch; --fix)')
    odd={s for s in re.findall(r'font(?:-size)?:[^;}]*?\b(\d+)px',css) if int(s)%2}
    if odd: p.append(f'odd font sizes {sorted(odd)} (even sizes only)')
    w={x for x in re.findall(r'font-weight:\s*(\d+)',css)+re.findall(r'font:\s*(\d00)\b',css) if x not in ('400','500')}
    if w: p.append(f'font weights {sorted(w)} (400 and 500 only)')
    if re.search(r'transition|animation',css) and 'prefers-reduced-motion' not in css and not f.endswith('.css'): p.append('no prefers-reduced-motion handling')
    if f.endswith('.css') and re.search(r'transition|animation',css) and 'prefers-reduced-motion' not in css: p.append('no prefers-reduced-motion handling')
    if re.search(r'<input|<textarea',t) and not re.search(r'pointer:\s*coarse[^{]*\{[^@]*font-size:\s*16px',css,re.S) and not re.search(r'(?:input|textarea)[^{}]*\{[^}]*font-size:\s*1[6-9]px',css): p.append('inputs under 16px on touch screens (iOS zooms)')
    for m in re.finditer(r'([^{}]*)\{[^}]*(?<!-)color:\s*var\(--t4\)',css):
        s=m.group(1).strip()
        if not re.search(r'disabled|placeholder|stale|\.out|\.dis|invalid|arrow|\.k\b|kbd|gut|dash|\.o\b',s): p.append(f'--t4 used for readable text: {s[-40:]} (fails 4.5:1; use --t3)')
    for m in re.finditer(r'([^{}]*(?::hover|aria-selected|aria-checked|aria-current|\[data-on\])[^{}]*)\{[^}]*font-weight',css): p.append(f'weight changes with state: {m.group(1).strip()[-40:]} (text reflows; change colour instead)')
    if re.search(r'z-index:\s*(\d{4,})',css): p.append('z-index of 1000+ (use the scale in DESIGN.md)')
    if not f.endswith('.css') and f.startswith('c/'):
        for need,msg in [('text-wrap:balance','headings need text-wrap:balance'),('::selection','missing ::selection colour'),('tap-highlight','missing -webkit-tap-highlight-color'),(':focus-visible','missing :focus-visible ring')]:
            if need not in css: p.append(msg)
    if f.startswith('c/') and ':root[data-theme=light]{' not in css: p.append('no light theme (:root[data-theme=light] block, see DESIGN.md)')
    if f.endswith('.css') and f.startswith('r/') and '[data-theme=light]' not in css: p.append('no light theme (:where([data-theme=light]) block, see DESIGN.md)')
    if re.search(r'rgb\(255 255 255/',css) and f!='index.html': p.append('white alpha hard-coded (use rgb(var(--fg)/a) so it flips in light mode)')
    if f.startswith('c/'):
        if len(re.findall(r'id="log"',t))>1: p.append('two elements with id="log" (say() writes into the first one)')
        if re.search(r"'log'\)|id=\"log\"[^>]*class=\"btn",t): p.append('a button uses the id "log", which say() writes into (rename the button)')
        if '[hidden]{display:none!important}' not in css: p.append('missing [hidden]{display:none!important} (a display rule can show hidden elements)')
        if re.search(r'class="empty',t) and 'empty state: shared' not in t: p.append('empty state without the shared empty-state block (40px round tile, 16px title, 12px line, 8px gaps)')
    if re.search(r'::placeholder\{color:var\(--t[34]\)',css): p.append('placeholder not in --t2 (all placeholders use --t2)')
    if f.endswith('.css'):
        root=re.search(r'^(\.[a-z0-9]+)\{',open(f,encoding='utf-8').read(),re.M)
        if root:
            others=[g for g in glob.glob('r/*/*.css') if g!=f and re.search(r'^'+re.escape(root.group(1))+r'\{',open(g,encoding='utf-8').read(),re.M)]
            if others: p.append(f'root class {root.group(1)} is also used by {others[0]} (two components clash when installed together)')
    if f=='index.html':
        km=re.search(r'const KIND=\{([^}]*)\}',t)
        kinds=set(re.findall(r"kinds:\[([^\]]*)\]",t)) if km else set();known=set(re.findall(r"(\w+):'",km.group(1))) if km else set()
        for k in kinds:
            for x in re.findall(r"'(\w+)'",k):
                if x not in known: p.append(f'changelog kind "{x}" has no label in KIND (shows as "undefined")')
    if f=='index.html': p+=check_need(t)+check_guide(t)
    if f.startswith('c/') and re.search(r'height:(1[89]|2\d|3\d|4[0-3])px[^}]*cursor:pointer',css) and 'pointer:coarse' not in css: p.append('small controls without a touch hit area (--fix)')
    return p
def check_need(t):
    # every component must sit under at least one "I need to..." moment, and every moment must name real components
    ids=re.findall(r"\{id:'([^']+)',cat:",t)
    m=re.search(r'const NEED=\[(.*?)\n\];',t,re.S)
    if not m: return ['no NEED list for the "I need to..." filter']
    named=set(re.findall(r"'([a-z0-9-]+)'",m.group(1)))
    p=[f'component "{i}" has no "I need to..." moment (add its id to at least one list in NEED)' for i in ids if i not in named]
    keys={k for k in re.findall(r"\n \['([a-z]+)',",m.group(1))}
    for x in sorted(named-set(ids)-keys):
        p.append(f'NEED names "{x}", which is not a component in C')
    return p
def check_guide(t):
    # every component needs a quick guide entry (when to use, where it fits, when to skip it)
    ids=re.findall(r"\{id:'([^']+)',cat:",t)
    m=re.search(r'const GUIDE=\{(.*?)\n\};',t,re.S)
    if not m: return ['no GUIDE for the quick guide on component pages']
    have=set(re.findall(r"\n '([a-z0-9-]+)':\[",m.group(1)))
    return [f'component "{i}" has no quick guide (add it to GUIDE: when to use, where it fits, when to skip it)' for i in ids if i not in have]
def main():
    fix='--fix' in sys.argv
    files=sorted(glob.glob('c/*.html'))+['index.html']+sorted(glob.glob('r/*/*.css'))
    bad=0
    for f in files:
        if fix:
            t=open(f,encoding='utf-8').read();nt,_=fix_doc(t,f.endswith('.css'))
            css=styles(nt,f);add=process(css)
            if add:
                block='\n/* touch: small controls keep their look but get a 44px tall hit area */\n@media (pointer:coarse){'+''.join(r for _,_,r in add)+'}\n'
                if f.endswith('.css'): nt=nt.rstrip('\n')+'\n'+block
                else: i=nt.rindex('</style>');nt=nt[:i]+block+nt[i:]
            if nt!=t: open(f,'w',encoding='utf-8').write(nt);print('fixed',f)
        p=check(f)
        if p:
            bad+=1;print(f)
            for x in p: print('  -',x)
    print('ok' if not bad else f'{bad} file(s) need attention');sys.exit(1 if bad else 0)
if __name__=='__main__': main()
