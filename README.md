# Living Mathematics

[갤러리 열기](https://kisunyoon.github.io/living-math/) · [한국어](#ko) · [English](#en) · [제작 실습](#lab-ko) · [Hands-on tutorial](#lab-en)

[![민들레 홀씨 · Dandelion](2.jpg)](https://kisunyoon.github.io/living-math/#work-3) | [![구면조화함수 · Spherical Harmonics](9.jpg)](https://kisunyoon.github.io/living-math/#work-10) | [![방산충 · Radiolaria](10.jpg)](https://kisunyoon.github.io/living-math/#work-11)
:---:|:---:|:---:
Dandelion | Spherical Harmonics | Radiolaria

<a id="ko"></a>

## 한국어 · 수학으로 움직임을 그리기

[**Radiolaria**](https://kisunyoon.github.io/living-math/#work-11)를 열고 바깥 구의 원 하나를 잠시 따라가 보세요. 옆의 원이 커지는 동안 이 원은 작아집니다. 시선을 뒤로 물리면 두 겹의 골격이 서로 반대 방향으로 돕니다. 이 작품을 만들면서 던진 질문은 단순했습니다. **골격과 가시는 그대로 둔 채, 표면의 원만 제각기 꿈틀거리게 하려면 어떻게 해야 할까?**

이 저장소에는 그 질문에 대한 답이 코드로 남아 있습니다. 제작자는 어떤 움직임을 살리고 어디를 고칠지 정했습니다. AI의 도움을 받아 그 의도를 JavaScript로 옮기고 여러 차례 다듬었습니다. 관람자가 작품을 열면 브라우저가 매 순간 점과 선의 위치를 계산해 화면에 그립니다. 작품을 재생하는 데 AI 모델이나 API 키가 필요하지 않습니다.

### 갤러리 사용법

[온라인 전시](https://kisunyoon.github.io/living-math/)에서 작품을 선택하거나, 저장소를 내려받아 `index.html`을 여세요. 빌드나 패키지 설치 없이 실행됩니다. 좌우 방향키나 스와이프로 작품을 넘기고, 스페이스바 또는 화면 탭으로 멈추고 다시 재생할 수 있습니다. **Slideshow**는 약 15초마다 다음 작품으로 넘어갑니다. 이 시간은 작품의 길이나 반복 주기와 무관합니다.

### 첫 번째 토론 · 영상을 생성할까, 움직임을 코드로 그릴까

여기서는 텍스트나 참고 이미지를 영상 생성 모델에 입력해 짧은 클립을 얻는 작업과, AI의 도움으로 그림을 그리는 프로그램을 작성하는 작업을 비교합니다. 아래 두 토론은 세 직무의 판단 기준을 대화 형식으로 재구성한 것입니다. 실제 인물의 발언을 인용하지 않았습니다.

**AI 영상 제작자**　“수중의 빛과 해파리의 반투명한 질감을 탐색할 때는 먼저 짧은 클립 몇 개를 만들어 보겠습니다. 카메라의 움직임과 조명, 물의 질감을 한꺼번에 검토할 수 있죠. 코드로 시작하면 무엇을 그릴 수 있는지에 맞춰 상상력을 제한할 위험도 있습니다.”

**프로그래머**　“그런데 시안이 마음에 든 다음에 ‘촉수의 끝만 덜 흔들리게 해 달라’는 요청이 오면요? 이 저장소의 `jelly()` 함수에서 `s`는 촉수 위의 위치를 나타냅니다. 끝으로 갈수록 커지는 항만 줄이고 몸통의 수축 주기는 그대로 둘 수 있습니다. 수정 전후를 같은 시각에 그리면 차이도 확인할 수 있고요.”

**AI 영상 제작자**　“영상 모델에도 마스크나 참조 프레임을 활용하는 편집 방법이 있습니다. 다만 두 장면의 분위기가 비슷한지 판단하는 일과 원 390개의 지름이 하나하나 12% 이내에서 변하는지 확인하는 일은 다르죠. 후자라면 수치로 검사할 수 있는 쪽이 유리하겠군요.”

**웹 UI 디자이너**　“관람자의 기기도 생각해야 합니다. 이 갤러리의 민들레 한 송이에는 솜털만 330 × 32 = 10,560가닥입니다. 목록에서 여덟 작품을 동시에 그리면 첫인상부터 버벅일 수 있습니다. 목록은 JPG로 보여 주고, 선택한 한 점만 움직이게 합시다. 고정된 연출을 그대로 보여 주는 상영이라면 인코딩한 영상이 더 적합할 수도 있습니다.”

**결론**　이 전시에서는 관람자가 한 작품을 오래 바라보고, 제작자는 작은 변화만 반복해서 조정합니다. 그래서 움직임의 규칙을 소스로 보관합니다. 실사에 가까운 질감이나 복잡한 카메라 연출을 빠르게 탐색할 때는 생성형 영상도 좋은 선택입니다. 두 방식 모두 최종 결과를 MP4로 전달할 수 있습니다.

| 판단 기준 | 생성형 영상 클립 | 이 갤러리의 실시간 드로잉 |
|---|---|---|
| 수정 단위 | 프롬프트, 참고 이미지, 구간, 마스크 등 | 함수, 좌표, 진폭, 위상, 색상 등 |
| 같은 장면 재검토 | 선택한 원본 클립과 생성 설정을 보관 | 코드 버전, 시각, 난수 시드, 화면 크기를 고정해 다시 그림 |
| 시간 | 클립의 길이와 연결 지점을 편집 | 열어 둔 동안 계속 계산 가능. 매끄러운 반복은 별도로 설계 |
| 상호작용 | 플레이어 제어, 구간 선택, 클립 전환 | 재생 제어 외에 포인터나 데이터로 수식 자체를 바꿀 수 있음 |
| 비용과 제약 | 생성·수정 비용, 인코딩, 저장 및 전송량 | 구현·검증 시간, 브라우저의 연산량과 배터리 사용량 |

**같은 시각을 다시 그리면 무엇이 같을까?** `render()`는 프레임마다 난수 상태를 43으로 되돌립니다. 같은 순서로 난수를 쓰면 점의 배치가 유지됩니다. 중간에 난수 호출을 하나 추가하면 뒤의 값도 달라집니다. 브라우저와 그래픽 환경에 따라 선의 가장자리가 조금씩 다르게 보일 수도 있습니다.

### 실제 수정 사례 · 골격의 움직임을 유지하며 원의 크기만 바꾸기

[art.js](art.js)의 `poreScale(i, time)`은 바깥쪽 원 390개에 각각 두 진동을 배정합니다. 원의 번호를 $i$, 시간을 초 단위의 $t$라 하면 지름에 곱하는 배율은 다음과 같습니다.

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i)
$$

두 사인값이 각각 −1과 1 사이이므로 $0.88 \le f_i(t) \le 1.12$입니다. 이는 허용 범위입니다. 모든 원이 매번 양 끝값에 도달한다는 뜻은 아닙니다. 원마다 각주파수와 위상의 초깃값을 한 번씩 정해 두고, 화면에 투영된 타원의 두 반지름에 같은 배율을 곱합니다. 덕분에 구가 돌면서 원이 납작해 보이는 효과와 원 자체가 커졌다 작아지는 효과를 따로 조절할 수 있습니다.

**직접 바꿔 보기.** `poreScale`의 두 계수 `.085`, `.035`를 각각 `.0425`, `.0175`로 바꾸면 최대 변동 폭이 ±6%가 됩니다. 진동 주기와 가시, 골격은 그대로입니다. 이 변경을 게시한다면 [math.js](math.js)의 10번 해설에 적힌 12%도 고치세요.

### 두 번째 토론 · AI에 무엇을 어떤 순서로 요청할까

**프로그래머**　“기존 작품을 복제한 뒤 수식부터 바꾸면 빠릅니다. 다만 이 저장소는 전시 순서와 작품 번호가 다릅니다. 배열의 빈칸을 지우면 다른 작품의 링크가 엉뚱한 그림으로 연결될 수 있습니다.”

**웹 UI 디자이너**　“복제하기 전에 작은 목록 이미지부터 생각해 봅시다. 민들레와 새 작품을 160픽셀로 줄였을 때도 구별할 수 있나요? 확대했을 때만 보이는 디테일을 먼저 만들면 구도가 약해도 알아차리기 어렵습니다.”

**AI 영상 제작자**　“정지 화면만 승인받아도 문제가 생깁니다. 모든 선이 같은 순간에 방향을 바꾸면 기계처럼 보입니다. 적은 수의 선으로 움직임을 먼저 보고, 외곽선은 천천히 움직이되 안쪽의 결은 다른 박자로 흐르도록 합시다.”

**합의한 순서**　작은 정지 화면으로 형태를 정하고, 적은 수의 선으로 동작을 시험합니다. 이후 한 번에 한 변수씩 조정하고, 마지막에 갤러리와 연결해 실제 감상 크기에서 검사합니다. 다음 예제는 이 순서를 따릅니다.

<a id="lab-ko"></a>

### 제작 실습 · 아홉 번째 작품 Tidal Lace 만들기

청록색 실이 세 갈래로 굽고, 그 위를 더 작은 주름이 반대 방향으로 흐르는 작품입니다. **아래 코드는 실습용**이며 현재 온라인 전시는 여덟 점입니다. 프롬프트는 작업을 재현하기 위해 새로 쓴 예시입니다.

#### 1. 수정할 사본과 기준 화면 준비

Git을 사용한다면 다음과 같이 별도 브랜치를 만드세요. 이미 복제했다면 해당 폴더에서 마지막 명령만 실행하면 됩니다.

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

AI 코딩 도구에 저장소를 열어 주거나 아래 파일을 첨부하세요. 첫 요청에서는 코드를 고치지 말고 연결 관계를 확인합니다.

| 파일 | 확인할 내용 |
|---|---|
| [index.html](index.html) | 작품 카드, 순서, 영문 설명, 링크, 작품 수 |
| [art.js](art.js) | 팔레트, 그리기 함수 목록, 좌표계와 시간 |
| [math.js](math.js) | 작품 번호별 수학 제목, 수식, 변수 해설 |
| [gallery.js](gallery.js) | 재생 시계, 확대 화면, 스와이프, 슬라이드 쇼, SVG 로고 |
| [main.css](main.css) | 화면 크기별 격자와 감상 화면 |
| [2.jpg](2.jpg) 등 | 목록용 정지 이미지. 재생에 쓰는 영상 프레임과 별개 |

> **프롬프트 A · 코드 읽기**<br>
> 위 다섯 파일을 읽고 Dandelion을 클릭했을 때 어떤 번호로 어떤 함수와 수식을 찾는지 추적해 줘. 기존 링크를 유지하면서 한 작품만 추가하려면 어디를 바꿔야 하는지 알려 줘. 아직 파일을 편집하지 마.

첫 번째 카드의 `data-index="2"`를 따라가면 그리기 함수 `puff()`와 수식 해설 `mathNotes[2]`를 찾을 수 있습니다. 주소는 [#work-3](https://kisunyoon.github.io/living-math/#work-3)입니다. 링크의 숫자는 내부 번호에 1을 더한 값입니다.

#### 2. 형태와 움직임을 따로 지시하기

> **프롬프트 B · 첫 시안**<br>
> Tidal Lace라는 정사각형 작품을 설계해 줘. 남색 바탕 위에 청록색 실 36개로 중앙에 속이 빈 고리를 그려. 카메라는 고정하고 큰 굴곡 세 개가 작은 주름 일곱 개와 반대 방향으로 흐르게 해 줘. 800 단위 화면에서 중심은 (0, 0)이야. art.js의 line, S, C, T, t를 재사용해. 새 라이브러리나 타이머는 추가하지 마. 우선 그리기 함수 하나와 각 계수의 의미만 보여 줘.

다음 구현을 직접 사용해도 됩니다. 먼저 `count = 36`으로 시험한 뒤 최종 밀도인 180으로 높이세요. `art.js` 맨 아래에 추가합니다.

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

[Back to the English tutorial](#wire-en)

큰 굴곡의 진폭은 46이고 잔주름의 진폭은 15입니다. 따라서 반지름은 151~273이고, 세로 변위 28을 더해도 중심에서 위아래로 301을 넘지 않습니다. 화면의 반폭은 400입니다. 시간 위상의 부호가 서로 달라 두 무늬가 반대 방향으로 흐릅니다.

#### 3. 갤러리에 연결하고 목록 이미지 만들기

이 버전의 마지막 내부 번호는 14입니다. 다음 작업에서는 먼저 15가 비어 있는지 확인하세요. 아래 네 군데에 같은 번호를 사용합니다.

1. `art.js`의 `render()`에서 마지막 팔레트 문자열 `'0a254b 02071a 72bfff'` 뒤에 `, '123448 020914 68ffea'`를 추가합니다. 같은 함수 안의 그리기 함수 배열에서 `neurons` 뒤에 `, tidalLace`를 추가합니다. 기존 `null` 자리는 유지합니다.
2. `math.js`의 `mathNotes`에서 14번 항목 뒤에 쉼표를 찍고 다음 항목을 넣습니다.

<a id="note-code"></a>

```js
15: [
  'Counter-rotating waves',
  'r = 212 + 46 sin(3u + a − p)\n    + 15 cos(7u − 2a + 2p)',
  'The angle u runs along one thread. The offset a varies by thread. As p = 2πt/8 advances, three broad folds and seven fine ripples travel in opposite directions.'
]
```

[Back to the English tutorial](#wire-en)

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

[Back to the English tutorial](#wire-en)

4. `index.html`을 새로 열고 브라우저 개발자 도구의 콘솔에서 아래 코드를 실행합니다. 내려받은 `15.jpg`를 `index.html` 옆에 저장하고 새로 고칩니다. 작품을 처음 열었을 때와 같은 1초 지점의 그림을 저장합니다.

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

[Back to the English tutorial](#compare-en)

> **프롬프트 C · 연결 검토**<br>
> 기존 작품 번호와 링크를 보존했는지 확인해 줘. 새 작품의 팔레트, 함수, mathNotes, 카드가 모두 15번을 쓰고 주소가 #work-16인지 확인해. 새 카드가 보이는데 캔버스가 비면 브라우저 콘솔의 첫 오류부터 조사해 줘. 기존 작품과 로고는 수정하지 마.

#### 4. 같은 장면끼리 비교하며 다듬기

> **프롬프트 D · 한 번에 한 변수**<br>
> 같은 시각 1초, 3초, 5초에서 원본과 수정본을 비교해 줘. 가는 주름의 진폭만 15에서 10으로 줄여. 실의 수와 색, 큰 굴곡, 재생 속도는 고정해. 수식과 설명도 실제 계수에 맞춰 줘. 확인하지 못한 사항은 별도로 적어 줘.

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

이때 뿌리에서 끝까지의 위치를 $s$라 두고 $0 \le s \le 1$에서 $d_i(s,t)=6s^2\sin(2t+\phi_i)$를 실과 수직인 방향의 변위로 쓰면 두 조건이 모두 성립합니다. 더 잔잔한 느낌을 원하면 6을, 더 느린 움직임을 원하면 2를 먼저 줄여 보세요.

#### 5. 선택 사항 · 정해진 프레임 수로 MP4 만들기

갤러리 자체에는 영상 변환 기능이 없습니다. 아래 예제는 **기존 작품에도 바로 사용**할 수 있습니다. Python 3, Playwright의 Chromium, `libx264`를 지원하는 FFmpeg가 필요합니다. 아래 내용을 저장소 루트에 `export_video.py`로 저장하세요. 기본값 10은 Radiolaria이고 실습을 마쳤다면 15로 바꿀 수 있습니다.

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

[Back to the English tutorial](#video-en)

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

## English · Drawing motion with mathematics

Open [**Radiolaria**](https://kisunyoon.github.io/living-math/#work-11) and follow one ring on the outer shell. It shrinks as its neighbor expands. Step back and you can see two lattices turning in opposite directions. One request shaped this piece: **Can each ring stir independently while the lattice and spines keep moving exactly as before?**

The answer lives in the source code. The artist decided which details to preserve and which to change. AI helped translate those decisions into JavaScript. During playback, the viewer’s browser draws the points and curves as time advances. No model or API key is needed to watch.

### Visit the gallery

[Open the exhibition](https://kisunyoon.github.io/living-math/) or download this repository and open `index.html` in a modern browser. The gallery requires no build step or external packages. Swipe or use the arrow keys to change works. Tap the canvas or press Space to pause and resume. **Slideshow** advances about every 15 seconds. That interval determines how long a work stays on screen, independently of its animation cycle.

### Discussion 1 · When should we draw motion in code?

This comparison covers two workflows. In one, a video model generates a clip from text or a reference image. In the other, AI helps write a program that draws the scene. Both discussions below are editorial reconstructions of three professional perspectives. They do not quote outside reviewers.

**AI video artist** — “For a study of light passing through a jellyfish, I’d start with a few short clips. They let me explore camera movement, translucency, and underwater lighting together. Starting with code might narrow my imagination to what I already know how to draw.”

**Programmer** — “What happens when the director likes the shot but wants only the tips of the tentacles to sway less? In `jelly()`, the variable `s` measures progress along a tentacle. I can reduce a term that grows toward the tip, leave the rhythm of the bell alone, and compare the two versions at the same instant.”

**AI video artist** — “Masks and reference frames can guide a local edit, too. But there’s a difference between asking whether a shot feels right and checking whether all 390 rings stay within 12% of their original diameter. For the latter, I want a measurement.”

**Web UI designer** — “Consider the device, too. Dandelion alone draws 330 × 32 = 10,560 fine hairs. Animating every tile could make the gallery slow before anyone opens a work. Use stills in the grid and animate one piece at a time. For a fixed screening, an encoded clip may be the better choice.”

**Decision.** This gallery invites long viewing and small, precise revisions. We keep the rules of motion in source control. A video model is useful for exploring textures, performances, or camera moves that would be costly to construct by hand. Either workflow can deliver an MP4.

| Question | Generated clip | Live drawing in this repository |
|---|---|---|
| What can I edit? | Prompts, references, masks, and selected intervals | Functions, coordinates, amplitudes, phases, and colors |
| How do I revisit a shot? | Keep the chosen clip and generation settings | Fix the code revision, time, random seed, and canvas size |
| How long does it run? | Edit the duration and transitions | Run while the viewer is open. A seamless loop takes extra design. |
| How can a viewer participate? | Seek, pause, or switch clips | Playback controls now, with the option to map input directly to a formula |
| Where are the costs? | Generation, revisions, encoding, storage, and delivery | Implementation, testing, browser computation, and battery use |

**Limits of repeatability.** Each call to `render()` resets the scene’s random state to 43. The layout stays stable if the calls occur in the same order. Inserting a random draw can shift all subsequent values. Edge pixels can also differ across browsers and graphics systems.

### A real edit · Change only the rings

In [art.js](art.js), `poreScale(i, time)` assigns two oscillations to each of the 390 outer rings. For ring $i$ at time $t$ in seconds, the diameter multiplier is

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i).
$$

Each sine term before scaling lies between −1 and 1, so $0.88 \le f_i(t) \le 1.12$. These bounds hold even if a ring never reaches either extreme. The program samples angular frequencies and initial phases once per ring, then multiplies both radii of its projected ellipse by the same factor. This separates the pulse from the apparent flattening caused by rotation.

**Try a small edit.** In `poreScale`, replace `.085` and `.035` with `.0425` and `.0175`. That reduces the maximum deviation to ±6% without changing the frequencies, spines, or lattice. If you publish this version, update the percentage in entry 10 of [math.js](math.js).

### Discussion 2 · What should the AI do first?

**Programmer** — “I’d adapt an existing drawing function. First I’d trace its identifiers. The order of the exhibition differs from the numbering in the renderer. Removing a gap in the array could send an old link to a different work.”

**Web UI designer** — “Before we copy anything, can we tell the new piece from Dandelion at 160 pixels across? It’s easy to spend hours on details that only appear at full size and miss a weak silhouette.”

**AI video artist** — “A still can hide a problem, too. If every strand reverses direction at once, the whole object looks mechanical. Let’s test a few strands in motion. Keep the outline slow and let the fine detail move at a different pace.”

**Agreed sequence.** Check the silhouette at thumbnail size, test motion with a sparse drawing, then adjust one variable at a time. Connect the piece to the gallery and review it at its actual viewing size.

<a id="lab-en"></a>

### Hands-on tutorial · Build a ninth work, Tidal Lace

Three broad folds travel around a ring of turquoise threads. Seven finer ripples run the other way. This exercise is separate from the eight works on the live site. The prompts are reusable examples written for this guide. Both language editions link to the same executable snippets.

#### 1. Make a working copy and establish a baseline

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

If you already have a clone, run just the last command from its root. Open the repository in your coding assistant or attach the five source files below. Ask for a reading of the code before requesting edits.

| File | What to look for |
|---|---|
| [index.html](index.html) | Cards, display order, English captions, links, and any work counts |
| [art.js](art.js) | Palettes, drawing functions, coordinates, and time |
| [math.js](math.js) | A title, formula, and explanation for each ID |
| [gallery.js](gallery.js) | Clock, viewer, swipe controls, slideshow, and SVG logo animation |
| [main.css](main.css) | Responsive grid and viewer layout |
| [2.jpg](2.jpg) and other numbered images | Still previews used by the grid |

> **Prompt A · Trace the code**<br>
> Read the five files. Trace a click on Dandelion from its card to its drawing function and equation. Identify the minimum edits needed to add one work while preserving all current links. Do not edit any files yet.

Check the answer against the first card. It uses `data-index="2"`, calls `puff()`, and looks up `mathNotes[2]`. The link is [#work-3](https://kisunyoon.github.io/living-math/#work-3). The number in the URL is the internal ID plus one.

#### 2. Direct the shape and the motion separately

> **Prompt B · Sketch a first pass**<br>
> Design a square piece called Tidal Lace. Draw a hollow ring of 36 turquoise threads on navy. Lock the camera. Send three broad folds in one direction and seven fine ripples in the other. Use an 800-unit square centered at (0, 0). Reuse line, S, C, T, and t from art.js. Add no library or timer. Show just the drawing function and explain each coefficient.

Append the [drawing function](#draw-code) to `art.js`. Start with `count = 36`, then raise it to 180. The amplitudes 46 and 15 keep the radius between 151 and 273. With up to 28 units of vertical displacement, the drawing stays within 301 units of the center along either axis. The canvas extends 400 units each way. Opposite signs on the time terms send the waves in opposite directions.

<a id="wire-en"></a>

#### 3. Register the work and make its thumbnail

The highest internal ID in this edition is 14. Check that 15 is still free before using it. Keep these four references together.

1. In `render()` in `art.js`, append `, '123448 020914 68ffea'` after the final palette string `'0a254b 02071a 72bfff'`. Append `, tidalLace` after `neurons` in the drawing function array. Keep all existing `null` slots.
2. In `math.js`, add a comma after entry 14 in `mathNotes`, then insert [entry 15](#note-code).
3. In `index.html`, insert the [new card](#card-code) immediately before `</main>`. The viewer reads the card’s `h2`, `p`, and `div`.
4. Reload `index.html`. Run the [thumbnail snippet](#cover-code) in the browser’s developer console. Save the downloaded `15.jpg` beside `index.html` and refresh. The preview uses the same one-second mark as the viewer’s opening frame.

> **Prompt C · Check the wiring**<br>
> Verify that all existing IDs and links are intact. Check that the new palette, drawing function, mathNotes entry, and card use ID 15 and the URL ends in #work-16. If the card opens on a blank canvas, investigate the first console error. Leave the existing works and logo untouched.

<a id="compare-en"></a>

#### 4. Compare revisions at matching times

> **Prompt D · Change one variable**<br>
> Compare the original and revised versions at 1, 3, and 5 seconds. Reduce only the fine ripple amplitude from 15 to 10. Keep thread count, color, broad folds, and playback speed fixed. Update the formula and explanation to match. List anything you could not verify.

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

<a id="video-en"></a>

#### 5. Optional · Export a fixed number of frames to MP4

The gallery has no built-in video encoder. Save the [Python export script](#export-code) as `export_video.py` in the repository root. It works with the original gallery. ID 10 selects Radiolaria. Switch to ID 15 after completing the exercise. You need Python 3, Playwright’s Chromium, and FFmpeg with `libx264` available on your path.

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
