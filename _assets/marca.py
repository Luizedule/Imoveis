#!/usr/bin/env python3
"""Marca d'agua padrao do site: simbolo + LUIZ EDUARDO IMOVEIS em branco, 30% de opacidade,
canto inferior esquerdo (largura = 40% do menor lado da foto). Usar so em fotos ainda SEM marca.
Uso: python3 _assets/marca.py vl0128 [...]   (idempotente por _assets/marcadas.txt)"""
import os, sys
from PIL import Image, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M=Image.open(R+'/_assets/marca-branca.png').convert('RGBA')
LST=R+'/_assets/marcadas.txt'
def marcar(im,op=.30):
    im=im.convert('RGBA'); W,H=im.size
    w=round(min(W,H)*.40); m=M.resize((w,round(M.height*w/M.width)),Image.LANCZOS)
    a=m.split()[3].point(lambda v:int(v*op)); m.putalpha(a)
    g=round(W*.025); x,y=g,H-g-m.height
    k=Image.new('RGBA',m.size,(0,0,0,0)); k.putalpha(a.point(lambda v:int(v*.6)))
    s=Image.new('RGBA',im.size,(0,0,0,0)); s.alpha_composite(k,(x,y))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(max(2,w//90)))); im.alpha_composite(m,(x,y))
    return im.convert('RGB')
def main():
    feitas=set(open(LST).read().split('\n')) if os.path.exists(LST) else set()
    pastas=sys.argv[1:] or sorted(d for d in os.listdir(R) if os.path.isdir(f'{R}/{d}/fotos'))
    n=0
    for p in pastas:
        for f in sorted(os.listdir(f'{R}/{p}/fotos')):
            rel=f'{p}/fotos/{f}'
            if rel in feitas or not f.lower().endswith(('.webp','.jpg','.jpeg','.png')): continue
            marcar(Image.open(f'{R}/{rel}')).save(f'{R}/{rel}',quality=88)
            feitas.add(rel); n+=1
    open(LST,'w').write('\n'.join(sorted(x for x in feitas if x)))
    print('marcadas:',n)
if __name__=='__main__': main()
