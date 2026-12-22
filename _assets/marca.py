#!/usr/bin/env python3
"""Marca d'agua padrao do site: simbolo + LUIZ EDUARDO IMOVEIS em branco, 20% de opacidade,
canto inferior esquerdo (altura = 7,2% do menor lado da foto). Usar so em fotos ainda SEM marca.
Uso: python3 _assets/marca.py vl0128 [...]   (idempotente por _assets/marcadas.txt)"""
import os, sys
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M=Image.open(R+'/_assets/marca-branca.png').convert('RGBA')
LST=R+'/_assets/marcadas.txt'
feitas=set(open(LST).read().split('\n')) if os.path.exists(LST) else set()
pastas=sys.argv[1:] or sorted(d for d in os.listdir(R) if os.path.isdir(f'{R}/{d}/fotos'))
n=0
for p in pastas:
    for f in sorted(os.listdir(f'{R}/{p}/fotos')):
        rel=f'{p}/fotos/{f}'
        if rel in feitas or not f.lower().endswith(('.webp','.jpg','.jpeg','.png')): continue
        im=Image.open(f'{R}/{rel}').convert('RGBA')
        h=max(1,round(min(im.size)*.072)); m=M.resize((round(M.width*h/M.height),h),Image.LANCZOS)
        m.putalpha(m.split()[3].point(lambda v:int(v*.20)))
        g=round(im.width*.016); im.alpha_composite(m,(g,im.height-g-h))
        im.convert('RGB').save(f'{R}/{rel}',quality=88)
        feitas.add(rel); n+=1
open(LST,'w').write('\n'.join(sorted(x for x in feitas if x)))
print('marcadas:',n)
