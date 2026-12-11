from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

S = 3
im = Image.new('RGB', (1024*S, 1024*S))
d = ImageDraw.Draw(im)
INK = '#142e48'
def box(b, fill, radius=0, outline=None, w=5):
    b = tuple(int(v*S) for v in b)
    if radius: d.rounded_rectangle(b, radius*S, fill, outline, w*S)
    else: d.rectangle(b, fill, outline, w*S)
def poly(p, fill, outline=INK, w=5):
    p = [(int(x*S), int(y*S)) for x,y in p]
    d.polygon(p, fill)
    if outline: d.line(p+[p[0]], fill=outline, width=w*S, joint='curve')
def line(p, fill=INK, w=5):
    d.line([(int(x*S), int(y*S)) for x,y in p], fill=fill, width=w*S, joint='curve')
def ellipse(b, fill, outline=None, w=5):
    d.ellipse(tuple(int(x*S) for x in b), fill, outline, w*S)
def curve(p, fill=INK, w=5):
    pts=[]
    for i in range(61):
        t=i/60; u=1-t
        pts.append((u**3*p[0][0]+3*u*u*t*p[1][0]+3*u*t*t*p[2][0]+t**3*p[3][0],u**3*p[0][1]+3*u*u*t*p[1][1]+3*u*t*t*p[2][1]+t**3*p[3][1]))
    line(pts,fill,w)
def text(x,y,s,size,fill):
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size*S)
    d.text((x*S,y*S),s,font=font,fill=fill,anchor='mm')
def star(x,y,r=12,c='#fff4b0'):
    poly([(x,y-r),(x+3,y-3),(x+r,y),(x+3,y+3),(x,y+r),(x-3,y+3),(x-r,y),(x-3,y-3)],c,None)
def glasses(x,y,w=88):
    box((x,y,x+w*.45,y+29),'#112238',9)
    box((x+w*.55,y,x+w,y+29),'#112238',9)
    line([(x+w*.4,y+8),(x+w*.6,y+8)],'#112238',7)
    line([(x+9,y+6),(x+20,y+6)],'#739caf',3)
    line([(x+w*.65,y+6),(x+w*.77,y+6)],'#739caf',3)

# The open refrigerator is the only light in the sleeping kitchen.
for y in range(1024):
    t=y/1024
    box((0,y,1024,y+1),(int(10+8*t),int(20+13*t),int(42+15*t)),w=0)
box((65,51,961,979),'#071528',62)
box((84,65,941,959),'#42677d',49, '#0b1d31',8)
box((105,84,917,933),'#b3e2e7',33, '#628b9c',6)
# Back wall glow and depth.
for y in range(110,891):
    t=(y-110)/781
    box((137,y,886,y+1),(int(172-77*t),int(224-64*t),int(230-54*t)),w=0)
poly([(106,112),(158,153),(158,852),(107,918)],'#c6eff1',None)
poly([(886,148),(916,113),(916,919),(872,850)],'#6797ac',None)
poly([(108,916),(158,851),(872,851),(915,916)],'#a8d9df',None)
# Bulb cone, softened into the back wall.
glow=Image.new('RGBA',im.size); gd=ImageDraw.Draw(glow)
gd.polygon([(780*S,132*S),(525*S,630*S),(894*S,630*S)],fill=(229,255,238,35))
glow=glow.filter(ImageFilter.GaussianBlur(24*S)); im=Image.alpha_composite(im.convert('RGBA'),glow).convert('RGB'); d=ImageDraw.Draw(im)
# A soft pool of bulb light makes the cold interior feel awake at night.
halo = Image.new('RGBA', im.size)
hd = ImageDraw.Draw(halo)
hd.ellipse((684*S, 78*S, 917*S, 258*S), fill=(247,255,199,105))
halo = halo.filter(ImageFilter.GaussianBlur(33*S))
im = Image.alpha_composite(im.convert('RGBA'), halo).convert('RGB')
d = ImageDraw.Draw(im)
box((760,105,851,146),'#597f90',18)
ellipse((768,114,843,151),'#fffbd0')
ellipse((782,120,829,139),'#ffffff')
# Glass shelves and sleepy bottles.
for x,h,c in [(179,76,'#598b9a'),(234,99,'#629b9f'),(290,66,'#568d99'),(824,74,'#5a8b98')]:
    box((x,315-h,x+32,315),c,8)
    box((x+6,307-h,x+26,322-h),'#436d83',3)
    line([(x+8,291-h),(x+8,304)],'#8db9bd',3)
for y in [327,584]:
    poly([(149,y),(882,y),(892,y+15),(144,y+15)],'#b5e8e9','#669fae',3)
    line([(152,y+2),(881,y+2)],'#e0ffff',3)
# Clock: three o'clock.
ellipse((186,143,291,248),'#6497a4',INK,4)
ellipse((195,152,282,239),'#e1f7ed',INK,3)
for a in range(0,360,30):
    r=math.radians(a)
    line([(238+34*math.sin(r),195-34*math.cos(r)),(238+39*math.sin(r),195-39*math.cos(r))],INK,3)
line([(238,165),(238,195),(262,195)],INK,6)
ellipse((233,190,243,200),INK)
# Orange disco ball with peel facets, a leaf, and party light.
line([(700,148),(700,203)],'#294b64',4)
ellipse((643,201,759,317),'#fb9d3f',INK,5)
for p,c in [([(650,236),(674,217),(691,242),(667,257)],'#ffd371'), ([(694,210),(721,211),(729,239),(700,239)],'#ffc15a'), ([(735,242),(752,249),(748,276),(724,268)],'#e77836'), ([(675,263),(703,248),(720,274),(697,289)],'#ffda77'), ([(657,279),(682,288),(679,305),(663,298)],'#d87a39'), ([(706,294),(731,282),(737,299),(712,311)],'#e78535')]: poly(p,c,None)
curve([(704,208),(706,181),(734,182),(739,191)],'#346d63',7)
star(643,212,15); star(768,288,11)
for x,y,r,c in [(606,337,10,'#98c6b3'),(793,362,13,'#d2b693'),(849,464,8,'#b59da9'),(620,475,9,'#badbc0'),(740,343,7,'#c6b4aa')]: ellipse((x-r,y-r,x+r,y+r),c)
# Background guests, large simple dancing silhouettes.
# Pickle.
curve([(802,455),(826,445),(835,419),(841,415)],INK,7)
curve([(764,448),(747,443),(741,428),(736,424)],INK,7)
box((759,393,808,530),'#659b70',24,INK,4)
for x,y in [(774,410),(791,457),(775,494)]: line([(x,y),(x+3,y+7)],'#3d745d',4)
ellipse((771,433,778,441),INK); ellipse((790,433,797,441),INK)
curve([(777,453),(781,462),(788,462),(792,452)],INK,3)
line([(770,527),(765,548),(753,551)],INK,6); line([(793,527),(804,547),(816,543)],INK,6)
# Egg.
curve([(702,458),(728,445),(716,425),(723,419)],INK,6)
curve([(658,463),(645,454),(636,439),(626,446)],INK,6)
ellipse((655,408,708,525),'#e9edce',INK,4)
ellipse((665,452,672,461),INK); ellipse((689,452,696,461),INK)
curve([(676,475),(681,481),(687,481),(691,472)],INK,3)
line([(672,522),(663,543),(653,540)],INK,5); line([(692,523),(704,540),(716,537)],INK,5)
# Cheese DJ and deck on shelf.
poly([(540,462),(582,418),(624,449),(624,518),(540,518)],'#e9b653',INK,4)
poly([(540,462),(582,418),(624,449)],'#f8d87b',INK,4)
for x,y,r in [(557,482,8),(599,468,6),(607,501,8)]: ellipse((x-r,y-r,x+r,y+r),'#bb823b')
glasses(555,448,53)
line([(541,489),(527,515),(548,529)],INK,6); line([(623,486),(639,516),(613,527)],INK,6)
box((529,526,639,561),'#36586c',6,INK,4)
ellipse((542,530,583,551),'#102c46'); ellipse((591,530,629,551),'#102c46')
for x,y in [(833,373),(615,390)]:
    line([(x,y),(x,y-26),(x+17,y-31),(x+17,y-7)],INK,4)
    ellipse((x-8,y-3,x+2,y+4),INK); ellipse((x+9,y-10,x+19,y-3),INK)
# Foreground shelf shadows.
ellipse((242,846,570,893),'#5e95a5')
ellipse((642,839,868,877),'#689aa7')
# Milk bouncer, big shoes and carton.
line([(345,793),(341,852)],INK,16); line([(455,796),(469,852)],INK,16)
box((303,839,354,869),'#12293e',13); box((456,839,512,869),'#12293e',13)
poly([(284,464),(334,373),(450,373),(511,451),(511,798),(290,798)],'#eaf7ee',INK,8)
poly([(450,373),(511,451),(511,798),(467,776),(467,461)],'#8ec7dc',INK,6)
poly([(284,464),(334,373),(450,373),(400,463)],'#a6d7e5',INK,6)
poly([(334,373),(334,351),(450,351),(450,373)],'#e0f5f0',INK,6)
line([(341,362),(441,362)],'#7eacc0',3)
box((296,655,464,783),'#4489b3',0)
poly([(297,655),(336,672),(378,651),(421,673),(464,650),(464,693),(297,693)],'#74b3ce',None)
text(381,728,'MILK',41,'#ecffff')
glasses(315,488,133)
line([(351,550),(411,550)],INK,7)
poly([(368,584),(387,594),(368,605)],INK,None); poly([(406,584),(387,594),(406,605)],INK,None)
ellipse((383,589,393,600),INK)
# One arm on hip, one unmistakable STOP palm.
curve([(299,586),(242,607),(255,679),(297,681)],INK,17)
curve([(493,614),(537,635),(560,596),(575,573)],INK,19)
curve([(493,614),(537,635),(560,596),(575,573)],'#d4eeeb',10)
# Hand has separated stout fingers and a broad palm.
poly([(555,585),(544,566),(533,555),(535,545),(545,541),(559,552),(557,503),(563,494),(572,496),(576,536),(580,486),(587,480),(595,485),(595,536),(602,493),(610,490),(616,498),(611,543),(622,514),(632,511),(638,519),(626,558),(617,583),(599,598),(574,598)],'#edf9eb',INK,6)
line([(576,557),(595,552),(607,563)],'#8eb4bb',4)
# Yogurt sneaks in from the right. Foil peeled up like a silver wig.
line([(726,801),(713,842),(690,848)],INK,11)
line([(797,795),(814,829),(841,826)],INK,11)
curve([(681,713),(648,701),(639,728),(650,742)],INK,11)
curve([(829,707),(858,722),(861,755),(846,762)],INK,10)
poly([(668,652),(843,628),(825,796),(716,817)],'#f4a3bb',INK,7)
poly([(678,685),(837,663),(829,720),(692,743)],'#ffe6e1',None)
poly([(703,763),(828,746),(825,796),(716,817)],'#d96594',None)
# Broad elliptical lid and folded foil.
ellipse((661,618,849,669),'#f3eee0',INK,6)
poly([(748,628),(774,573),(827,558),(843,572),(836,632)],'#bfd4da',INK,5)
poly([(762,617),(782,584),(822,570),(804,606)],'#edf8f4',None)
line([(810,589),(823,620)],'#88aab6',3)
glasses(698,681,111)
# Guilty crooked grin visible below the theatrical moustache.
curve([(737,749),(761,777),(788,765),(797,745)],INK,6)
poly([(749,754),(775,758),(789,750),(780,764),(764,766)],'#fff7dc',None)
# Fake moustache lobes with exaggerated curled ends.
poly([(755,725),(742,714),(730,719),(719,731),(706,728),(710,740),(727,748),(744,744),(755,736),(766,743),(785,742),(799,730),(799,718),(786,725),(775,718),(763,717)],'#17283a',None)
# The glued-on disguise has silly waxed curls that survive at thumbnail size.
curve([(719,737),(700,747),(689,729),(696,721)],'#17283a',8)
curve([(786,735),(806,741),(817,722),(807,719)],'#17283a',8)
for x,y,r in [(706,777,14),(801,778,13),(815,668,10)]:
    ellipse((x-r,y-r,x+r,y+r),'#779f45',INK,2)
    ellipse((x-3,y-4,x+2,y+1),'#b0be59')
    ellipse((x+r-3,y-7,x+r+4,y+1),'#779f45',INK,1)
# Spoiled smell curls and two flies.
for x,y in [(855,597),(880,655)]:
    curve([(x,y),(x-20,y-15),(x+18,y-28),(x-1,y-44)],'#668348',7)
for x,y in [(867,565),(654,606)]:
    ellipse((x-10,y-10,x,y),'#cce4dd',INK,2)
    ellipse((x,y-10,x+10,y),'#cce4dd',INK,2)
    ellipse((x-4,y-2,x+4,y+7),INK)
# Velvet rope: the bright continuous barrier between guest and party.
# Gold posts stand clear of the characters, rope hangs between them.
for x,y in [(559,726),(868,782)]:
    ellipse((x-30,y+133,x+30,y+149),'#344d5f')
    box((x-7,y+14,x+7,y+134),'#c08b45',6,INK,3)
    line([(x-2,y+25),(x-2,y+123)],'#f5d78a',4)
    ellipse((x-18,y-17,x+18,y+19),'#f0c86d',INK,4)
    ellipse((x-9,y-10,x,y-2),'#fff2b9')
curve([(560,742),(646,820),(754,826),(867,796)],INK,23)
curve([(560,739),(646,817),(754,823),(867,793)],'#a92f59',16)
curve([(561,735),(646,811),(754,817),(866,789)],'#f3667d',5)
# Frame lips make the stage visibly a refrigerator shelf.
poly([(111,913),(912,913),(912,935),(109,935)],'#406b83',None)
line([(118,915),(904,915)],'#e2ffff',6)
box((50,190,80,800),'#162b43',12,'#446279',3)
line([(939,149),(939,878)],'#6a90a2',5)
# Export the antialiased original to preserve the smooth bulb glow.
im=im.resize((1024,1024),Image.Resampling.LANCZOS)
im.save('entry.png', optimize=True)
