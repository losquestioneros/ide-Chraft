# Coachery-Stuhl in echter Grösse (cm), mit der Kamera des Fotos gezeichnet
import numpy as np
from scipy.optimize import least_squares
F=1400.
# Kopf oben y, Schritt (x,y), tiefster Schuh y, Mitte des Gesässes x   (alles im Mass 1500 x 2000)
P={11:(208,665,1075,1845),12:(215,650,1075,1838),13:(250,695,1103,1895),14:(132,680,1070,1915),15:(225,688,1070,1835),16:(258,885,1103,1900),17:(282,865,1128,1940),18:(288,772,1103,1905),19:(312,725,1112,1930),20:(300,700,1152,1975),21:(297,728,1135,1950),22:(257,735,1110,1935),23:(220,752,1100,1915),24:(290,690,1075,1752)}
class Kam:
    def __init__(s,H,D,p,x0=0): s.H,s.D,s.p,s.x0=H,D,p,x0
    def __call__(s,X,Y,Z):
        c,n=np.cos(s.p),np.sin(s.p);d=s.D-Z;t=d*c+(s.H-Y)*n;u=(Y-s.H)*c+d*n;return 750+F*(X+s.x0)/t,1000-F*u/t,F/t
def kamera(i):
    yh,xc,yc,yf=P[i];zf=62 if i!=24 else 40
    def r(v):
        k=Kam(*v);return [(k(0,135,4)[1]-yh)/8,(k(0,49,9)[1]-yc)/8,(k(0,1,zf)[1]-yf)/12,(v[0]-155)/25,(v[1]-190)/40]
    if i==24:   # Bein angehoben: Kamera aus Kopfgrösse und Nachbarfotos, Winkel aus der Kopfhöhe
        p=least_squares(lambda v:[Kam(101,166,v[0])(0,135,4)[1]-yh],[.25]).x[0];k=Kam(101,166,p);k.x0=(xc-22-750)/k(0,49,9)[2];return k
    v=least_squares(r,[155,190,.4]).x;k=Kam(*v);k.x0=(xc-750)/k(0,49,9)[2];return k
def svg(k,dx=0,kennung='',grad=0):
    """gibt den Stuhl als SVG-Gruppe im Mass des Fotos zurück; dx = seitlich versetzt, in cm; grad = um die eigene Achse gedreht, plus schaut nach rechts"""
    c,n=np.cos(np.radians(grad)),np.sin(np.radians(grad));q=lambda p:k(p[0]*c+p[2]*n+dx,p[1],p[2]*c-p[0]*n);o=[]
    def weg(L): return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b,_ in map(q,L))
    def rohr(L,d):
        L=[np.array(x,float) for x in L];w=np.mean([q(x)[2] for x in L])*d;a=weg(L)
        o.append(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{a}" stroke="#ff8f66" stroke-width="{w:.1f}"/><path d="{a}" transform="translate({w*.23:.1f} {w*.1:.1f})" stroke="#b9512b" stroke-width="{w*.26:.1f}" opacity=".6"/><path d="{a}" transform="translate({-w*.22:.1f} {-w*.13:.1f})" stroke="#ffd2bf" stroke-width="{w*.16:.1f}"/></g>');return w
    T=np.linspace
    def bein(x,z,d):
        # oben leicht eingezogen, unten ausgestellt
        L=[(x*(.80+.20*t**1.6),43*(1-t),z*(.80+.20*t**1.6)) for t in T(0,1,12)];w=rohr(L,d);o.append(f'<path d="{weg(L[-2:])}" fill="none" stroke="#b9512b" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    def bogen(b,h0,h1,z0,z1,d):
        zz=lambda y:z0+(z1-z0)*(y-45)/(h1-45);L=[(b*(.80+.20*t**.7),45+(h0-45)*t,zz(45+(h0-45)*t)) for t in T(0,1,8)]
        L+=[(b*np.cos(a),h0+(h1-h0)*np.sin(a),zz(h0+(h1-h0)*np.sin(a))) for a in T(0,np.pi,40)];L+=[(-x,y,z) for x,y,z in L[:8][::-1]];rohr(L,d)
    kreis=lambda r,y,n=72:[(r*np.cos(a),y,r*np.sin(a)) for a in T(0,2*np.pi,n)]
    ring=lambda a,b:rohr([(16.2*np.cos(t),21.5,16.2*np.sin(t)) for t in T(a,b,30)],2.1)
    bein(-17.5,-18,3.3);bein(17.5,-18,3.3);ring(np.pi,2*np.pi);bogen(10.5,62,75,-15.5,-20,2.7);bogen(18.2,68,88,-16,-24,3.7)
    fl=lambda L,f,x='':o.append(f'<path d="{weg(L)}Z" fill="{f}"{x}/>')
    for y in (42.6,43.4,44.2,45): fl(kreis(20.3,y),'#b9512b')
    fl(kreis(20.6,46),'#ff8f66');g=k(0,46,0)[2];fl(kreis(20.3,46.1),'none',f' stroke="#ffd2bf" stroke-width="{g*.5:.1f}"');fl(kreis(16,46),'#ee7850',f' stroke="#ffd2bf" stroke-width="{g*.45:.1f}"')
    # Geflecht
    a=''
    for s in (-1,1):
        for v in np.arange(-21,21.1,2.6):
            # Gerade x - s*z = v*1.41 im Kreis r=15.6
            e=v/np.sqrt(2)*np.sqrt(2);h=15.6**2-(e**2)/2
            if h>1: h=np.sqrt(h/2);m=(e/2,-s*e/2);a+=weg([(m[0]+h,46,m[1]+s*h),(m[0]-h,46,m[1]-s*h)])
    o.append(f'<path d="{a}" stroke="#ffc0a4" stroke-width="{g*.28:.1f}" fill="none"/>')
    ring(0,np.pi);bein(-18.5,18,3.7);bein(18.5,18,3.7)
    return f'<g{kennung}>'+''.join(o)+'</g>'
if __name__=='__main__':
    for i in P: k=kamera(i);print(i,'Höhe %.0f Abstand %.0f Winkel %.0f°'%(k.H,k.D,np.degrees(k.p)),'px/cm Kopf %.1f Sitz %.1f'%(k(0,125,4)[2],k(0,46,0)[2]),'Kopf %d/%d Schritt %d/%d Fuss %d/%d'%(k(0,135,4)[1],P[i][0],k(0,49,9)[1],P[i][2],k(0,1,62)[1],P[i][3]))
