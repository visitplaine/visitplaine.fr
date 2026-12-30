# -*- coding: utf-8 -*-
# La petite carte « Vous partez d'où ? » : la Plaine à sa vraie place entre Lyon et Genève (Paris est seulement indiqué).
import math
def svg(P):
  xy=lambda la,lo:((6378137*lo*math.pi/180-P['x0'])*P['k']+10,(P['y1']-6378137*math.log(math.tan(math.pi/4+la*math.pi/360)))*P['k']+10)
  A=dict(aero=xy(45.7210,5.0811),lyon=xy(45.7606,4.8594),gen=xy(46.2381,6.1090));pe=xy(45.9031,5.1785)
  x0=min(a[0] for a in A.values());x1=max(a[0] for a in A.values());y0=min(a[1] for a in A.values());w=x1-x0;u=w/330
  vb=(x0-w*.16,y0-w*.09,w*1.26,max(P['h'],A['aero'][1])-y0+w*.12);reg=''.join(f'<path d="{d}"/>' for _,d in P['com'])
  def li(k):
    a=A[k];mx,my=(a[0]+pe[0])/2,(a[1]+pe[1])/2;dx,dy=pe[0]-a[0],pe[1]-a[1];c=.16 if k!='gen' else -.16
    return f'<path pathLength="1" d="M{a[0]:.0f} {a[1]:.0f}Q{mx+dy*c:.0f} {my-dx*c:.0f} {pe[0]:.0f} {pe[1]:.0f}"/>'
  N=dict(aero=('Aéroport de Lyon',.35,1.75,'middle'),lyon=('Lyon',-.75,.36,'end'),gen=('Genève',0,-1,'middle'))
  def point(k):
    n,dx,dy,an=N[k];a=A[k];return f'<g data-o="{k}"><circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="{u*4:.0f}"/><text x="{a[0]+dx*u*14:.0f}" y="{a[1]+dy*u*13:.0f}" text-anchor="{an}">{n}</text></g>'
  L=A['lyon'];PX,PY=L[0]+w*.03,A['gen'][1]+w*.02;l2=li('lyon').split('d="M')[1].split('Q')[1].split('"')[0]
  pa=f'<path pathLength="1" d="M{PX:.0f} {PY:.0f}Q{L[0]-w*.045:.0f} {(PY+L[1])/2:.0f} {L[0]:.0f} {L[1]:.0f}Q{l2}"/>'
  s=f'<svg class="ou" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" role="img" aria-label="La Plaine de l’Ain, entre Lyon et Genève"><g class="re">{reg}</g><g class="tj">{pa}{li("lyon")}{li("aero")}{li("gen")}</g><g data-o="paris"><text x="{PX:.0f}" y="{PY-u*10:.0f}" text-anchor="middle">Paris</text></g>{point("aero")}{point("lyon")}{point("gen")}<g class="pe_"><circle cx="{pe[0]:.0f}" cy="{pe[1]:.0f}" r="{u*5:.0f}"/><text x="{pe[0]:.0f}" y="{pe[1]+u*20:.0f}" text-anchor="middle">Pérouges</text></g></svg>'
  return s,vb[2]/350*13.5,vb[2]/700*15
