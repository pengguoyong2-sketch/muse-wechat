"""Drafting plate for the Blueprint Lab masthead. SPDX-License-Identifier: AGPL-3.0-or-later"""
from math import cos, sin, pi


def plate():
    # A small exploded axonometric assembly with an orthographic detail on the right.
    lines = []
    def path(d, stroke="#99DAFF", fill="none", width=1):
        return f'<path d="{d}" stroke="{stroke}" fill="{fill}" stroke-width="{width}"/>'
    for i in range(0, 361, 12):
        lines.append(f'M{i} 0v156')
    for i in range(0, 157, 12):
        lines.append(f'M0 {i}h360')
    art = '<rect width="360" height="156" fill="#0D3772"/>'+path(''.join(lines),'#1C4983',width=.55)
    art += path("M12 21V12H21M339 12H348V21M348 135V144H339M21 144H12V135M233 12V144",'#5F96CB')
    art += '<g stroke-dasharray="3 4">'+path('M30 78H227M120 8V148M42 42V112M198 42V112M120 16V142','#78AFE0')+'</g>'
    art += path('M34 111L120 145 206 111 120 77Z','#5788C2')
    for layer,offset in enumerate((0,24,48)):
        y=104-offset
        face=('#135099','#147DB7','#C7F0FF')[layer]
        edge=('#469CD6','#75DDFF','#FFFFFF')[layer]
        depth=layer*8
        art+=f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 {depth};0 {depth};0 0;0 0" keyTimes="0;0.12;0.39;0.56;0.85;1" dur="4s" repeatCount="indefinite"/>'
        art+=f'<g transform="translate(120 {y})">'
        art+=path('M-78 0V6L0 36V30Z',edge,'#215299')
        art+=path('M0 30V36L78 6V0Z',edge,'#0A2C60')
        art+=path('M-78 0L0 -30 78 0 0 30Z',edge,face)
        if layer==2:
            art+=path('M-55 0L0 -21 55 0 0 21Z','#5289C4')
            art+=path('M-45 4L-15 -8 13 3 39 -7M-30 10L-9 2 14 11 32 4','#115091',width=1.7)
            art+=path('M-15 -8V-16L1 -22 17 -16V-8L1 -2Z','#114985','#EF733F')
            art+=path('M-15 -16L1 -10 17 -16M1 -10V-2','#FFF2CA')
            for x in (-59,59):
                art+=f'<ellipse cx="{x}" cy="0" rx="4" ry="2" fill="#164681"/>'
        art+='</g></g>'
    art+=path('M121 33L174 17H220M213 14L220 17 213 20M201 101L221 110V129H192','#FFAC78')
    art+='<circle cx="192" cy="129" r="3" fill="#FF9357"/>'
    art+=path('M245 65H336M290 20V110','#588AC5')
    for r in (35,23,10):
        art+=f'<circle cx="290" cy="65" r="{r}" fill="none" stroke="#92C8EE" stroke-width=".8"/>'
    for i in range(32):
        a=i*pi/16
        x,y=cos(a),sin(a)
        length=6 if i%4==0 else 2
        art+=path(f'M{290+38*x:.2f} {65+38*y:.2f}l{length*x:.2f} {length*y:.2f}','#B6E3FF')
    art+='<g><animateTransform attributeName="transform" type="rotate" from="0 290 65" to="360 290 65" dur="4s" repeatCount="indefinite"/>'
    art+=path('M290 65L303 33A35 35 0 0 1 325 65Z','#FF985E','#F68549')
    art+='</g><circle cx="290" cy="65" r="4" fill="#FFFFFF"/>'
    art+=path('M247 121H332M247 136H332M247 125V132M332 125V132','#8FC4F6')
    art+=path(''.join(f'M{252+i*4} 129v{-6 if i%5==0 else -3}' for i in range(20)),'#CDEAFF')
    return ('<section style="line-height:0;background-color:#0D3772">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="156" viewBox="0 0 360 156" style="display:block;width:100%;height:auto" stroke-linejoin="round">'
            +art+'</svg></section>')
