from PIL import Image
P={'A':(42,30,36),'B':(230,80,70),'C':(255,96,84),'D':(255,255,255),'E':(184,64,56),'F':(161,56,49),'G':(92,58,40),'H':(255,214,178),'J':(255,150,150),'K':(170,70,70),'L':(234,176,140),'M':(70,140,220),'N':(80,170,230),'O':(59,119,187),'P':(60,80,130),'Q':(48,64,104),'R':(250,250,250),'S':(130,130,140)}
S=[
"..............................",
"..........AAAAAAA.............",
"........AABBBBBBBAA...........",
".......ABBBBBCCBBBBA..........",
"......ABBBBBBBBBBBBBA.........",
"......ABBBBBBBBDDDBBA.........",
"......ABBBBBBBBDBBDBA.........",
"......ABBBBBBBBBBBBBBAAAAA....",
".....AEEEEEEEEEEEEEEFFFFFFA...",
".....AGGGGGGGGHHHHHAAAAAAA....",
".....AGGGGGGGHHHHHHHHA........",
".....AGGGGGGHHHHHHAHHA........",
".....AGGGGGGHHHHHHAHHHA.......",
".....AGGGGGHHHHHHHHHHHA.......",
".....AGGGGGHJJHHHHHHHA........",
"......AGGGGHHHHHHHHKHA........",
"......AGGGGHHHHHHHHHA.........",
".......AGGGHHHHHHHHA..........",
"........AAAHHHHHHAA...........",
"..........ALLLLLA.............",
".........AMMMMMMMA............",
"........AMMMMMMMMMA...........",
"........AMMMMMMHHHA...........",
"........AMMMMMMHHHA...........",
"........AMMMMMMMMMA...........",
"........AMMMMMMMMMA...........",
"........AOOOOOOOOOA...........",
"........APPPPPPPPPA...........",
".......APPPPAAPPPPPA..........",
"......APPPPA..APPPPA..........",
".....APPPPA....APPPPA.........",
"....APPPPA......APPPPA........",
"...ARRRRRA......ARRRRRA.......",
"...AAAAAAA......AAAAAAA.......",
"..............................",
"..............................",
]
S2=[r for r in S]
S2[28]=".......APPPPPPPPPPA..........."
S2[29]=".......APPPPAPPPPA............"
S2[30]=".......APPPPAPPPPA............"
S2[31]="......APPPPA.APPPPA..........."
S2[32]=".....ARRRRRA.ARRRRRA.........."
S2[33]=".....AAAAAAA.AAAAAAA.........."
def mk(rows):
    im=Image.new('RGBA',(30,36))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.':im.putpixel((x,y),P[c]+(255,))
    return im
mk(S).save('side1.png');mk(S2).save('side2.png')
mk(S).resize((240,288),Image.NEAREST).save('side_big.png')
