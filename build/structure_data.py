# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
CLOSE="Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture."
UP="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."
FULL="Framing: full body, head to toe inside the frame, front view."
FACE_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, golden lines = tears, magenta lines = symbols such as blush, gloom or trembling, golden arrow = gaze direction, green = glasses, yellow = the character's right arm and hand, red limb with dots = left arm and hand, teal = face center and eye level, gray = outlines."
META = dict(repo="drawing_lab_05", wide=True, series="구조 먼저 그리기 연구실 05 · 콘티 편", short="콘티 편", h1="구조 분해 — 완성된 컷을 콘티로 되돌린다",
 desc="완성된 가로 컷 6장에서 카메라 높이, 인물의 자리, 시선, 진행 방향을 꺼내 콘티로 되돌리고 다시 만듭니다.",
 lead="콘티에서 컷을 만들었다면, 거꾸로 컷에서 콘티를 꺼낼 수도 있습니다. 배경의 선과 시선의 방향을 남기고 나머지를 지우면 컷의 설계가 보입니다.",
 how="그림마다 완성 그림과 구조만을 나란히 놓고, 그 아래에 겹쳐 본 그림을 크게 놓았습니다. 청록 가로 점선은 카메라의 눈높이, 금색 화살표는 시선이나 움직임입니다.",
 note="비율은 그림의 가로와 세로를 100%로 보고 쟀습니다. 옷에 가린 관절은 짐작한 자리입니다.",
 key=[("N","머리"),("RA","오른팔"),("LA","왼팔"),("RL","오른다리"),("LL","왼다리"),("ln","카메라 눈높이와 멀어지는 선"),("sun","시선·움직임"),("out","배경과 소품")],
 guide_en="It is a storyboard map: gray ovals = heads, green = shoulders and hips, yellow = the character's right arm, red = left arm, purple = right leg, blue = left leg, teal lines = perspective lines, dashed teal line = horizon at camera height, golden arrows = gaze or movement direction, gray = background edges.",foot=FT)
def hz(y): return [("line",[(0,y),(1200,y)],"ln",3,"12 9")]
def ar(a,b): return [("line",[a,b],"sun",8,"",True)]
K1=dict(nose=(588,112),neck=(590,150),Rs=(535,172),Ls=(640,172),Re=(508,228),Rw=(528,285),Le=(660,270),Lw=(655,365),Rh=(545,340),Lh=(620,340),Rk=(556,470),Ra=(560,598),Lk=(618,480),La=(632,605))
c1=hz(372)+L("ln",[(588,372),(0,590)],[(588,372),(1200,660)],[(588,372),(300,0)],[(588,372),(940,0)],w=3)+[("body",K1,(588,85,44,60),665)]
def fig(x,top,chin,foot,hw): return [("ell",x,(top+chin)/2,hw,(chin-top)/2)]+L("RL",[(x,chin),(x,foot)],w=6)+L("T",[(x-hw*1.7,chin+hw*.9),(x+hw*1.7,chin+hw*.9)],w=6)
c2=hz(257)+L("ln",[(692,257),(360,560)],[(692,257),(1160,665)],[(692,257),(445,95)],[(692,257),(960,0)],w=3)+[("dot",(692,257),"ln",9)]+fig(263,85,236,675,58)+fig(525,182,246,583,28)+fig(755,225,266,428,17)
K3=dict(nose=(540,130),neck=(490,165),Rs=(452,188),Re=(405,285),Rw=(440,325),Ls=(512,195),Le=(545,288),Lw=(597,272),Rh=(465,315),Lh=(505,315),Rk=(395,480),Ra=(265,560),Lk=(535,480),La=(538,625))
c3=[("body",K3,(505,108,43,48),0)]+P("out","M440,290 Q360,400 240,460 Q300,600 440,607 L585,580 L545,290",w=3)+ar((640,300),(860,300))+P("out","M700,0 L700,495 M890,0 L890,490 M1000,0 L1000,470 M670,505 L1200,640 M760,480 L1200,570 M110,385 L20,675",w=3)
K4=dict(nose=(537,95),neck=(500,138),Rs=(430,162),Re=(332,240),Rw=(276,308),Ls=(525,172),Le=(566,285),Lw=(600,205),Rh=(400,355),Lh=(435,345),Rk=(368,490),Ra=(288,622),Lk=(572,350),La=(545,500))
c4=[("body",K4,(513,80,42,56),0)]+L("ln",[(60,675),(725,315)],w=4)+P("out","M0,180 L290,350 M725,350 L1000,305 M685,385 L1020,350 M635,435 L1035,405 M560,520 L1060,490 M385,605 L1090,555 M1000,305 L1120,675 M970,130 L1200,480",w=3)+ar((640,130),(840,60))
K5=dict(nose=(352,195),neck=(312,255),Rs=(205,310),Ls=(428,300),Re=(178,465),Rw=(172,590),Le=(452,470),Lw=(395,598))
c5=[("body",K5,(322,140,84,108),0)]+L("ln",[(330,0),(330,675)],w=3)+ar((410,158),(660,140))+P("out","M500,545 L1100,675 M555,0 L560,540 M720,0 L725,600 M780,0 L785,590 M790,205 L1200,205",w=3)
K6=dict(neck=(258,300),Rs=(130,345),Ls=(372,335),Re=(20,440),Rw=(80,330))
c6=[("ell",250,158,88,108),("ell",935,205,102,115)]+L("T",[(130,345),(372,335)],[(835,400),(1090,385)],w=8)+L("RA",[(130,345),(10,520),(85,345)],w=8)+P("RA","M50,320 L30,220 L55,235 L55,180 L75,175 L85,225 L98,180 L112,190 L115,240 L150,245 L110,320Z",w=5)+L("LA",[(1090,385),(1085,600)],w=8)+L("ln",[(265,170),(890,214)],w=3)+ar((350,176),(560,191))+ar((820,209),(620,195))+P("out","M440,0 L440,675 M575,0 L575,640 M730,0 L730,480",w=3)
ITEMS=[
dict(id="full",key="st05_full",img="d3_shot_full",name="풀샷 — 발끝까지 들어온다",lead="온몸이 들어온 컷은 인물이 어디에 있는지 알려 줍니다.",**{"from":("02_camera.html","2부")},
 s=c1,n=[("인물의 키 ÷ 화면 높이",f"{(665-25)/675*100:.0f}%","거의 화면을 채웁니다."),("머리 위 여백",f"{25/675*100:.0f}%",""),("카메라 눈높이","하루의 허리",f"위에서 {372/675*100:.0f}%입니다."),("인물의 자리",f"왼쪽에서 {588/1200*100:.0f}%","복도의 선이 인물 뒤로 모입니다.")],
 pr=[("크기","머리부터 발까지 넣습니다.","Shot size: full shot, head to toe, the figure takes about 90 percent of the picture height."),("카메라","허리 높이에서 똑바로 봅니다.","Camera: level, at waist height; both corridor walls converge to a point behind the figure."),("자세","오른손을 허리에 올리고 섭니다.","Pose: standing, facing the viewer, right hand on the hip, left arm relaxed.")],
 fix=("오른쪽 선반의 유리병이 또렷해서 눈길이 나뉩니다.","The shelves and windows on both sides are simple and slightly blurred; the figure is the sharpest part."),
 to="박사로 옮기기",who=DOC+", wearing a white lab coat over a black vest, white shirt, black tie, black trousers and black shoes",ref="doctor_sheet.png",bg="Background: a bright laboratory corridor with windows on the left and glass shelves on the right.",why="배경을 줄이면 인물에게 먼저 눈이 가는지 봅니다."),
dict(id="depth",key="st05_depth",img="d4_corridor_eye",name="세 사람의 거리 — 발의 자리가 크기를 정한다",lead="멀리 있는 사람은 작아지고, 발은 지평선 쪽으로 올라갑니다.",**{"from":("02_camera.html","2부")},
 s=c2,n=[("모아의 키 ÷ 시아의 키",f"{(428-225)/(583-182):.2f}배",""),("지평선에서 발까지의 거리 비",f"{(428-257)/(583-257):.2f}배","키의 비와 거의 같습니다. 같은 바닥에 서 있다는 뜻입니다."),("카메라 눈높이",f"위에서 {257/675*100:.0f}%","")],
 pr=[("거리","가까이, 가운데, 멀리 세 명을 놓습니다.","Depth: three women stand in one corridor. Moa is nearest at the left and cut off at the thighs; Haru is in the middle distance left of center; Sia is far away right of center."),("크기","먼 사람은 가운데 사람의 절반입니다.","Size: Sia appears half as tall as Haru; the feet of the farther person are higher in the picture."),("선","복도의 선이 한 점으로 모입니다.","Perspective: one vanishing point slightly right of center, camera level.")],
 fix=("모두 정면을 보고 서 있어 서로 관계가 없어 보입니다.","Haru and Sia both look toward Moa."),
 to="세 사람의 자리 바꾸기",who="Three people. First, "+MOA+CARD+" and a white apron. Second, "+HARU+HOOD+" and jeans. Third, "+SIA+APR,refs=["moa_anime_base.png","haru_anime_base.png","sia_anime_base.png"],bg="Background: a long bright laboratory corridor.",why="인물이 바뀌어도 거리와 크기의 비가 지켜지는지 봅니다."),
dict(id="run",key="st05_run",img="d5_run_right",name="오른쪽으로 달리는 시아 — 앞을 비워 둔다",lead="달려갈 쪽을 넓게 비우면 다음 컷이 어디로 갈지 보입니다.",**{"from":("03_flow.html","3부")},
 s=c3,n=[("얼굴 앞의 빈 곳",f"{(1200-548)/1200*100:.0f}%","달려가는 쪽입니다."),("몸통의 기울기",f"앞으로 {math.degrees(math.atan2(505-485,315-108)):.0f}°",""),("두 발의 거리 ÷ 키",f"{(540-262)/(665-60):.2f}배","보폭입니다."),("머리카락과 치마","왼쪽으로 날림","움직이는 쪽과 반대입니다.")],
 pr=[("방향","화면 왼쪽에서 오른쪽으로 달립니다.","Direction: side view, running from the viewer's left to right."),("자리","인물을 왼쪽에 놓고 앞을 비웁니다.","Placement: the figure is left of center, more than half of the picture in front of the face is open space leading to a doorway."),("몸","몸을 앞으로 기울이고 옷은 뒤로 날립니다.","Body: leaning forward, hair and coat flying back toward the viewer's left.")],
 fix=("긴 치마가 다리를 가려 달리는 힘이 약합니다.","Both legs are clearly visible in a wide stride, the rear foot off the ground."),
 to="하루로 옮기기",who=HARU+HOOD+", jeans and lavender sneakers",ref="haru_anime_base.png",bg="Background: outside a stone building with trees on the left and steps and a doorway on the right.",why="다리가 보이면 같은 구조에서 속도가 더 느껴지는지 봅니다."),
dict(id="stairs",key="st05_stairs",img="d10_next",name="계단을 오르는 하루 — 대각선 두 개",lead="계단의 선과 몸의 선이 모두 오른쪽 위로 갑니다.",**{"from":("05_ai_cuts.html","5부")},
 s=c4,n=[("계단 선의 기울기",f"{math.degrees(math.atan2(360,665)):.0f}°","왼쪽 아래에서 오른쪽 위로 갑니다."),("몸의 기울기",f"앞으로 {math.degrees(math.atan2(513-288,622-80)):.0f}°","뒷발에서 머리까지입니다."),("빛의 자리","오른쪽 위","가려는 곳이 가장 밝습니다.")],
 pr=[("방향","오른쪽 위로 뛰어오릅니다.","Direction: side view, running up the stairs from lower left to upper right."),("몸","앞 무릎을 높이 들고 뒷다리를 뻗습니다.","Body: front knee lifted to hip height, rear leg stretched, the whole body leaning forward about 20 degrees."),("빛","오른쪽 위에서 밝은 빛이 옵니다.","Light: bright soft light from the top of the stairs at the upper right, the lower left is darker.")],
 fix=("뒤쪽 손이 난간을 잡은 것인지 스친 것인지 헷갈립니다.","The rear hand swings freely behind the body and does not touch the handrail."),
 to="시아로 옮기기",who=SIA+", wearing a black blouse, gray ribbon tie, black trousers and black shoes",ref="sia_anime_base.png",bg="Background: an indoor staircase with metal handrails.",why="바지를 입은 시아에게서 두 대각선이 더 또렷한지 봅니다."),
dict(id="look",key="st05_look",img="d6_look",name="창밖을 보는 하루 — 시선 앞에 자리를 준다",lead="바라보는 쪽을 비워 두면 다음 컷에서 무엇을 볼지 기다리게 됩니다.",**{"from":("03_flow.html","3부")},
 s=c5,n=[("얼굴의 자리",f"왼쪽에서 {330/1200*100:.0f}%","3등분한 왼쪽 선 가까이입니다."),("시선 앞의 빈 곳",f"{(1200-388)/1200*100:.0f}%",""),("화면에 담긴 몸","머리부터 허리","미디엄 샷입니다.")],
 pr=[("자리","인물을 왼쪽 3분의 1에 놓습니다.","Placement: medium shot, the figure stands in the left third of the picture."),("시선","화면 오른쪽 창밖을 봅니다.","Gaze: face and eyes turned toward the window on the viewer's right."),("빈 곳","오른쪽 3분의 2를 창으로 둡니다.","Space: the right two thirds of the picture is a large bright window.")],
 fix=("창밖에 볼 것이 없어 무엇을 보는지 알 수 없습니다.","One small white bird flies outside the window at the upper right, exactly where she is looking."),
 to="모아로 옮기기",who=MOA+CARD,ref="moa_anime_base.png",bg="Background: a quiet corridor with a large window and soft green trees outside.",why="볼 것이 하나 생기면 시선이 더 또렷해지는지 봅니다."),
dict(id="talk",key="st05_talk",img="done_c18",name="마주 선 두 사람 — 시선이 한 선 위에 있다",lead="두 사람의 눈을 이은 선이 끊기지 않으면 대화로 읽힙니다.",**{"from":("08_conti_book.html","8부")},
 s=c6,n=[("두 얼굴 사이",f"화면 너비의 {(838-335)/1200*100:.0f}%","멀어서 조금 서먹해 보입니다."),("시선의 높이 차이",f"화면 높이의 {(214-170)/675*100:.0f}%","왼쪽 사람이 더 큽니다."),("보는 방향","서로 마주 봄","왼쪽은 오른쪽을, 오른쪽은 왼쪽을 봅니다.")],
 pr=[("자리","두 사람을 양 끝에 놓습니다.","Placement: medium two-shot, Sia on the viewer's left, Moa on the viewer's right, facing each other."),("시선","서로의 눈을 봅니다.","Eyeline: they look into each other's eyes; Sia's eyes are slightly higher."),("손","왼쪽 사람이 손을 들어 인사합니다.","Gesture: Sia raises her right hand in greeting, open palm; Moa keeps her hands down.")],
 fix=("두 사람 사이의 기둥이 벽처럼 둘을 갈라놓습니다.","Nothing stands between them; the space in the middle is open and bright."),
 to="시아와 모아로 옮기기",who="Two people. First, "+SIA+APR+". Second, "+MOA+CARD,refs=["sia_anime_base.png","moa_anime_base.png"],bg="Background: a bright laboratory lobby with a few plants.",why="기둥을 치우면 같은 거리에서도 가까운 사이로 보이는지 봅니다."),
]

# 다시 만들기용 구조도: 고친 문장과 어긋나는 선을 뺀다
ITEMS[2]["g"]=[x for x in c3 if "Q360,400" not in str(x[1])]   # 치마 선
ITEMS[4]["g"]=[x for x in c5 if x[0]!="line" or x[2]!="ln"]     # 자리 표시 세로선
ITEMS[5]["g"]=[x for x in c6 if not (x[0]=="path" and x[2]=="out")]  # 가운데 기둥
for _i in (2,3): ITEMS[_i]["fr"]="Framing: full body, head to toe inside the frame, wide shot."
ITEMS[0]["fit"]=(-62.5,737.5,600,0,675,600)  # 풀샷은 머리와 발이 잘리지 않게 자르지 않은 그림을 넣었다

# 보충 결과까지 넣은 정리
_T=' A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'
_N={}
_F={'full': ('=', '두 그림 모두 복도의 선이 박사 뒤로 모이고 배경이 흐려져 인물이 먼저 보입니다. 표정을 적지 않았더니 기준 그림의 활짝 웃는 얼굴이 따라왔습니다. 머리와 발이 잘리지 않도록 이 그림만 양옆을 비워 넣었습니다.'), 'depth': ('B', '시아의 키는 하루의 약 0.52배로 원래 값(0.51배)과 거의 같습니다. A는 약 0.56배입니다. 세 사람이 바뀌어도 거리와 크기가 지켜졌고, 하루와 시아가 모아 쪽을 봅니다. 모아는 구조도보다 크게 나왔습니다.'), 'run': ('=', '바지를 입히자 넓은 보폭이 보여 훨씬 빠르게 느껴집니다. 두 그림 모두 앞을 비우고 머리와 가운을 뒤로 날렸습니다. 보폭은 구조도보다 더 커졌습니다.'), 'stairs': ('B', 'B는 몸의 관절과 계단의 선이 구조도와 거의 겹칩니다. 뒤쪽 손도 난간에서 떨어졌습니다. A는 계단이 더 가파르고 난간이 앞을 가로지릅니다.'), 'look': ('B', '두 그림 모두 새 한 마리가 나타나 무엇을 보는지 또렷해졌습니다. B는 창틀의 자리까지 구조도와 겹칩니다. A는 창이 여러 개로 나뉘었습니다.'), 'talk': ('=', '기둥이 사라지자 같은 거리인데도 서로 가까운 사이로 보입니다. 두 사람의 눈이 마주치고, 두 인물의 옷과 머리도 섞이지 않았습니다.')}
for _i in ITEMS:
    if _i["id"] in _N: _i["res"]=(_N[_i["id"]][0], _i["res"][1].replace(_T," "+_N[_i["id"]][1]))
    if _i["id"] in _F: _i["res"]=_F[_i["id"]]
    if _i.get("old"): _i["old"]=(_i["old"][0], _i["old"][1].replace("다시 만들고 있습니다","다시 만든 것이 위의 그림입니다"))
META["found"]=['여섯 컷을 견주어 보니', '배경이 있는 컷에서 구조도의 쓰임이 더 커졌습니다. 창틀, 계단, 복도의 선처럼 문장으로 적기 어려운 배경의 자리까지 옮겨졌습니다.', '두세 사람이 나오는 그림도 인물이 섞이지 않았습니다. 기준 그림을 문장에 적은 순서대로 붙인 것이 도움이 되었습니다.', '적지 않은 것은 기준 그림에서 따라옵니다. 풀샷의 박사는 표정을 적지 않아 활짝 웃었습니다. 콘티에 표정도 한마디 적어 두면 좋겠습니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']
