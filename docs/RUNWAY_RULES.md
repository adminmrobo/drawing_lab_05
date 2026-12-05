# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 구조 먼저 그리기 연구실 05 · 콘티 편 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/drawing_lab_05/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 컷마다 카메라 거리 하나를 정한다.  
   1세트: `One camera distance per cut.`  
   2세트: `Cut 1 = full shot from a low angle, camera at her knee height, her whole body in frame.`
2. 낮게 보면 당당하고, 높게 보면 작아 보인다.  
   1세트: `Low camera looks strong, high camera looks small.`  
   2세트: `Low angle makes the walker look confident: horizon line at her knees, slight upward view.`
3. 인물이 향하는 쪽에 여백을 둔다.  
   1세트: `Leave space in front of the character.`  
   2세트: `Leave empty space on the side she is moving or looking toward (lead room).`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a film camera on a dolly track beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: framing set by the camera rule below.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: lavender jacket and white trousers.
Pose: cut 1: walking from screen left to screen right.
PRIORITY DRAWING RULES — follow each one exactly:
1. Cut 1 = full shot from a low angle, camera at her knee height, her whole body in frame.
2. Low angle makes the walker look confident: horizon line at her knees, slight upward view.
3. Leave empty space on the side she is moving or looking toward (lead room).
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 진행 방향은 컷끼리 이어진다(왼쪽 → 오른쪽).  
   1세트: `Keep the screen direction across cuts.`  
   2세트: `Screen direction: the walk always goes from screen left to screen right across all cuts.`
2. 포즈는 몸 한가운데를 흐르는 선 하나로.  
   1세트: `One line of action through the body.`  
   2세트: `One clear curved line of action from head to the supporting foot; the coat follows that curve.`
3. 동작은 가장 큰 순간을 고른다.  
   1세트: `Pick the biggest moment of the movement.`  
   2세트: `Show the peak of the turn: coat hem at its widest swing.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a film camera on a dolly track beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: framing set by the camera rule below.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: black long coat and boots.
Pose: cut 2: medium shot at eye level, turning at the end of the runway, coat swinging.
PRIORITY DRAWING RULES — follow each one exactly:
1. Screen direction: the walk always goes from screen left to screen right across all cuts.
2. One clear curved line of action from head to the supporting foot; the coat follows that curve.
3. Show the peak of the turn: coat hem at its widest swing.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 한 컷 = 문장 한 묶음(누가·어디·카메라·동작·표정·빛).  
   1세트: `One cut = one bundle of sentences.`  
   2세트: `Each cut is described in six items: who, where, camera, action, expression, light.`
2. 컷끼리 의상·빛·배경을 바꾸지 않는다.  
   1세트: `Costume, light and background stay the same across cuts.`  
   2세트: `Across cuts keep the same costume, the same warm stage light from the upper left, the same runway background.`
3. 배경 소품은 두세 개만.  
   1세트: `Only two or three background props.`  
   2세트: `Background: a white runway, stage lights, one row of audience silhouettes — nothing else.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a film camera on a dolly track beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: framing set by the camera rule below.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: cream cardigan and long skirt.
Pose: cut 3: close-up of face and shoulders, smiling toward screen right.
PRIORITY DRAWING RULES — follow each one exactly:
1. Each cut is described in six items: who, where, camera, action, expression, light.
2. Across cuts keep the same costume, the same warm stage light from the upper left, the same runway background.
3. Background: a white runway, stage lights, one row of audience silhouettes — nothing else.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.
