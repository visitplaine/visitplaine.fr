# -*- coding: utf-8 -*-
# Les pages utiles de Visiter en anglais et en chinois : le français reste la seule version écrite à la main,
# ut/trad.txt et ut/trad-agenda.txt (fr|en|zh) et ut/trad-js.txt (morceaux de programme) donnent les deux autres. Un texte oublié arrête la fabrication.
import re,os
U=os.path.dirname(os.path.abspath(__file__))+'/ut/'
N=lambda s:s.replace('\u00a0',' ').replace('\u202f',' ')
M={}
for f in('trad.txt','trad-agenda.txt'):
  for l in open(U+f,encoding='utf-8').read().split('\n'):
    if l:
      a=l.split('|');assert len(a)==3,l
      assert a[0] not in M or M[a[0]]==a[1:],('deux traductions',a[0]);M[a[0]]=a[1:]
B=[b.strip('\n').split('\n---\n') for b in open(U+'trad-js.txt',encoding='utf-8').read().split('\n===\n')]
VERS=None;PROPRE=set()
def t(s,i,sur=True):
  if not i or not s:return s
  k=N(s)
  if k in M:return M[k][i-1]
  if k.strip() in M:return k.replace(k.strip(),M[k.strip()][i-1])
  if sur and re.search('[A-Za-zÀ-ÿ]',k) and k.strip().rstrip(',.') not in PROPRE:raise SystemExit(f'à traduire : {k!r}')
  return s
def lien(u,i):return VERS(i)(u) if i and u.startswith('/fr/') else u
def html(h,i):
  if not i:return h
  h=re.sub(r'(aria-label|placeholder|alt)="([^"]+)"',lambda m:f'{m[1]}="{t(m[2],i,m[1]!="alt")}"',h)
  h=re.sub(r'>([^<>]+)<',lambda m:'>'+t(m[1],i)+'<',h)
  h=re.sub(r'href="(/fr/[^"]*)"',lambda m:f'href="{lien(m[1],i)}"',h)
  h=re.sub(r'href="tel:0(\d+)"',r'href="tel:+33\1"',h)
  return h.replace('subject=Une%20erreur','subject='+('','A%20mistake','%E5%8F%91%E7%8E%B0%E9%94%99%E8%AF%AF')[i])
def js(s,i):
  if not i:return s
  for b in B:
    assert len(b)==3,b;s=s.replace(b[0],b[i])
  for k in sorted(M,key=len,reverse=True):s=s.replace("'"+k+"'","'"+M[k][i-1]+"'")
  s=re.sub(r"'(/fr/[^'?#]*)",lambda m:"'"+(lien(m[1],i) if m[1]!='/fr/vivre-ici/communes/' else m[1]),s)
  r=[x for x in re.findall(r"'[^'\n]*'|`[^`]*`",re.sub(r'(?m)^//.*$','',s)) if re.search('[éèêàçîôûÉÀ]|(?<![\\w.#-])(le|la|les|des|une|jour|pour|avec|votre|dans|et|du)(?![\\w-])',x)]
  return s,r
