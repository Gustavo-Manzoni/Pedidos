import zlib, struct, os
PAL = {'.':(0,0,0,0),'K':(36,18,10,255),'D':(74,29,14,255),'B':(122,49,24,255),
       'L':(176,80,42,255),'H':(217,122,62,255),'E':(244,232,198,255)}
ANT = [
"................",
"................",
"................",
"..............KK",
".............K.K",
"............K.K.",
"............LBB.",
".LLBB...LB.BLEB.",
"HLBBBD.LBB.BBBD.",
"LBBBBDDBBDDDBBDK",
"BBBBDD.BDD..DDKK",
".BBDD..KKK......",
"..DD..K.K.K.....",
".....K..K..K....",
".....K..K...K...",
"................",
]
assert len(ANT)==16 and all(len(r)==16 for r in ANT)
def png(path, px, w, h):
    raw = b''.join(b'\x00'+bytes(sum((list(px[y][x]) for x in range(w)),[])) for y in range(h))
    def ch(t,d): c=struct.pack('>I',len(d))+t+d; return c+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
out = os.path.dirname(os.path.abspath(__file__))
px = [[PAL[c] for c in r] for r in ANT]
png(f"{out}/ant.png", px, 16, 16)
S=24; bg=(200,184,140,255)
png(f"{out}/ant_x24.png", [[(px[y//S][x//S] if px[y//S][x//S][3] else bg) for x in range(16*S)] for y in range(16*S)], 16*S, 16*S)
