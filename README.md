# Living Mathematics

[갤러리 열기](https://kisunyoon.github.io/living-math/) · [한국어](#ko) · [English](#en) · [제작 실습](#lab-ko) · [Hands-on tutorial](#lab-en)

[![민들레 홀씨 · Dandelion](2.jpg)](https://kisunyoon.github.io/living-math/#work-3) | [![구면조화함수 · Spherical Harmonics](9.jpg)](https://kisunyoon.github.io/living-math/#work-10) | [![방산충 · Radiolaria](10.jpg)](https://kisunyoon.github.io/living-math/#work-11)
:---:|:---:|:---:
Dandelion | Spherical Harmonics | Radiolaria

<a id="ko"></a>

## 한국어 · 움직임을 만드는 코드를 전시하다

[**Radiolaria**](https://kisunyoon.github.io/living-math/#work-11)의 바깥 껍질에서 작은 원 하나를 눈으로 따라가 보세요. 이웃한 원이 커지는 동안 이 원은 작아지기도 합니다. 뒤에서는 두 겹의 골격이 서로 반대 방향으로 돕니다. 이 장면은 “골격과 가시의 움직임은 그대로 두고, 표면의 원만 저마다 조금씩 커졌다 작아지게 해 달라”는 요청에서 발전했습니다.

**Living Mathematics**는 수학적 규칙으로 움직임을 그리는 여덟 작품을 모은 웹 전시입니다. 제작자는 화면을 보며 무엇을 바꾸고 무엇을 남길지 정했고, AI 코딩 도구로 그 결정을 JavaScript에 옮겼습니다. 작품을 열면 관람자의 브라우저가 그 코드를 실행해 매 프레임을 그립니다.

### 영상 생성 모델로 클립을 만드는 방식과 어떻게 다른가

텍스트나 참고 이미지를 영상 생성 모델에 입력하면, 보통은 모델이 만들어 낸 여러 장면 중 하나를 고르고 필요한 구간을 편집합니다. 빛이 반투명한 해파리의 몸을 통과하는 모습이나 물속 카메라의 움직임처럼, 말로는 묘사할 수 있어도 수식으로 정하기 어려운 장면을 탐색할 때 유용합니다.

이 전시에서 AI에 요청한 결과물은 **형태와 움직임을 계산하는 코드**입니다. 예를 들어 [Luminous Medusa](https://kisunyoon.github.io/living-math/#work-1)의 해파리는 몸통이 넓어질 때 납작해집니다. 촉수의 물결은 별도의 항으로 표현합니다. 촉수 끝이 너무 크게 흔들리면 몸통의 박자를 그대로 두고 촉수 쪽 계수만 바꿔 볼 수 있습니다.

| 작업 | 영상 생성 모델로 클립을 만드는 경우 | 이 저장소에서 작업하는 경우 |
|---|---|---|
| 첫 시안 | 장면, 조명, 카메라 움직임을 지시하고 생성 결과를 고릅니다. | 기준 형태와 좌표를 정하고 시간에 따라 바뀔 변수를 선택합니다. |
| 부분 수정 | 지원되는 도구에 따라 마스크, 참조 프레임, 구간 재생성 등을 사용합니다. | 대상 함수와 계수를 바꾼 뒤 같은 시각의 화면을 비교합니다. |
| 버전 관리 | 원본 클립, 프롬프트, 모델 설정과 편집 이력을 보관합니다. | Git에서 코드와 수식의 변경 내역을 함께 추적합니다. |
| 전달과 재생 | 인코딩한 영상을 플레이어에서 재생할 수 있습니다. | 웹에서는 브라우저가 그립니다. 녹화본이 필요하면 별도로 인코딩할 수 있습니다. |

### 실제 제작 과정

```mermaid
flowchart TD
  A["형태와 움직임을 말로 설명"] --> B["AI와 함께 JavaScript 작성"]
  B --> C["정지 화면과 움직임 검토"]
  C --> D{"의도한 부분만 바뀌었나?"}
  D -->|수정 필요| E["유지할 요소와 바꿀 수치를 지정"]
  E --> B
  D -->|확인| F["작품과 수식 해설을 갤러리에 연결"]
  F --> G["GitHub에 저장하고 Pages에 게시"]
```

초기 실험에서는 베타 물고기의 지느러미와 해바라기 꽃잎을 가는 선으로 그렸습니다. 꽃잎 한 장의 결을 표현하는 선을 7개에서 31개로 늘려 보았지만, 원래의 7줄 구성을 다시 선택했습니다. 씨앗은 동심원으로 퍼지는 파동 대신 각자의 자리에서 움직이게 했고, 마지막에는 이동 폭만 이전의 ⅔로 줄였습니다. 두 실험작은 현재 전시 목록에 없습니다. 여기서 얻은 교훈은 **디테일을 더하는 일과 원하는 움직임을 찾는 일을 구분하는 것**이었습니다.

### 관람자의 브라우저에서 일어나는 일

```mermaid
flowchart TD
  A["GitHub Pages에서 정적 파일 전송"] --> B["HTML과 CSS로 전시 목록 표시"]
  B --> C["JPG 미리보기와 SVG 로고"]
  B --> D["작품 선택 또는 작품 주소로 접속"]
  D --> E["gallery.js가 작품 번호와 시간을 전달"]
  E --> F["art.js가 좌표와 색을 계산"]
  F --> G["Canvas 2D에 한 프레임 그리기"]
  G -->|재생 중| E
  D --> H["math.js에서 같은 번호의 수식과 설명 표시"]
```

여기서 `index.html`은 전시 순서와 작품별 링크를 정합니다. `gallery.js`는 `requestAnimationFrame`으로 화면을 갱신하고, `art.js`의 `render(ctx, index, time)`은 가로와 세로가 각각 800단위인 좌표계에서 작품을 그립니다. `math.js`는 해설을 제공하며 그림을 계산하지 않습니다. 따라서 코드에서 계수를 바꾸면 해설도 함께 검토해야 합니다.

### 이 방식으로 얻은 장점과 감수할 비용

- **작은 수정의 범위를 수치로 정할 수 있습니다.** Radiolaria에서는 원의 크기 변화에 상한을 두고, 회전 속도와 골격은 그대로 유지했습니다. 아래에서 직접 값을 바꿔 볼 수 있습니다.
- **같은 장면을 다시 그려 비교할 수 있습니다.** `render()`는 매 프레임 공통 난수 생성기의 상태를 43으로 되돌립니다. 같은 코드, 시각, 화면 크기, 난수 호출 순서를 유지하면 점의 배치를 다시 얻을 수 있습니다. 그래픽 환경에 따라 픽셀 단위의 차이는 생길 수 있습니다.
- **관람자가 원하는 만큼 한 작품을 볼 수 있습니다.** `Slideshow`의 15초는 다음 작품으로 넘어가는 간격입니다. 한 작품의 재생 시간에 정해진 끝은 없습니다. 같은 모습이 정확히 반복되는 영상이 필요하다면 별도로 주기를 맞춰야 합니다.
- **목록에서는 여덟 작품을 동시에 그리는 부담을 줄였습니다.** [Dandelion](https://kisunyoon.github.io/living-math/#work-3)은 330개 다발마다 솜털 32가닥을 그립니다. 한 프레임에 솜털만 10,560가닥입니다. 목록에는 정지 이미지를 쓰고 선택한 작품만 캔버스에 그립니다. 제목 옆의 금색 로고는 별도로 움직이는 SVG입니다.
- **정적 파일로 배포할 수 있습니다.** 관람 중에는 AI API 호출이나 서버의 프레임 계산이 없습니다. 파일 전송과 관람자 기기의 CPU·GPU 사용, 배터리 소모는 남습니다. 같은 장면을 많은 기기에서 일정한 프레임률로 보여 주는 것이 중요하다면 미리 만든 영상과 실제 기기에서 비교해 보세요.

현재 갤러리는 HTML, CSS, JavaScript, Canvas 2D, SVG와 JPG를 사용합니다. 빌드 도구, 외부 런타임 라이브러리, WebGL 셰이더, 영상 생성 API는 필요하지 않습니다. 앞선 실험에서 휴대폰 감상용으로 만든 MP4와 아래의 영상 출력 실습은 웹 전시의 재생 경로와 별개입니다.

### 실제 수정 사례 · 골격의 움직임을 유지하며 원의 크기만 바꾸기

[art.js](art.js)의 `poreScale(i, time)`은 바깥쪽 원 390개에 각각 두 진동을 배정합니다. 원의 번호를 $i$, 시간을 초 단위의 $t$라 하면 지름에 곱하는 배율은 다음과 같습니다.

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i)
$$

두 사인값이 각각 −1과 1 사이이므로 $0.88 \le f_i(t) \le 1.12$입니다. 이는 허용 범위입니다. 모든 원이 매번 양 끝값에 도달한다는 뜻은 아닙니다. 원마다 각주파수와 위상의 초깃값을 한 번씩 정해 두고, 화면에 투영된 타원의 두 반지름에 같은 배율을 곱합니다. 덕분에 구가 돌면서 원이 납작해 보이는 효과와 원 자체가 커졌다 작아지는 효과를 따로 조절할 수 있습니다.

**직접 바꿔 보기.** `poreScale`의 두 계수 `.085`, `.035`를 각각 `.0425`, `.0175`로 바꾸면 최대 변동 폭이 ±6%가 됩니다. 진동 주기와 가시, 골격은 그대로입니다. 이 변경을 게시한다면 [math.js](math.js)의 10번 해설에 적힌 12%도 고치세요.

<a id="lab-ko"></a>

### 제작 실습 · 아홉 번째 작품 Tidal Lace 만들기

**목표**는 가운데가 빈 고리를 그린 뒤 큰 굴곡 세 개와 잔주름 일곱 개가 반대 방향으로 흐르게 하는 것입니다. 이 실습은 기존 갤러리의 그리기 함수와 뷰어를 재사용합니다. Tidal Lace는 실습용 작품이며 온라인 전시는 여덟 점 그대로입니다.

프롬프트는 제작 과정을 따라 해 볼 수 있도록 새로 쓴 예시입니다. 한꺼번에 입력하기보다 단계마다 결과를 확인하세요. 첫 시안에서 중요한 것은 작은 화면에서도 고리의 빈 공간이 보이는지, 재생했을 때 두 움직임을 눈으로 구분할 수 있는지입니다.

#### 1. 수정할 사본과 기준 화면 준비

Git을 사용한다면 다음과 같이 별도 브랜치를 만드세요. 이미 복제했다면 해당 폴더에서 마지막 명령만 실행하면 됩니다.

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

AI 코딩 도구에서 저장소를 열거나 아래 파일을 첨부하세요. 첫 요청에서는 코드를 고치지 말고 연결 관계를 확인합니다.

| 파일 | 확인할 내용 |
|---|---|
| [index.html](index.html) | 작품 카드, 순서, 영문 설명, 링크 |
| [art.js](art.js) | 팔레트, 그리기 함수 목록, 좌표계와 시간 |
| [math.js](math.js) | 작품 번호별 수식 제목, 수식, 변수 해설, 모델의 가정과 한계 |
| [gallery.js](gallery.js) | 재생 시계, 확대 화면, 스와이프, 슬라이드 쇼, SVG 로고 |
| [main.css](main.css) | 화면 크기별 격자와 감상 화면 |
| [2.jpg](2.jpg) 등 | 목록용 정지 이미지. 재생에 쓰는 영상 프레임과 별개 |

> **프롬프트 A · 코드 읽기**<br>
> 위 표의 HTML, JavaScript, CSS 파일 다섯 개를 읽고 Dandelion을 클릭했을 때 어떤 번호로 어떤 함수와 수식을 찾는지 추적해 줘. 기존 링크를 유지하면서 한 작품만 추가하려면 어디를 바꿔야 하는지 알려 줘. 아직 파일을 편집하지 마.

첫 번째 카드의 `data-index="2"`를 따라가면 그리기 함수 `puff()`와 수식 해설 `mathNotes[2]`를 찾을 수 있습니다. 주소는 [#work-3](https://kisunyoon.github.io/living-math/#work-3)입니다. 링크의 숫자는 내부 번호에 1을 더한 값입니다.

#### 2. 형태와 움직임을 따로 지시하기

> **프롬프트 B · 첫 시안**<br>
> Tidal Lace라는 정사각형 작품을 설계해 줘. 남색 바탕 위에 청록색 실 36개로 중앙에 속이 빈 고리를 그려. 카메라는 고정하고 큰 굴곡 세 개가 작은 주름 일곱 개와 반대 방향으로 흐르게 해 줘. 800 단위 화면에서 중심은 (0, 0)이야. art.js의 line, S, C, T, t를 재사용해. 새 라이브러리나 타이머는 추가하지 마. 우선 그리기 함수 하나와 각 계수의 의미만 보여 줘.

AI가 제안한 함수와 아래 예제 중 하나를 골라 `art.js` 맨 아래에 추가하세요. 두 함수를 동시에 넣지 마세요. 아래 예제로 진행한다면 우선 `count`를 36으로 바꾸고, 3단계에서 갤러리에 연결한 뒤 180으로 늘려 두 버전을 비교합니다.

<a id="draw-code"></a>

```js
function tidalLace() {
  const count = 180
  const phase = T * t / 8
  for (let i = 0; i < count; i++) {
    const a = T * i / count
    const ink = i % 12 === 0 ? '#c1fff686' : '#37ebd82b'
    line(ink, 1, 144, s => {
      const u = T * s
      const r = 212 + 46 * S(3*u + a - phase)
                    + 15 * C(7*u - 2*a + 2*phase)
      return [r * C(u), r * S(u) + 28 * S(a + phase)]
    })
  }
}
```

큰 굴곡의 진폭은 46이고 잔주름의 진폭은 15입니다. 따라서 반지름은 151~273이고, 세로 변위 28을 더해도 중심에서 위아래로 301을 넘지 않습니다. 화면 중심에서 가장자리까지의 거리는 400입니다. 시간 위상의 부호가 서로 달라 두 무늬가 반대 방향으로 흐릅니다.

#### 3. 갤러리에 연결하고 목록 이미지 만들기

이 버전의 마지막 내부 번호는 14입니다. 다음 작업에서는 먼저 15가 비어 있는지 확인하세요. 팔레트와 함수 배열, 수식 해설, 작품 카드의 번호를 모두 15로 맞춥니다.

1. `art.js`의 `render()`에서 마지막 팔레트 문자열 `'0a254b 02071a 72bfff'` 뒤에 `, '123448 020914 68ffea'`를 추가합니다. 같은 함수 안의 그리기 함수 배열에서 `neurons` 뒤에 `, tidalLace`를 추가합니다. 기존 `null` 자리는 유지합니다.
2. `math.js`의 `mathNotes`에서 14번 항목 뒤에 쉼표를 찍고 다음 항목을 넣습니다.

<a id="note-code"></a>

```js
15: [
  'Counter-rotating waves',
  'r = 212 + 46 sin(3u + a − p)\n    + 15 cos(7u − 2a + 2p)',
  'The angle u runs along one thread. The offset a varies by thread. As p = 2πt/8 advances, three broad folds and seven fine ripples travel in opposite directions.',
  'The radius stays between 151 and 273 drawing units. Each loop also shifts vertically by 28 sin(a + p). The threads repeat after eight seconds. The background stars follow a different clock.'
]
```

3. `index.html`의 닫는 `</main>` 바로 앞에 아래 카드를 추가합니다. 기존 뷰어가 카드 안의 `h2`, `p`, `div`를 읽습니다.

<a id="card-code"></a>

```html
<article class="thumb" data-kind="Mathematics" data-index="15">
  <a class="image" href="#work-16" aria-label="View Tidal Lace">
    <img src="15.jpg" alt="Tidal Lace">
    <span class="play">▶</span>
  </a>
  <h2>Tidal Lace</h2>
  <p>Counter-rotating waves</p>
  <div hidden>Three broad folds travel against seven fine ripples.</div>
</article>
```

4. `index.html`을 브라우저에서 열고 주소 끝에 `#work-16`을 붙여 새로 고칩니다. 미리보기를 만들기 전에는 목록에서 새 이미지가 비어 있어도 됩니다. 움직임과 **Model notes**를 확인한 뒤 `count`를 180으로 높이고 다시 확인합니다. 원하는 밀도를 정했으면 브라우저 개발자 도구 콘솔에서 아래 코드를 실행합니다. 내려받은 `15.jpg`를 `index.html` 옆에 저장하고 새로 고칩니다. 작품을 처음 열었을 때와 같은 1초 지점의 그림을 저장합니다.

<a id="cover-code"></a>

```js
{
  const cover = document.createElement('canvas')
  cover.width = cover.height = 800
  render(cover.getContext('2d'), 15, 1)
  const link = document.createElement('a')
  link.download = '15.jpg'
  link.href = cover.toDataURL('image/jpeg', 0.94)
  link.click()
}
```

> **프롬프트 C · 연결 검토**<br>
> 기존 작품 번호와 링크를 보존했는지 확인해 줘. 새 작품의 팔레트, 함수, mathNotes, 카드가 모두 15번을 쓰고 주소가 #work-16인지 확인해. 새 카드가 보이는데 캔버스가 비면 브라우저 콘솔의 첫 오류부터 조사해 줘. 기존 작품과 로고는 수정하지 마.

#### 4. 같은 장면끼리 비교하며 다듬기

> **프롬프트 D · 한 번에 한 변수**<br>
> 1초, 3초, 5초 지점에서 원본과 수정본을 비교해 줘. 가는 주름의 진폭만 15에서 10으로 줄여. 실의 수와 색, 큰 굴곡, 재생 속도는 고정해. 수식과 Model notes의 반지름 범위도 실제 계수에 맞춰 줘. 확인하지 못한 사항은 별도로 적어 줘.

3단계의 미리보기 코드에서 `render()`의 마지막 인수를 1, 3, 5로 바꿔 가며 이미지를 저장하세요. 파일 이름에 버전과 시간을 넣으면 같은 시점의 두 화면을 나란히 비교할 수 있습니다.

진폭을 10으로 바꿨다면 반지름의 범위는 156~268입니다. 1초 장면의 고리 모양을 확인하고, 수정안을 채택한다면 3단계의 코드로 `15.jpg`도 다시 만드세요.

| 보이는 문제 | 먼저 시험할 수정 |
|---|---|
| 모든 선이 한 덩어리처럼 움직임 | 각 선의 위상 `a`가 수식에서 빠졌는지 확인 |
| 화면에 눈이 내리듯 점이 튐 | 매 프레임 새 난수를 뽑는 대신 입자별 초기값을 고정 |
| 중심이 하얗게 뭉개짐 | `lighter` 합성에서 겹치는 선의 알파값을 먼저 낮춤 |
| 휴대폰에서 움직임이 끊김 | 선 수 180 → 120과 구간 수 144 → 96을 따로 시험하고 프레임 시간을 비교 |
| 새로 고친 뒤 엉뚱한 작품이 열림 | 카드 순서와 내부 번호를 혼동했는지 확인하고 주소로 직접 접속 |

작은 화면과 데스크톱에서 첫 작품, 새 작품, 마지막 작품에서 처음으로 넘어가는 동작을 검사하세요. 일시 정지, 다시 재생, 화면 회전, 모션 줄이기도 시험합니다. 현재 뷰어는 캔버스 한 변을 최대 1,350픽셀로 제한하고, 직전 그리기에서 31ms가 지나기 전에는 다음 그리기를 건너뜁니다. 모든 기기에서 30fps를 보장하지는 않습니다.

#### 다른 작품에 응용할 때

모양을 나타내는 말과 움직임을 나타내는 말을 나눠 적어 보세요. “더 몽환적으로”라는 주문을 아래처럼 바꾸면 결과를 보고 어떤 부분을 다시 요청할지 판단하기 쉽습니다.

> **프롬프트 E · 나만의 작품 설계**<br>
> 이번에는 별도의 실습 브랜치에서 Dandelion의 솜털과 Spherical Harmonics의 느린 굴곡을 참고해 은빛 씨앗 구를 만들어 줘. 구면 위의 기준점 240개는 황금각으로 배치하고 각 점에 실 16가닥을 붙여. 뿌리의 변위는 0, 끝의 최대 변위는 6으로 제한해. 각 실의 위상은 처음에 한 번만 정하고, 전체 회전 없이 실 끝의 움직임만 보여 줘. 첫 시안은 48개 기준점으로 그려 줘. 수식을 먼저 제시하고, 구현 뒤에는 0초와 4초에 같은 뿌리가 제자리에 있는지 검사해 줘.

뿌리에서 끝까지의 상대 위치를 $s$라 두고 $0 \le s \le 1$에서 $d_i(s,t)=6s^2\sin(2t+\phi_i)$를 실과 수직인 방향의 변위로 쓰면 두 조건이 모두 성립합니다. 움직이는 폭을 줄이려면 6을, 흔들리는 속도를 늦추려면 2를 줄여 보세요.

#### 5. 선택 사항 · 정해진 프레임 수로 MP4 만들기

갤러리 자체에는 영상 변환 기능이 없습니다. 아래 예제는 **기존 작품에도 바로 사용**할 수 있습니다. Python 3, Playwright의 Chromium, `libx264`를 지원하는 FFmpeg가 필요합니다. 아래 내용을 저장소 루트에 `export_video.py`로 저장하세요. 기본값 10은 Radiolaria이고 실습을 마쳤다면 15로 바꿀 수 있습니다. 번호 10은 `work-11.mp4`, 번호 15는 `work-16.mp4`로 저장됩니다. 같은 이름의 파일이 있으면 덮어쓰지 않고 멈춥니다.

<a id="export-code"></a>

```python
from pathlib import Path
import base64
import subprocess
from playwright.sync_api import sync_playwright

art_id, fps, seconds, size = 10, 30, 8, 1080
root = Path(__file__).resolve().parent
out = root / f"work-{art_id + 1}.mp4"
if out.exists():
    raise FileExistsError(out)

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(reduced_motion="reduce")
    page.goto((root / "index.html").as_uri())
    page.evaluate("""size => {
      window.frameCanvas = document.createElement('canvas')
      frameCanvas.width = frameCanvas.height = size
    }""", size)
    cmd = [
        "ffmpeg", "-n", "-loglevel", "error", "-f", "image2pipe",
        "-framerate", str(fps), "-vcodec", "png", "-i", "pipe:0",
        "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out)
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for n in range(fps * seconds):
            image = page.evaluate("""([id, time]) => {
              render(frameCanvas.getContext('2d'), id, time)
              return frameCanvas.toDataURL('image/png').split(',')[1]
            }""", [art_id, n / fps])
            encoder.stdin.write(base64.b64decode(image))
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed")
    browser.close()
```

```bash
python -m pip install playwright
python -m playwright install chromium
ffmpeg -version
python export_video.py
```

시각을 $t=n/30$으로 지정해 0번부터 239번까지 그립니다. 렌더링에 8초보다 오래 걸려도 결과는 8초입니다. 메뉴와 로고를 제외한 정사각형 작품만 담깁니다. **8초 분량과 끊김 없는 8초 반복은 다릅니다.** Tidal Lace의 실은 8초 뒤 원위치로 돌아오지만 공통 배경의 별은 다른 주기로 움직입니다. 완전한 반복이 필요하면 이 작품에 한해 별을 고정하거나 별의 위상도 8초에 맞추고, 0초와 8초의 그림과 그 전후 움직임을 비교하세요.

#### 6. 검토 후 게시하기

이 저장소는 `main`에 소스를 보관하고 `gh-pages` 루트에서 공개합니다. 두 브랜치가 자동으로 동기화된다고 가정하지 마세요. 본인 저장소의 **Settings → Pages**에서 게시 위치를 확인하고, 검토한 커밋을 해당 브랜치에 반영하세요. 공개 주소에서 이미지, 수식, 작품별 링크를 다시 확인합니다. 개인 실습이라면 본인의 포크에서 진행하고, 예제 스크립트와 MP4는 배포할 파일에서 제외해도 됩니다.

**디자인 출처**　AJ의 [Multiverse by HTML5 UP](https://html5up.net/multiverse)을 바탕으로 격자, 감상 화면, 로고, 수학 해설과 탐색 방식을 바꿨습니다. 템플릿을 재사용할 때는 출처와 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) [라이선스 문서](LICENSE.txt)를 유지하세요.

---

<a id="en"></a>

## English · Drawing motion with code

Follow a single ring on the outer shell of [**Radiolaria**](https://kisunyoon.github.io/living-math/#work-11). It sometimes contracts as its neighbor expands. Behind it, two lattices turn in opposite directions. A precise request shaped this scene. Could each ring gently change size at its own pace while the lattice and spines kept moving exactly as before?

**Living Mathematics** is a web exhibition of eight works of generative art. The artist reviewed each iteration, deciding which details to change and which to preserve. An AI coding assistant helped translate those decisions into JavaScript. When you open a work, your browser runs that code to draw each frame.

### How this differs from generating a video clip

In a typical text-to-video or image-to-video workflow, you describe a shot, select a take, and edit or regenerate sections of it. This is useful for exploring effects that are easy to describe but difficult to specify mathematically, such as light passing through a jellyfish or the movement of an underwater camera.

Here, the requested output from the AI was **code that defines shape and motion**. Watch the bell of [Luminous Medusa](https://kisunyoon.github.io/living-math/#work-1) flatten as it widens. Separate terms govern the ripples along the tentacles. If the tips sway too far, you can adjust their amplitude while preserving the rhythm of the bell.

| Task | A typical video generation workflow | This repository |
|---|---|---|
| First pass | Describe the scene, lighting, and camera movement. Choose a take. | Define the geometry, choose coordinates, and decide what varies with time. |
| Local revision | Depending on the tool, use masks, reference frames, or partial regeneration. | Edit a function or coefficient and compare frames at matching times. |
| Version history | Save the clips, prompts, model settings, and edits. | Track revisions to the code and mathematical notes together in Git. |
| Delivery | Play an encoded clip in a video player. | Draw in the browser, with the option to encode a separate clip. |

### How we made the works

```mermaid
flowchart TD
  A["Describe the form and motion"] --> B["Write JavaScript with AI assistance"]
  B --> C["Review stills and moving studies"]
  C --> D{"Did only the intended features change?"}
  D -->|Revise| E["Specify what to keep and what to adjust"]
  E --> B
  D -->|Accept| F["Connect the work and its math notes"]
  F --> G["Commit to GitHub and publish on Pages"]
```

Early studies used fine lines to draw the fins of a betta fish and the petals of a sunflower. We increased the number of lines per petal from seven to 31, then chose the seven-line version. We replaced concentric waves across the seed head with independent motion around each seed’s anchor. In the final pass, we reduced the displacement to two thirds of its previous value. Neither study is in the current exhibition. They taught us to evaluate **the density of detail and the quality of motion separately**.

### What happens in the browser

```mermaid
flowchart TD
  A["GitHub Pages serves static files"] --> B["HTML and CSS lay out the gallery"]
  B --> C["JPG previews and an SVG logo"]
  B --> D["Select a work or follow a direct link"]
  D --> E["gallery.js passes the ID and time"]
  E --> F["art.js computes geometry and color"]
  F --> G["Canvas 2D draws one frame"]
  G -->|Playing| E
  D --> H["math.js supplies notes for the same ID"]
```

The order of the cards and their links live in `index.html`. The viewer in `gallery.js` schedules updates with `requestAnimationFrame`. The function `render(ctx, index, time)` in `art.js` draws in an 800-unit square. The equations in `math.js` explain the image. They do not drive the renderer, so review the notes whenever you change a coefficient.

### Benefits and trade-offs

- **Precise revisions.** We bounded the size changes of the rings in Radiolaria without changing the shell geometry or rotation rates. Try the edit below.
- **Repeatable comparisons.** Each call to `render()` resets the shared random generator to 43. The same code, time, canvas dimensions, and sequence of random draws reproduce the layout. Individual pixels can vary across graphics systems.
- **Open-ended viewing.** The 15-second slideshow interval controls when the viewer advances. An individual work can keep running indefinitely. A seamless loop requires separate timing decisions.
- **A lighter grid.** [Dandelion](https://kisunyoon.github.io/living-math/#work-3) draws 32 hairs on each of 330 tufts, or 10,560 hairs per frame. The grid uses still previews. Only the selected work animates on the canvas. The gold mark beside the title is a separate animated SVG.
- **Static hosting.** The gallery makes no AI inference calls and requires no server-side frame rendering during playback. File transfer, computation on the viewer’s device, and battery use still matter. For a fixed presentation across many devices, compare live rendering with a pre-encoded clip on the target hardware.

The gallery uses HTML, CSS, JavaScript, Canvas 2D, SVG, and JPG images. It needs no build step, external runtime library, WebGL shader, or video generation API. We made MP4 previews of earlier studies for mobile viewing. Those files and the optional export exercise below are separate from the web gallery’s playback path.

### A real edit · Change only the rings

In [art.js](art.js), `poreScale(i, time)` assigns two oscillations to each of the 390 outer rings. For ring $i$ at time $t$ in seconds, the diameter multiplier is

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i).
$$

Each sine term before scaling lies between −1 and 1, so $0.88 \le f_i(t) \le 1.12$. These bounds hold even if a ring never reaches either extreme. The program samples angular frequencies and initial phases once per ring, then multiplies both radii of its projected ellipse by the same factor. This separates the pulse from the apparent flattening caused by rotation.

**Try a small edit.** In `poreScale`, replace `.085` and `.035` with `.0425` and `.0175`. That reduces the maximum deviation to ±6% without changing the frequencies, spines, or lattice. If you publish this version, update the percentage in entry 10 of [math.js](math.js).

<a id="lab-en"></a>

### Hands-on tutorial · Build a ninth work, Tidal Lace

Three broad folds travel around a ring of turquoise threads. Seven finer ripples run the other way. This exercise is separate from the eight works on the live site. The example reuses the existing renderer and viewer. The prompts were written for this tutorial. Run them one at a time and inspect the result before proceeding. In the first pass, look for an open center at thumbnail size and two distinct directions of motion in playback.

#### 1. Make a working copy and establish a baseline

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

If you already have a clone, run just the last command from its root. Open the repository in your coding assistant or attach the five source files below. Ask for a reading of the code before requesting edits.

| File | What to look for |
|---|---|
| [index.html](index.html) | Cards, display order, English captions, and links |
| [art.js](art.js) | Palettes, drawing functions, coordinates, and time |
| [math.js](math.js) | Each ID’s heading, equation, variable definitions, and model notes |
| [gallery.js](gallery.js) | Clock, viewer, swipe controls, slideshow, and SVG logo animation |
| [main.css](main.css) | Responsive grid and viewer layout |
| [2.jpg](2.jpg) and other numbered images | Still previews used by the grid |

> **Prompt A · Trace the code**<br>
> Read the five HTML, JavaScript, and CSS files. Trace a click on Dandelion from its card to its drawing function and equation. Identify the minimum edits needed to add one work while preserving all current links. Do not edit any files yet.

Check the answer against the first card. It uses `data-index="2"`, calls `puff()`, and looks up `mathNotes[2]`. The link is [#work-3](https://kisunyoon.github.io/living-math/#work-3). The number in the URL is the internal ID plus one.

#### 2. Direct the shape and the motion separately

> **Prompt B · Sketch a first pass**<br>
> Design a square piece called Tidal Lace. Draw a hollow ring of 36 turquoise threads on navy. Lock the camera. Send three broad folds in one direction and seven fine ripples in the other. Use an 800-unit square centered at (0, 0). Reuse line, S, C, T, and t from art.js. Add no library or timer. Show just the drawing function and explain each coefficient.

Append one drawing function to `art.js`. Choose the assistant’s version or the example below. For the example, set `count` to 36 at first, then compare it with 180 after you connect it in step 3.

```js
function tidalLace() {
  const count = 180
  const phase = T * t / 8
  for (let i = 0; i < count; i++) {
    const a = T * i / count
    const ink = i % 12 === 0 ? '#c1fff686' : '#37ebd82b'
    line(ink, 1, 144, s => {
      const u = T * s
      const r = 212 + 46 * S(3*u + a - phase)
                    + 15 * C(7*u - 2*a + 2*phase)
      return [r * C(u), r * S(u) + 28 * S(a + phase)]
    })
  }
}
```

The amplitudes 46 and 15 keep the radius between 151 and 273. With up to 28 units of vertical displacement, the drawing stays within 301 units of the center along either axis. The canvas extends 400 units each way. Opposite signs on the time terms send the waves in opposite directions.

#### 3. Register the work and make its thumbnail

The highest internal ID in this edition is 14. Check that 15 is still free before using it. Keep these four references together.

1. In `render()` in `art.js`, append `, '123448 020914 68ffea'` after the final palette string `'0a254b 02071a 72bfff'`. Append `, tidalLace` after `neurons` in the drawing function array. Keep all existing `null` slots.
2. In `math.js`, add a comma after entry 14 in `mathNotes`, then insert this entry for ID 15.

```js
15: [
  'Counter-rotating waves',
  'r = 212 + 46 sin(3u + a − p)\n    + 15 cos(7u − 2a + 2p)',
  'The angle u runs along one thread. The offset a varies by thread. As p = 2πt/8 advances, three broad folds and seven fine ripples travel in opposite directions.',
  'The radius stays between 151 and 273 drawing units. Each loop also shifts vertically by 28 sin(a + p). The threads repeat after eight seconds. The background stars follow a different clock.'
]
```

3. In `index.html`, insert this card immediately before `</main>`. The viewer reads the card’s `h2`, `p`, and `div`.

```html
<article class="thumb" data-kind="Mathematics" data-index="15">
  <a class="image" href="#work-16" aria-label="View Tidal Lace">
    <img src="15.jpg" alt="Tidal Lace">
    <span class="play">▶</span>
  </a>
  <h2>Tidal Lace</h2>
  <p>Counter-rotating waves</p>
  <div hidden>Three broad folds travel against seven fine ripples.</div>
</article>
```

4. Open `index.html` in a browser, append `#work-16` to the address, and reload. The thumbnail will be missing until you create it. Check motion and **Model notes** with 36 threads, then reload with 180. Choose a density before running this snippet in the browser’s developer console. Save the downloaded `15.jpg` beside `index.html` and refresh. The preview uses the same one-second mark as the viewer’s opening frame.

```js
{
  const cover = document.createElement('canvas')
  cover.width = cover.height = 800
  render(cover.getContext('2d'), 15, 1)
  const link = document.createElement('a')
  link.download = '15.jpg'
  link.href = cover.toDataURL('image/jpeg', 0.94)
  link.click()
}
```

> **Prompt C · Check the wiring**<br>
> Verify that all existing IDs and links are intact. Check that the new palette, drawing function, mathNotes entry, and card use ID 15 and the URL ends in #work-16. If the card opens on a blank canvas, investigate the first console error. Leave the existing works and logo untouched.

#### 4. Compare revisions at matching times

> **Prompt D · Change one variable**<br>
> Compare the original and revised versions at 1, 3, and 5 seconds. Reduce only the fine ripple amplitude from 15 to 10. Keep thread count, color, broad folds, and playback speed fixed. Update the formula and the bounds in Model notes to match. List anything you could not verify.

In the thumbnail snippet from step 3, set the last argument of `render()` to 1, 3, and 5 in turn. Save each image with the version and time in its filename, then compare the two versions side by side at each time.

With the amplitude set to 10, the radius stays between 156 and 268. Inspect the frame at one second. If you keep this version, regenerate `15.jpg` using the snippet in step 3.

| Symptom | First test |
|---|---|
| The strands move in lockstep | Check that the per-thread phase `a` appears in the formula. |
| The points flicker like static | Keep each particle’s initial values stable across frames. |
| The center turns white | Lower the opacity of overlapping strokes under `lighter` compositing. |
| Motion stutters on a phone | Test 180 versus 120 threads, then 144 versus 96 segments separately. Compare frame times. |
| Refresh opens the wrong work | Check the ID independently of grid position, then open the deep link directly. |

On desktop and a small screen, check the first work, the new work, and navigation from the last work back to the first. Test pause, resume, rotation, and reduced motion. The viewer caps the canvas at 1,350 pixels per side and skips draws less than 31 ms apart. Actual frame rate depends on the device and scene.

#### Adapt the method to a different work

Describe the shape and the motion separately. Turning “make it dreamier” into a set of visible constraints gives you a way to judge the first pass.

> **Prompt E · Design your own study**<br>
> On a separate practice branch, make a silver seed sphere inspired by the hairs of Dandelion and the slow folds of Spherical Harmonics. Place 240 anchors on a sphere using the golden angle. Attach 16 filaments to each. Fix each root and limit tip displacement to six units. Assign each filament a phase once. Keep the sphere still so I can judge the tips. Start with 48 anchors. Show the equation first. After implementation, compare root positions at 0 and 4 seconds.

Let $s$ run from 0 at the root to 1 at the tip. A displacement of $d_i(s,t)=6s^2\sin(2t+\phi_i)$ perpendicular to the filament satisfies both constraints. Reduce 6 for a smaller excursion or 2 for slower motion.

#### 5. Optional · Export a fixed number of frames to MP4

The gallery has no built-in video encoder. Save this Python script as `export_video.py` in the repository root. It works with the original gallery. ID 10 selects Radiolaria. Switch to ID 15 after completing the exercise. You need Python 3, Playwright’s Chromium, and FFmpeg with `libx264` available on your path. ID 10 produces `work-11.mp4` and ID 15 produces `work-16.mp4`. The script refuses to overwrite an existing file.

```python
from pathlib import Path
import base64
import subprocess
from playwright.sync_api import sync_playwright

art_id, fps, seconds, size = 10, 30, 8, 1080
root = Path(__file__).resolve().parent
out = root / f"work-{art_id + 1}.mp4"
if out.exists():
    raise FileExistsError(out)

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(reduced_motion="reduce")
    page.goto((root / "index.html").as_uri())
    page.evaluate("""size => {
      window.frameCanvas = document.createElement('canvas')
      frameCanvas.width = frameCanvas.height = size
    }""", size)
    cmd = [
        "ffmpeg", "-n", "-loglevel", "error", "-f", "image2pipe",
        "-framerate", str(fps), "-vcodec", "png", "-i", "pipe:0",
        "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out)
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for n in range(fps * seconds):
            image = page.evaluate("""([id, time]) => {
              render(frameCanvas.getContext('2d'), id, time)
              return frameCanvas.toDataURL('image/png').split(',')[1]
            }""", [art_id, n / fps])
            encoder.stdin.write(base64.b64decode(image))
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed")
    browser.close()
```

```bash
python -m pip install playwright
python -m playwright install chromium
ffmpeg -version
python export_video.py
```

The script samples $t=n/30$ for frames 0 through 239. Rendering can take longer than eight seconds, but the silent square clip lasts eight seconds and excludes the menus and logo. **A clip of a given duration need not loop seamlessly.** The threads in Tidal Lace return to their starting positions after eight seconds. The shared background stars have different periods. For a seamless loop, freeze the stars for this piece or give them an eight-second cycle. Check positions and motion on both sides of the cut.

#### 6. Review and publish

This repository keeps the source on `main` and publishes from the root of `gh-pages`. Do not assume a push to one updates the other. Check **Settings → Pages** in your repository, then publish the reviewed commit to the configured branch. Verify the public images, equations, and deep links. Use your own fork for experiments. The export script and video can stay local.

**Design credit.** The gallery adapts [Multiverse by HTML5 UP](https://html5up.net/multiverse) by AJ. Changes include the grid, viewer, animated logo, mathematical notes, and navigation. Retain the template credit and [license file](LICENSE.txt) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
