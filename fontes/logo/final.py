import os
L='#F07F1A'; M='#141C47'; W='#FFFFFF'
ROOF='M128,16L246,134H204L128,58L52,134H10Z'
CHIM='M168,34H206V240H168Z'
NL='M50,150H88V240H50Z'
ND='M50,150H100L206,240H156Z'
# small-size cut: chunkier roof, bigger gaps
ROOF_S='M128,12L250,134H196L128,66L60,134H6Z'
CHIM_S='M164,40H210V244H164Z'
NL_S='M46,156H92V244H46Z'; ND_S='M46,156H104L210,244H152Z'
WM=['M0,0H24V100H0Z','M48,0H72V100H48Z','M0,0H26L72,100H46Z',
 ('M0,100L30,0H54L84,100H60L42,40L24,100Z',82),('M24,66H60V84H24Z',82),
 ('M0,0H42A29,29 0 0 1 42,58H24V100H0Z M24,22H40A7,7 0 0 1 40,36H24Z',176,True),('M30,54H56L74,100H48Z',176),
 ('M0,0H40A32,32 0 0 1 72,32V68A32,32 0 0 1 40,100H0Z M24,22H36A12,12 0 0 1 48,34V66A12,12 0 0 1 36,78H24Z',260,True),
 ('M32,0H40A32,32 0 0 1 72,32V68A32,32 0 0 1 40,100H32A32,32 0 0 1 0,68V32A32,32 0 0 1 32,0Z M36,22A12,12 0 0 0 24,34V66A12,12 0 0 0 36,78A12,12 0 0 0 48,66V34A12,12 0 0 0 36,22Z',344,True)]
def wm(fill):
    o=[]
    for p in WM:
        if isinstance(p,str): o.append(f'<path fill="{fill}" d="{p}"/>')
        else:
            d,x=p[0],p[1]; ev=' fill-rule="evenodd"' if len(p)>2 else ''
            o.append(f'<path fill="{fill}"{ev} transform="translate({x} 0)" d="{d}"/>')
    return ''.join(o)  # 414 x 100
# EMPREITEIRO, cap height 26, stem 6
G={
'E':(18,['M0,0H18V6H0Z','M0,0H6V26H0Z','M0,10H15V16H0Z','M0,20H18V26H0Z']),
'M':(24,['M0,0H6V26H0Z','M18,0H24V26H18Z','M0,0H6L15,18H9Z','M24,0H18L9,18H15Z']),
'P':(18,['M0,0H10A8,8 0 0 1 10,16H6V26H0Z M6,5H10A3,3 0 0 1 10,11H6Z']),
'R':(19,['M0,0H10A8,8 0 0 1 10,16H6V26H0Z M6,5H10A3,3 0 0 1 10,11H6Z','M8,14H14L19,26H13Z']),
'I':(6,['M0,0H6V26H0Z']),
'T':(18,['M0,0H18V6H0Z','M6,0H12V26H6Z']),
'O':(18,['M9,0A9,9 0 0 1 18,9V17A9,9 0 0 1 9,26A9,9 0 0 1 0,17V9A9,9 0 0 1 9,0Z M9,6A3,3 0 0 0 6,9V17A3,3 0 0 0 9,20A3,3 0 0 0 12,17V9A3,3 0 0 0 9,6Z']),
}
def sub(word,fill,width):
    ws=sum(G[c][0] for c in word); gap=(width-ws)/(len(word)-1); x=0; o=[]
    for c in word:
        w,ps=G[c]
        for d in ps: o.append(f'<path fill="{fill}" fill-rule="evenodd" transform="translate({x:.2f} 0)" d="{d}"/>')
        x+=w+gap
    return ''.join(o)
def sym(roof,n,small=False):
    R,C,A,B=(ROOF_S,CHIM_S,NL_S,ND_S) if small else (ROOF,CHIM,NL,ND)
    return f'<path fill="{n}" d="{A}"/><path fill="{n}" d="{B}"/><path fill="{roof}" d="{R}"/><path fill="{roof}" d="{C}"/>'
def save(n,vb,body,bg=None):
    b=f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    open(n,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}{body}</svg>')
os.makedirs('final',exist_ok=True)
def horiz(roof,n,word,subc):
    return sym(roof,n)+f'<g transform="translate(292 52) scale(1.08)">{wm(word)}</g><g transform="translate(292 186)">{sub("EMPREITEIRO",subc,447)}</g>'
def stack(roof,n,word,subc):
    return f'<g transform="translate(80 0) scale(1.0)">{sym(roof,n)}</g><g transform="translate(0 282)">{wm(word)}</g><g transform="translate(0 404)">{sub("EMPREITEIRO",subc,414)}</g>'
def selo(frame,roof,n,word,subc):
    return (f'<path fill="{frame}" fill-rule="evenodd" d="M128,4L252,112V252H4V112Z M128,30L232,121V232H24V121Z"/>'
     f'<g transform="translate(83 58) scale(0.35)">{sym(roof,n)}</g>'
     f'<g transform="translate(48 158) scale(0.386)">{wm(word)}</g>'
     f'<g transform="translate(48 204) scale(0.615)">{sub("EMPREITEIRO",subc,260)}</g>')
V=[('cor',L,M,M,M,None),('marinho',L,W,W,'#C4C8E2',M),('laranja',W,M,M,M,L),('preto','#000','#000','#000','#000',None),('branco',W,W,W,W,M)]
for name,roof,n,word,subc,bg in V:
    save(f'final/simbolo-{name}.svg','0 0 256 256',sym(roof,n),bg)
    save(f'final/horizontal-{name}.svg','0 0 760 256',horiz(roof,n,word,subc),bg)
    save(f'final/empilhado-{name}.svg','0 0 414 430',stack(roof,n,word,subc),bg)
    save(f'final/selo-{name}.svg','0 0 256 256',selo(roof if name!='cor' else M,roof,n,word,subc),bg)
save('final/simbolo-pequeno.svg','0 0 256 256',sym('#000','#000',True))
save('final/simbolo-pequeno-cor.svg','0 0 256 256',sym(L,W,True))
