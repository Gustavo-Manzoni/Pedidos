import zlib, struct, os
PAL = {'.':(0,0,0,0),'K':(42,23,16,255),'R':(138,59,28,255),'r':(184,86,42,255),
       'D':(92,36,16,255),'W':(242,230,201,255),'Y':(232,194,74,255),'y':(247,220,122,255)}
BASE = [
"................",
"................",
"...........K...K",
"............K.K.",
"............KKK.",
"..KKKK.....KRRRK",
".KRRrRK.KKKKRRWK",
"KRRrRRK.KRRKRRRK",
"KRRRRRK.KRRKRRKK",
".KRDDRK.KRRKKKK.",
"..KKKK..KKK.....",
]
LEGS_A = ["......K..K..K...",".....K...K...K..","....K....K....K."]
LEGS_B = [".......K.K.K....","......K..K..K...",".....K...K....K."]
BLANK = "."*16
def frame(legs, carry):
    rows = BASE + legs + [BLANK, BLANK]
    rows = [BLANK] + rows[:-1]            # empurra 1px p/ baixo (pes no row 14)
    if carry:                              # grao nas costas
        g = {3:(3,"KK"),4:(2,"KYyK"),5:(2,"KYYK")}
        for r,(c,s) in g.items():
            rows[r] = rows[r][:c]+s+rows[r][c+len(s):]
    assert len(rows)==16 and all(len(r)==16 for r in rows)
    return rows
def png(path, px, w, h):
    raw = b''.join(b'\x00'+bytes(sum((list(px[y][x]) for x in range(w)),[])) for y in range(h))
    def ch(t,d): c=struct.pack('>I',len(d))+t+d; return c+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
frames = {'walk_a':frame(LEGS_A,0),'walk_b':frame(LEGS_B,0),'carry_a':frame(LEGS_A,1),'carry_b':frame(LEGS_B,1)}
out = os.path.dirname(os.path.abspath(__file__))
names = list(frames)
sheet = [[PAL[frames[n][y][x%16]] for x in range(16*len(names)) for n in [names[x//16]]] for y in range(16)]
png(f"{out}/ant_sheet.png", sheet, 16*len(names), 16)
S=12; bg=(214,200,160,255)
big=[[ (lambda p: p if p[3] else bg)(sheet[y//S][x//S]) for x in range(16*len(names)*S)] for y in range(16*S)]
png(f"{out}/ant_sheet_preview_x12.png", big, 16*len(names)*S, 16*S)
for n,f in frames.items():
    print(n); print('\n'.join(f)); print()
