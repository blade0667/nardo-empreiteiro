WM = '''<g id="wm">
<path d="M0,0H24V100H0Z M48,0H72V100H48Z M0,0H26L72,100H46Z"/>
<path transform="translate(82 0)" d="M0,100L30,0H54L84,100H60L42,40L24,100Z M24,66H60V84H24Z"/>
<path transform="translate(176 0)" fill-rule="evenodd" d="M0,0H42A29,29 0 0 1 42,58H24V100H0Z M24,22H40A7,7 0 0 1 40,36H24Z"/>
<path transform="translate(176 0)" d="M30,54H56L74,100H48Z"/>
<path transform="translate(260 0)" fill-rule="evenodd" d="M0,0H40A32,32 0 0 1 72,32V68A32,32 0 0 1 40,100H0Z M24,22H36A12,12 0 0 1 48,34V66A12,12 0 0 1 36,78H24Z"/>
<path transform="translate(344 0)" fill-rule="evenodd" d="M32,0H40A32,32 0 0 1 72,32V68A32,32 0 0 1 40,100H32A32,32 0 0 1 0,68V32A32,32 0 0 1 32,0Z M36,22A12,12 0 0 0 24,34V66A12,12 0 0 0 36,78A12,12 0 0 0 48,66V34A12,12 0 0 0 36,22Z"/>
</g>'''
A = '''<path d="M128,16L246,134H204L128,58L52,134H10Z"/>
<path d="M168,34H206V240H168Z"/>
<path d="M50,150H88V240H50Z"/><path d="M50,150H100L206,240H156Z"/>'''
B = '''<path fill-rule="evenodd" d="M128,10L224,106V146H32V106Z M117,92H139V146H117Z"/>
<path d="M120,146H136V170H120Z"/><rect x="110" y="166" width="36" height="10" rx="3"/>
<rect x="108" y="180" width="40" height="66" rx="20"/>'''
def sym(body,name):
    open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{body}</svg>')
def lock(body,name):
    open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 256">{body}<g transform="translate(296 78) scale(1.08)">{WM}</g></svg>')
sym(A,'a-symbol.svg'); lock(A,'a-lockup.svg')
sym(B,'b-symbol.svg'); lock(B,'b-lockup.svg')
# C: emblem - house badge with mark A inside + wordmark
C = '''<path fill-rule="evenodd" d="M128,6L250,112V250H6V112Z M128,30L230,119V230H26V119Z"/>
<g transform="translate(78 52) scale(0.39)">'''+A+'''</g>
<g transform="translate(46 160) scale(0.396)">'''+WM+'''</g>
<path d="M46,206H210V214H46Z"/>'''
sym(C,'c-symbol.svg')
open('c-lockup.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{C}</svg>')
open('wordmark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 438 120">{WM}</svg>')
