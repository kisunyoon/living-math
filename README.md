# Living Mathematics

[Colloidal Glass · 실험 궤적과 브라운 동역학 비교 / Experiment and simulation](https://kisunyoon.github.io/living-math/Colloidal-Glass.html) · [C++ 모델, 분석 코드, 군집 통계 / Source and statistics](simulations/colloidal-glass/)

[Colloidal Gel · C++ 시뮬레이션 및 재현 방법 / Source & reproduction](simulations/colloidal-gel/) · [gel.cpp](simulations/colloidal-gel/gel.cpp) · [17 runs](simulations/colloidal-gel/summary.csv)

[갤러리 열기](https://kisunyoon.github.io/living-math/) · [한국어](#ko) · [English](#en) · [제작 실습](#lab-ko) · [Hands-on tutorial](#lab-en)

[![민들레 홀씨 · Dandelion](2.jpg)](https://kisunyoon.github.io/living-math/#work-3) | [![구면조화함수 · Spherical Harmonics](9.jpg)](https://kisunyoon.github.io/living-math/#work-10) | [![방산충 · Radiolaria](10.jpg)](https://kisunyoon.github.io/living-math/#work-11)
:---:|:---:|:---:
Dandelion | Spherical Harmonics | Radiolaria

<a id="ko"></a>

## 100% 코드로만 만든 실시간 애니메이션

**[Living Mathematics](https://kisunyoon.github.io/living-math/)에 전시된 모든 작품의 애니메이션은 100% 코드로만 생성됩니다.** 각 프레임을 그릴 때 외부 이미지 파일이나 동영상 파일을 전혀 사용하지 않습니다. 저장소의 JPG 파일은 작품 목록에 표시하는 미리보기용 정지 이미지입니다.

제작자는 원하는 장면과 움직임을 말로 설명하고, AI에게 **그 장면을 화면에 그리는 프로그램**을 작성해 달라고 요청했습니다. 관람자가 작품을 열면 브라우저가 이 프로그램을 실행해 매 순간 달라지는 장면을 그립니다.

### 바람에 흔들리는 민들레를 만드는 두 가지 방법

어두운 배경에 하얀 민들레 홀씨가 산들바람에 흔들리는 모습을 떠올려 보세요. 같은 장면을 묘사해도 AI에게 영상 한 편을 만들어 달라고 할 때와 애니메이션 코드를 짜 달라고 할 때는 작업 과정이 달라집니다.

| 작업 | AI로 영상을 생성할 때 | AI와 함께 코드를 작성할 때 |
|---|---|---|
| 첫 요청의 예 | “민들레 솜털이 산들바람에 흔들리는 영상을 만들어 줘.” | “브라우저에서 민들레 솜털이 산들바람에 흔들리도록 코드를 짜 줘.” |
| 첫 시안 확인 | 생성된 영상 클립을 재생합니다. | 코드를 실행해 움직임을 살펴봅니다. |
| “솜털 끝만 조금 덜 흔들리게 해 줘.” | 도구에 따라 영역을 지정해 편집하거나, 장면을 다시 생성해 결과를 고릅니다. | 솜털 끝이 흔들리는 폭을 줄인 뒤, 같은 시점의 화면을 놓고 수정 전후를 비교합니다. |

**참고 그림이나 수식을 미리 준비할 필요는 없습니다.** 원하는 모습과 움직임을 함께 설명하면 AI가 어떤 도형을 어떻게 배치할지, 시간에 따른 변화를 어떤 수식으로 나타낼지 제안할 수 있습니다. 제작자는 시안을 보며 어떤 움직임이 자연스러운지, 어디를 더 다듬을지 판단합니다.

<a id="prompts-ko"></a>

### 세 가지 출발점과 프롬프트 예시

“수학적으로 모델링하고 JavaScript로 구현해 줘”라는 요청에 **무엇을 계산할지, 결과물을 어떤 형태로 받을지, 무엇을 확인할지**까지 덧붙여 보세요. 다음 프롬프트는 다양한 소재에 응용할 수 있습니다.

> 장면을 점, 선, 곡면 같은 기본 요소로 나눠 줘. 각 요소의 초기 형태와 위치를 정하고, 시간이 흐르면 위치나 크기가 어떻게 달라지는지 수식으로 표현해 줘. 수식의 각 변수가 화면에서 무엇을 바꾸는지 설명해 줘. 그 수식을 JavaScript 함수로 구현하고, 프레임마다 경과 시간을 바탕으로 좌표를 계산해 Canvas 2D로 그려 줘. 브라우저에서 바로 열 수 있는 HTML 파일 하나로 만들어 줘. 움직임의 폭과 속도를 따로 조절하는 방법도 알려 줘.

아래 세 예시는 각각 따로 쓸 수 있습니다. 두 번째 프롬프트를 사용할 때는 참고 이미지를 첨부하세요.

#### 1. 원하는 장면을 말로 묘사하기 · [Dandelion](https://kisunyoon.github.io/living-math/#work-3)

> 짙은 청록색 배경에 하얀 민들레 홀씨가 둥글게 모여 있는 모습을 그려 줘. 멀리서는 하나의 구처럼 보이되 가까이서는 솜털 수천 가닥이 하나하나 구별되게 해 줘. 줄기와 홀씨가 모인 부분는 산들바람에 천천히 기울고, 솜털은 다발마다 조금씩 다른 박자로 휘어지게 해 줘.
>
> 솜털 다발을 구면에 고르게 배치한 뒤 평면에 투영하는 방법을 골라 줘. 솜털은 밑동이 다발에 고정된 채 끝으로 갈수록 더 많이 휘게 해 줘. 한 가닥을 따라 밑동에서 끝까지 이동할 때, 위치와 시간에 따라 휘어지는 정도가 어떻게 달라지는지 수식으로 나타내 줘. 다발마다 흔들리는 시점을 조금씩 달리하되 프레임이 바뀔 때마다 위치가 갑자기 튀지 않게 해 줘.
>
> 사용한 수식과 변수의 의미를 설명하고, JavaScript와 Canvas 2D로 구현해 HTML 파일 하나에 담아 줘. 전체가 기우는 속도는 그대로 두고 솜털이 휘는 폭만 절반으로 줄이려면 코드에서 어느 값을 바꾸면 되는지도 보여 줘.

**이 요청을 받으면 AI는 어떤 작업을 할까요?**

1. **민들레의 기하학적 구조를 설계합니다.** 줄기, 중심에서 뻗는 가는 축, 축 끝에 달린 솜털 다발을 각각 어떤 곡선으로 그릴지 정합니다.
2. **솜털의 공간적 배치를 정합니다.** 다발의 중심을 구면에 배치하고 화면에 투영한 뒤 각 중심에서 솜털이 방사형으로 뻗도록 합니다.
3. **움직임을 표현할 함수를 고릅니다.** 민들레 전체가 기우는 움직임과 각 다발의 솜털이 휘는 움직임을 구분해 모델링합니다.
4. **색상과 명암, 투명도를 설계합니다.** 앞뒤 다발의 밝기를 달리하고 여러 가닥이 겹쳐도 결이 보이도록 선의 투명도를 조절합니다.
5. **애니메이션 코드를 작성합니다.** 경과 시간을 수식에 대입해 각 점의 위치를 계산하고, 그 점들을 선으로 이어 매 프레임 다시 그립니다.

#### 2. 참고 이미지로 구도와 비율 정하기 · 해바라기

> 첨부한 해바라기 이미지에서 꽃의 지름이 화면 너비의 몇 퍼센트인지 추정해 줘. 씨앗이 모인 중심부의 지름과 꽃잎의 길이도 비교해 줘. 그 비율을 참고해 정사각형 화면 한가운데에 꽃의 중심을 놓고, 아래로 짧고 굵은 줄기를 그려 줘. 잎사귀는 생략해 줘.
>
> 꽃잎의 윤곽과 안쪽의 가는 결을 곡선으로 그려 줘. 바람이 불면 꽃잎의 밑동은 고정한 채 끝부분이 조금 늦게 따라오도록 해 줘. 갈색과 황토색 씨앗은 각자의 자리 근처에서 조금씩 움직이게 해 줘. 동심원 모양의 파동이 생기지 않도록 씨앗마다 움직임의 방향과 주기, 초기 위상을 한 번만 정해 줘.
>
> 꽃잎의 휘어짐과 씨앗의 변위를 각각 수식으로 설명하고, 모든 요소를 JavaScript와 Canvas 2D로 직접 그려 줘. 참고 이미지 없이도 실행되는 HTML 파일 하나로 만들어 줘. 꽃잎의 움직임은 유지한 채 씨앗의 이동 폭만 처음의 ⅔로 줄이는 방법도 알려 줘.

#### 3. 수학적 개념에서 출발하기 · [Spherical Harmonics](https://kisunyoon.github.io/living-math/#work-10)

> 어두운 바탕에 청록색 선과 점으로 이루어진 입체적인 곡면을 그려 줘. 세 개의 큰 능선이 축 주위를 천천히 돌고 그 위로 잔물결이 지나가게 해 줘. 카메라는 고정해 줘.
>
> 구면조화함수를 이용해 방향과 시간에 따라 중심에서 표면까지의 거리가 달라지도록 모델링해 줘. 어떤 항이 세 능선을 만드는지, 그 항을 왜 골랐는지 설명해 줘. 잔물결을 표현하는 항은 따로 더해 줘. 각도의 기준과 단위, 시간에 따라 변하는 위상을 명시해 줘. 반지름이 항상 양수가 되도록 계수를 정하고 그 근거를 보여 줘.
>
> 표면의 점을 3차원 직교좌표로 변환한 뒤 평면에 투영해 줘. JavaScript와 Canvas 2D로 구현해서 HTML 파일 하나로 만들어 줘. 능선의 회전 속도와 잔물결의 높이를 각각 조절할 수 있게 해 줘. 잔물결의 높이를 0으로 설정해도 세 능선이 계속 도는지 확인해 줘.

마지막 예시에서는 전시작의 조건을 한 가지 바꿨습니다. 전시작은 방사 좌표에 음수도 허용합니다. 이 값이 0을 지나 음수가 되면 점이 원점을 가로질러 반대편에 나타납니다. 예시에서는 이런 현상이 일어나지 않도록 반지름이 항상 양수여야 한다는 조건을 넣었습니다.

세 가지 방법을 섞어도 됩니다. 먼저 말로 시안을 요청한 뒤 이미지로 구도를 조정하고, 마음에 드는 움직임을 수식으로 설명해 달라고 할 수도 있습니다.

### 한 문장이 움직임이 되기까지

[**Dandelion**](https://kisunyoon.github.io/living-math/#work-3)에서 “끝으로 갈수록 더 많이 휘어지게”라는 표현이 어떻게 코드로 옮겨지는지 살펴보겠습니다. 솜털 한 가닥을 따라 밑동에서 끝까지의 위치를 $s$로 나타냅니다. 밑동에서 $s=0$, 끝에서 $s=1$입니다. [art.js](art.js)의 `puff()` 함수에서 솜털이 좌우로 휘는 정도를 나타내는 항은 다음과 같습니다.

$$
\Delta x = 6s^2\sin(3t+i)
$$

$t$는 초 단위의 재생 시간이고 $i$는 솜털 다발의 번호입니다. 이 항에 따른 변위는 밑동에서 0입니다. 중간에서는 좌우로 최대 1.5단위, 끝에서는 최대 6단위까지 움직입니다. 다발 번호에 따라 흔들리는 시점도 조금씩 달라집니다. **계수 6을 3으로 바꾸면 솜털이 휘는 폭만 절반으로 줄어듭니다.** 민들레 전체가 기우는 움직임과 다발의 배치는 그대로입니다.

수식을 몰라도 “민들레 전체가 흔들리는 모습은 그대로 두고, 솜털이 밑동을 기준으로 좌우로 휘는 폭만 절반으로 줄여 줘”라고 요청할 수 있습니다. 시안을 다시 보며 의도한 부분만 달라졌는지 확인해 보세요.

```mermaid
flowchart TD
  A["원하는 모습과 움직임 설명"] --> B["AI가 형태와 움직임을 코드로 구현"]
  B --> C["브라우저에서 시안 확인"]
  C --> D{"원하는 움직임인가?"}
  D -->|아니요| E["유지할 부분과 바꿀 부분을 구분해 요청"]
  E --> B
  D -->|예| F["수식 해설과 작은 화면에서의 동작 확인"]
  F --> G["GitHub Pages에 게시"]
```

### 작품을 열면 브라우저에서 어떤 일이 일어날까?

작품을 재생하는 동안에는 AI를 호출하지 않습니다. 브라우저가 재생 시간에 따라 점과 선의 위치를 계산하고, 그 결과를 바탕으로 한 프레임씩 그려 나갑니다.

```mermaid
flowchart TD
  A["GitHub Pages에서 파일 받기"] --> B["작품 목록에 JPG 미리보기 표시"]
  B --> C["작품 열기"]
  C --> D["gallery.js가 작품 번호와 재생 시간 전달"]
  D --> E["art.js가 좌표와 색을 계산해 Canvas 2D에 그리기"]
  E -->|재생 중| D
  C --> F["math.js에서 해당 작품의 수식과 해설 읽기"]
```

<a id="comparison-ko"></a>

### AI에게 코드를 요청하면 어떤 점이 유리하고 어떤 비용이 더 들까?

앞서 살펴본 민들레 장면을 다시 떠올려 보세요. **영상을 생성하는 방식**에서는 AI가 만든 클립을 편집한 뒤 완성된 영상을 재생합니다. **이 전시에서 택한 방식**에서는 AI가 작성한 코드를 다듬고, 관람자의 브라우저가 그 코드를 실행해 장면을 그립니다.

두 방식의 차이는 첫 시안이 나온 뒤에 특히 잘 드러납니다. **“지금의 구도가 마음에 들어. 솜털 끝이 흔들리는 폭만 절반으로 줄이고, 이 장면을 5분 동안 계속 보고 싶어.”** 이 요청을 두 방식으로 각각 어떻게 구현할 수 있을까요?

#### 코드로 만들 때의 장점

**1. 마음에 드는 부분을 유지하면서 움직임 하나만 정확히 바꿀 수 있습니다.**

영상 편집기에서 재생 속도를 절반으로 낮추면 민들레 전체가 느려집니다. 솜털 끝이 좌우로 움직이는 거리는 그대로입니다. 그 거리만 줄이려면 도구에 따라 영역을 지정해 다시 생성하거나, 솜털의 움직임을 따로 편집해야 합니다. 다시 생성한 장면에서는 원래 마음에 들던 솜털의 모양과 배치까지 달라질 수 있습니다.

[Dandelion](https://kisunyoon.github.io/living-math/#work-3)에서는 솜털이 휘는 폭을 정하는 계수만 6에서 3으로 바꾸면 됩니다. 다발의 배치와 민들레 전체가 기우는 속도는 그대로입니다. 이렇게 **원하는 움직임을 별도의 값으로 표현해 두면** 수정할 때마다 다른 부분을 다시 맞추는 수고가 줄어듭니다.

**2. 한 번에 한 요소만 바꿔 가며 여러 시안을 비교할 수 있습니다.**

생성한 클립 두 편도 같은 시점에서 비교할 수 있습니다. 다만 두 번째 클립에서 조명과 구도까지 바뀌었다면 어느 변화 때문에 더 자연스러워 보이는지 판단하기 어렵습니다.

이 전시에서는 솜털의 휘어짐을 정하는 값을 6, 4, 3으로 바꿔 가며 각 버전에서 1초, 3초, 5초가 지난 시점의 화면을 비교할 수 있습니다. [art.js](art.js)의 `render()`는 매 프레임 난수 생성기를 같은 초깃값으로 되돌립니다. 난수를 뽑는 순서도 같다면 각 솜털의 길이처럼 무작위로 정한 특징도 그대로 남습니다. Git에는 어떤 값을 바꿨는지 기록할 수 있습니다.

**3. 같은 코드를 활용해 장면을 더 오래 재생하거나 여러 버전을 만들 수 있습니다.**

8초짜리 클립을 5분 동안 재생하려면 같은 구간을 반복하거나, 뒤에 이어질 영상을 추가로 만들거나, 재생 속도를 조정해야 합니다. 이 전시에서는 8초가 지나도 프로그램이 재생 시간을 수식에 대입해 다음 장면을 그려 나갑니다. 따라서 5분 분량의 영상을 미리 생성해 둘 필요가 없습니다. 슬라이드 쇼의 15초는 다음 작품으로 넘어가는 간격입니다.

기존 코드에서 색상이나 진폭을 직접 바꾸면 새 시안을 만들 때마다 영상 생성 모델을 호출할 필요가 없습니다. 그만큼 **영상 생성에 드는 비용을 줄일 수 있습니다.** 다만 완성된 클립의 색만 보정하려면 일반 영상 편집기로도 충분합니다.

#### 코드로 만들 때 추가로 드는 비용과 주의할 점

여기에는 도구 이용료뿐 아니라 제작자가 설계와 오류 수정에 들이는 시간과 노력, 관람자의 기기가 연산에 쓰는 자원과 전력도 포함됩니다.

**1. 첫 시안부터 형태와 움직임을 그릴 규칙을 정해야 합니다.**

영상 생성 모델에 “빛이 반투명한 해파리를 통과하는 장면”을 요청하면 결과를 보며 원하는 질감을 고를 수 있습니다. 코드로 같은 효과를 내려면 빛이 번지는 범위, 겹친 선의 밝기, 몸통의 투명도를 어떻게 계산할지 정해야 합니다. AI가 코드를 작성해도 제작자는 결과를 보고 어색한 부분을 찾아 다시 조정해야 합니다. 실사에 가까운 짧은 장면 하나가 필요하다면 이 과정이 영상 생성과 편집보다 오래 걸릴 수 있습니다.

**2. 부분 수정이 가능하도록 코드를 설계하고 검증해야 합니다.**

하나의 값으로 모든 움직임의 속도를 조절한다면, 솜털을 천천히 흔들리게 할 때 줄기의 움직임까지 느려집니다. 이때는 먼저 두 움직임을 제어하는 값을 분리해야 합니다. 입자 수를 바꿔 난수를 뽑는 순서가 달라지면 기존 입자의 배치도 바뀔 수 있습니다.

수정을 요청할 때는 **바꿀 것과 유지할 것을 함께 지정**하세요. 수정 전후의 정지 화면뿐 아니라 몇 초간의 움직임도 비교하세요. 이 전시처럼 수식을 함께 공개한다면 [math.js](math.js)의 해설과 실제 계산이 일치하는지도 확인해야 합니다.

**3. 관람자가 사용할 기기에서 재생 성능을 확인해야 합니다.**

완성된 영상은 기기에서 압축을 풀어 재생합니다. 이 전시에서는 브라우저가 매 프레임 도형의 위치를 계산하고 직접 그립니다. Dandelion 한 작품만 해도 솜털 다발 330개에 각각 32가닥씩, 총 10,560가닥을 그립니다. 기기에 따라 미리 인코딩한 영상을 재생할 때보다 움직임이 덜 매끄럽거나 배터리가 더 빨리 소모될 수 있습니다.

그래서 목록에는 정지 이미지를 사용하고 선택한 작품만 그립니다. [gallery.js](gallery.js)는 캔버스 한 변을 최대 1,350픽셀로 제한합니다. 배포 전에는 휴대폰에서 같은 장면을 동영상으로 재생할 때와 코드로 그릴 때를 비교해 보세요. 선의 수를 줄였다면 움직임이 더 부드러워졌는지, 섬세한 질감은 그대로 살아 있는지 살펴보세요.

**4. MP4 파일이 필요하면 렌더링과 인코딩을 거쳐야 합니다.**

영상 생성 도구에서 원하는 규격의 파일을 바로 받을 수 있다면 그 파일로 편집을 시작할 수 있습니다. 이 전시의 코드는 브라우저 화면에 그림을 그리므로 MP4가 필요하면 각 시점의 그림을 따로 계산해 영상으로 묶어야 합니다. 예를 들어 초당 30프레임으로 8초짜리 영상을 만들려면 240장을 그려야 합니다.

어느 방식이든 영상을 반복해서 재생하려면 마지막 장면과 첫 장면이 자연스럽게 이어지는지 확인해야 합니다. 코드로 그린 고리가 8초마다 제자리로 돌아오더라도 배경의 별은 다른 주기로 움직일 수 있습니다. 이때는 별의 움직임도 고리의 주기에 맞추거나 별을 고정해야 합니다.

#### 실제로 어느 쪽이 더 저렴할까?

**두 방식 모두 완성된 파일을 정적 웹사이트에 올릴 수 있고, 관람할 때마다 AI를 호출할 필요도 없습니다.** 다만 어느 쪽이든 파일 전송 비용은 들 수 있습니다. 이 전시에서는 두 방식의 총비용이나 전력 소모를 같은 조건에서 측정하지 않았습니다.

비용을 비교하려면 같은 길이와 화질의 결과물을 기준으로 아래 항목을 기록해 보세요.

| 비교 항목 | AI로 영상 클립 생성 | AI로 애니메이션 코드 작성 |
|---|---|---|
| 제작 중 지출 | 채택하지 않은 시안까지 포함한 생성·연장 비용 | AI 코딩 도구 이용료와 필요한 경우 영상 출력에 쓴 연산 비용 |
| 제작 시간 | 시안 선별, 부분 재생성, 편집과 장면 연결 | 규칙 설계, 코드 수정, 오류 확인, 기기별 테스트 |
| 웹에서 감상할 때 | 영상 전송량과 재생 중 기기 부하 | 코드와 이미지 전송량, 실시간 계산과 그리기에 드는 기기 부하 |

**한 번만 쓸 짧은 장면**이라면 원하는 결과를 얼마나 빨리 얻는지가 중요합니다. **오래 전시할 작품이나 움직임을 여러 차례 다듬어야 하는 장면**이라면 처음에 규칙을 설계하는 데 드는 시간과 이후 수정 과정에서 아낄 수 있는 시간을 비교해 보세요.

### 실제 수정 사례 · Radiolaria의 골격은 그대로 두고 원의 크기 변화만 줄이기

[art.js](art.js)의 `poreScale(i, time)` 함수는 바깥쪽 원 390개가 각각 얼마나 커지고 작아지는지 계산합니다. 원마다 두 가지 진동을 더해 크기의 변화를 나타냅니다. 원의 번호를 $i$, 초 단위의 재생 시간을 $t$라 하면 각 원의 지름에 곱하는 배율은 다음과 같습니다.

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i)
$$

두 사인값이 각각 −1과 1 사이이므로 $0.88 \le f_i(t) \le 1.12$입니다. 이 부등식은 배율의 상한과 하한을 나타냅니다. 각 원의 배율이 반드시 두 값에 모두 도달한다는 뜻은 아닙니다. 원마다 각주파수와 초기 위상을 한 번씩 정해 두고, 화면에 투영된 타원의 두 반축 길이에 같은 배율을 곱합니다. 덕분에 구가 돌면서 원이 납작해 보이는 효과와 원 자체가 커졌다 작아지는 효과를 따로 조절할 수 있습니다.

**선택 실습** 이 연습은 다음에 소개할 Tidal Lace 실습과 별개로 진행할 수 있습니다. 저장소의 사본을 하나 더 만들고 `poreScale`이 반환하는 식의 `.085`와 `.035`를 각각 `.0425`와 `.0175`로 바꾸세요. 같은 시점에서 기준값 1로부터의 편차가 절반이 되고 배율은 0.94~1.06 안에 머뭅니다. [math.js](math.js)의 `mathNotes[10]`에서도 두 계수와 함께 `0.88 and 1.12`를 `0.94 and 1.06`으로, `0.12`를 `0.06`으로, `±12%`를 `±6%`로 고치세요. `index.html#work-11`을 다시 열어 식과 **Model notes**를 확인합니다.

<a id="lab-ko"></a>

### 제작 실습 · 열한 번째 작품 Tidal Lace 만들기

이 실습에서는 기존 갤러리의 그리기 함수와 뷰어를 활용해 청록색 실로 고리를 만듭니다. 고리의 중심은 비워 두고, 큰 굴곡 세 개와 잔주름 일곱 개가 서로 반대 방향으로 흐르도록 그립니다. 온라인 전시에는 기존 열 작품이 그대로 남습니다.

**완성 기준** 3단계를 마치면 내 컴퓨터에서 연 갤러리에 카드가 열한 개 보입니다. 마지막 카드를 누르면 고리가 움직입니다. 4단계에서는 고리의 모양을 다듬습니다. MP4 파일을 만들려면 5단계로, 웹에 작품을 공개하려면 6단계로 넘어가세요. 각 단계의 프롬프트는 AI와 협업할 때 참고할 예시입니다. 제공된 코드만으로도 실습을 마칠 수 있습니다.

#### 1. 작업용 사본을 만들고 기존 화면 확인하기

Git이 설치된 컴퓨터에서 실습한다면 터미널에서 아래 명령을 한 줄씩 실행합니다. 기존 사본을 쓸 때는 저장하지 않은 작업이 없는지 먼저 확인하고 저장소 폴더에서 마지막 명령만 실행하세요.

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

Git이 없으면 GitHub에서 **Code → Download ZIP**을 선택해 압축을 풉니다. 어느 방법이든 `index.html`과 `art.js`가 함께 있는 폴더에서 시작하세요. `index.html`을 브라우저로 열어 기존 카드 열 개와 첫 작품이 정상적으로 보이는지 확인합니다. AI 코딩 도구를 쓴다면 저장소를 열거나 아래 소스 파일 다섯 개를 첨부하세요.

| 파일 | 확인할 내용 |
|---|---|
| [index.html](index.html) | 작품 카드, 순서, 영문 설명, 링크 |
| [art.js](art.js) | 팔레트, 그리기 함수 목록, 좌표계와 시간 |
| [math.js](math.js) | 작품 번호별 수식 제목, 수식, 변수 해설, 모델의 가정과 한계 |
| [gallery.js](gallery.js) | 재생 시계, 확대 화면, 스와이프, 슬라이드 쇼, SVG 로고 |
| [main.css](main.css) | 화면 크기별 격자와 감상 화면 |
| [2.jpg](2.jpg) 등 | 목록용 정지 이미지. 재생에 쓰는 영상 프레임과 별개 |

> **프롬프트 A · 코드 읽기**<br>
> 위 표의 HTML, JavaScript, CSS 파일 다섯 개를 읽고 Dandelion을 클릭했을 때 작품 번호를 바탕으로 그리기 함수와 수식을 어떻게 찾는지 추적해 줘. 기존 링크를 유지하면서 한 작품만 추가하려면 어디를 바꿔야 하는지 알려 줘. 아직 파일을 편집하지 마.

첫 번째 카드의 `data-index="2"`를 따라가면 그리기 함수 `puff()`와 수식 해설 `mathNotes[2]`를 찾을 수 있습니다. 주소는 [#work-3](https://kisunyoon.github.io/living-math/#work-3)입니다. 링크의 숫자는 내부 번호에 1을 더한 값입니다.

#### 2. 형태와 움직임을 따로 지시하기

> **프롬프트 B · 첫 시안**<br>
> Tidal Lace라는 정사각형 작품을 설계해 줘. 남색 바탕 위에 청록색 실 36가닥로 중앙에 속이 빈 고리를 그려. 카메라는 고정하고 큰 굴곡 세 개가 잔주름 일곱 개와 반대 방향으로 흐르게 해 줘. 한 변이 800단위인 화면에서 중심은 (0, 0)이야. art.js의 line, S, C, T, t를 재사용해. 새 라이브러리나 타이머는 추가하지 마. 우선 그리기 함수 하나와 각 계수의 의미만 보여 줘.

같은 결과를 재현하려면 아래 함수 전체를 `art.js` 맨 끝에 한 번만 추가하세요. AI가 제안한 시안을 대신 쓰려면 함수 이름을 `tidalLace`로 맞추세요. 수식이 달라졌다면 3단계의 해설도 수정하세요. 첫 시안은 36가닥입니다. 등록 전에는 새 카드가 보이지 않습니다.

<a id="draw-code"></a>

```js
function tidalLace() {
  const count = 36
  const phase = T * t / 8
  for (let i = 0; i < count; i++) {
    const a = T * i / count
    const b = 0.55 * S(a)
    const ink = i % 12 === 0 ? '#c1fff686' : '#37ebd82b'
    line(ink, 1, 144, s => {
      const u = T * s
      const r = 212 + 46 * S(3*u + b - phase)
                    + 15 * C(7*u - 2*b + 2*phase)
      return [r * C(u), r * S(u) + 28 * S(a + phase)]
    })
  }
}
```

`T`는 2π, `t`는 초 단위의 시간이며 `S`와 `C`는 사인과 코사인입니다. `line`은 실 한 가닥을 144개 선분으로 그립니다. `b`를 ±0.55라디안으로 제한해 실을 많이 겹쳐도 큰 굴곡이 보이게 했습니다.

실 한 가닥을 골라 큰 굴곡의 위상 `3u + b − phase`가 일정한 지점을 따라가면 각도 `u`가 증가합니다. 잔주름의 위상 `7u − 2b + 2phase`가 일정한 지점에서는 `u`가 감소합니다. 화면에서는 아래로 갈수록 y좌표가 커지므로 큰 굴곡은 시계 방향으로, 잔주름은 반시계 방향으로 움직입니다. 두 파동이 겹쳐서 고리의 윤곽에 항상 봉우리 열 개가 보이는 것은 아닙니다.

기준 반지름은 212이고 두 파동의 진폭은 각각 46과 15입니다. 따라서 반지름은 151~273 범위에 있습니다. 각 실이 위아래로 최대 28단위씩 움직여도 화면 중심에서 가장 먼 점까지의 거리는 301단위를 넘지 않습니다.

#### 3. 갤러리에 작품을 추가하고 미리보기 이미지 만들기

이 버전의 마지막 내부 번호는 16입니다. 새 작품은 **목록에서 열한 번째**이지만 배열 중간에 빈자리가 있어 **내부 번호는 17**입니다. 주소에는 내부 번호에 1을 더한 **18**을 씁니다.

**3.1** `art.js`의 `render()`에서 마지막 팔레트 문자열 `'092b37 02061a 6af9dc'` 뒤에 `, '123448 020914 68ffea'`를 추가합니다. 같은 함수 안의 그리기 함수 배열에서 `reactionDiffusion` 뒤에 `, tidalLace`를 추가합니다. 기존 `null` 자리는 유지합니다.

**3.2** `math.js`의 `mathNotes`에서 16번 항목 뒤에 쉼표를 찍고 다음 항목을 넣습니다.

<a id="note-code"></a>

```js
17: [
  'Counter-rotating waves',
  'r = 212 + 46 sin(3u + b − p)\n    + 15 cos(7u − 2b + 2p)',
  'The angle u runs along one thread. For thread i of N, a = 2πi/N and b = 0.55 sin(a). As p = 2πt/8 advances, three broad folds and seven fine ripples travel in opposite directions.',
  'The radius stays between 151 and 273 drawing units. Each loop also shifts vertically by 28 sin(a + p). The threads repeat after eight seconds. The background stars follow a different clock.'
]
```

**3.3** `index.html`의 닫는 태그 `</main>` 바로 앞에 아래 카드를 추가합니다. 기존 뷰어가 카드 안의 `h2`, `p`, `div`를 읽습니다.

<a id="card-code"></a>

```html
<article class="thumb" data-kind="Mathematics" data-index="17">
  <a class="image" href="#work-18" aria-label="View Tidal Lace">
    <img src="17.jpg" alt="Tidal Lace">
    <span class="play">▶</span>
  </a>
  <h2>Tidal Lace</h2>
  <p>Counter-rotating waves</p>
  <div hidden>Three broad folds travel against seven fine ripples.</div>
</article>
```

**3.4** 파일 세 개를 저장하고 로컬 `index.html`을 엽니다. 주소에 기존 `#work-…`가 있다면 지우고 끝에 `#work-18`을 붙여 Enter를 누른 뒤 **페이지를 새로 고치세요.** 이 뷰어는 처음 불러올 때 주소를 읽습니다. 새 카드의 이미지는 아직 비어 있습니다.

제목이 **Tidal Lace**인지 확인하고 **Model notes**를 펼쳐 보세요. 동작 줄이기가 켜져 있으면 그림을 눌러 재생하세요. 36가닥을 확인한 뒤 `tidalLace()` 안의 `const count = 36`을 `const count = 180`으로 바꾸고 저장한 다음 새로 고칩니다. 고리 중심은 비어 있고 선은 한층 밝고 촘촘해집니다.

**3.5** 갤러리를 연 탭에서 개발자 도구의 **Console**을 열고 아래 코드 전체를 양쪽 중괄호까지 포함해 실행하세요. 재생 1초 시점의 화면이 800×800픽셀 이미지로 저장됩니다. 내려받은 파일의 이름을 `17.jpg`로 맞추고 `index.html`과 같은 폴더에 두세요. 갤러리를 새로 고친 뒤 작품을 닫아 마지막 카드에 이미지가 보이는지 확인합니다.

<a id="cover-code"></a>

```js
{
  const cover = document.createElement('canvas')
  cover.width = cover.height = 800
  render(cover.getContext('2d'), 17, 1)
  const link = document.createElement('a')
  link.download = '17.jpg'
  link.href = cover.toDataURL('image/jpeg', 0.94)
  link.click()
}
```

> **프롬프트 C · 연결 검토**<br>
> 기존 작품 번호와 링크를 보존했는지 확인해 줘. 새 작품의 팔레트, 함수, mathNotes, 카드가 모두 17번을 쓰고 주소가 #work-18인지 확인해. 새 카드가 보이는데 캔버스가 비면 브라우저 콘솔의 첫 오류부터 조사해 줘. 기존 작품과 로고는 수정하지 마.

#### 4. 같은 시점의 화면을 비교하며 다듬기

수정하기 전에 3.5의 `render()` 마지막 인수를 1, 3, 5로 바꿔 가며 세 장을 저장합니다. `link.download` 값도 각각 `'before-1.jpg'`, `'before-3.jpg'`, `'before-5.jpg'`로 바꾸세요. 그다음 아래 수정을 요청하거나 직접 적용합니다.

> **프롬프트 D · 한 번에 한 변수**<br>
> 1초, 3초, 5초 지점에서 원본과 수정본을 비교해 줘. 잔주름의 진폭만 15에서 10으로 줄여. 실의 가닥 수와 색, 큰 굴곡의 모양, 재생 속도는 그대로 둬. 수식과 Model notes의 반지름 범위도 실제 계수에 맞춰 줘. 확인하지 못한 사항은 별도로 적어 줘.

`art.js`의 `tidalLace()`에서 `15 * C(7*u`만 `10 * C(7*u`로 바꾸세요. `math.js`의 17번 항목에서 `15 cos`를 `10 cos`로, `151 and 273`을 `156 and 268`로 바꿉니다. **작품 번호 17는 유지하세요.**

저장하고 새로 고친 뒤 `after-1.jpg`, `after-3.jpg`, `after-5.jpg`도 만들어 같은 시점끼리 비교합니다. 잔주름이 얕아지고 큰 굴곡의 회전 속도는 같습니다. 채택한 버전으로 3.5의 원래 코드를 실행하고 기존 `17.jpg`를 교체하세요. 브라우저가 파일명을 `17 (1).jpg`로 바꾸면 이름을 바로잡으세요.

| 보이는 문제 | 먼저 시험할 수정 |
|---|---|
| 실이 모두 포개져 한 줄처럼 보임 | 실마다 달라지는 `a`, `b`와 세로 이동 항 확인 |
| 화면에 눈이 내리듯 점이 튐 | 매 프레임 새 난수를 뽑는 대신 입자별 초깃값을 고정 |
| 중심이 하얗게 뭉개짐 | `lighter` 합성에서 겹치는 선의 알파값을 먼저 낮춤 |
| 휴대폰에서 움직임이 끊김 | 선 수 180 → 120과 구간 수 144 → 96을 따로 시험하고 프레임 시간을 비교 |
| 새로 고친 뒤 엉뚱한 작품이 열림 | 카드 순서와 내부 번호를 혼동했는지 확인하고 주소로 직접 접속 |

휴대폰과 데스크톱에서 첫 작품과 새 작품이 모두 열리는지, 마지막 작품에서 첫 작품으로 넘어가는지 확인하세요. 일시 정지와 재생, 화면 회전, 동작 줄이기 설정도 시험해 보세요. 뷰어는 캔버스 한 변의 길이를 최대 1,350픽셀로 제한합니다. 직전 프레임을 그린 뒤 31밀리초가 지나야 다음 프레임을 그리며, 실제 프레임 속도는 기기와 장면에 따라 달라집니다.

#### 별도 응용 과제 · 은빛 씨앗 구 (선택 사항)

Tidal Lace 영상을 출력하려면 이 과제를 건너뛰고 5단계로 가세요.

모양을 나타내는 말과 움직임을 나타내는 말을 나눠 적어 보세요. “더 몽환적으로”라는 요청을 다음과 같이 구체화하면 첫 시안에서 무엇을 살펴보고 어떻게 수정할지 판단하기 쉽습니다.

> **프롬프트 E · 나만의 작품 설계**<br>
> 이번에는 별도의 실습 브랜치에서 Dandelion의 솜털과 Spherical Harmonics의 느린 굴곡을 참고해 은빛 씨앗 구를 만들어 줘. 구면 위의 기준점 240개는 황금각으로 배치하고 각 점에 실 16가닥을 붙여. 뿌리의 변위는 0, 끝의 최대 변위는 6으로 제한해. 각 실의 위상은 처음에 한 번만 정하고, 전체 회전 없이 실 끝의 움직임만 보여 줘. 첫 시안은 48개 기준점으로 그려 줘. 수식을 먼저 제시하고, 구현 뒤에는 0초와 4초에 같은 뿌리가 제자리에 있는지 검사해 줘.

실의 밑동에서 끝까지의 상대 위치를 $s$라고 합시다. $0 \le s \le 1$에서 $d_i(s,t)=6s^2\sin(2t+\phi_i)$를 실과 수직인 방향의 변위로 쓰면 두 조건이 모두 성립합니다. 흔들림의 폭을 줄이려면 계수 6을, 속도를 늦추려면 계수 2를 더 작은 값으로 바꿔 보세요.

#### 5. 선택 사항 · 정해진 프레임 수로 MP4 만들기

3단계에서 작업한 폴더를 여세요. 아래 코드를 `index.html`과 같은 폴더에 `export_video.py`로 저장하세요. 기본 설정인 `art_id = 17`로 실행하면 Tidal Lace가 `work-18.mp4`로 저장됩니다. 기존 갤러리에서 바로 시험하려면 첫 설정 줄의 17를 10으로 바꾸세요. Radiolaria가 `work-11.mp4`로 저장됩니다. 같은 이름의 파일이 있으면 덮어쓰지 않고 멈춥니다.

Python 3와 `libx264`를 지원하는 FFmpeg를 준비하세요. [FFmpeg](https://ffmpeg.org/download.html)는 별도로 설치하고 터미널에서 `ffmpeg` 명령을 실행할 수 있게 해야 합니다. 아래 `ffmpeg -version`은 설치 확인용입니다.

<a id="export-code"></a>

```python
from pathlib import Path
import os
import base64
import subprocess
from playwright.sync_api import sync_playwright

art_id, fps, seconds, size = 17, 30, 8, 1080
root = Path(__file__).resolve().parent
out = root / f"work-{art_id + 1}.mp4"
if out.exists():
    raise FileExistsError(out)

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
    page = browser.new_page(reduced_motion="reduce")
    page.goto((root / "index.html").as_uri())
    if not page.locator(f'.thumb[data-index="{art_id}"]').count():
        raise ValueError(f"No card for ID {art_id}. Check index.html.")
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

저장소 루트에서 다음 명령을 실행하세요. 환경에 따라 `python`을 `python3` 또는 `py`로 바꿔도 됩니다.

```bash
python -m pip install playwright
python -m playwright install chromium
ffmpeg -version
python export_video.py
```

**실행이 막히면** `No card for ID 17`는 3단계의 카드가 없거나 다른 폴더에서 작업했다는 뜻입니다. `FileExistsError`가 나오면 이전 출력 파일의 이름을 바꾸고 다시 실행하세요. Chromium 다운로드가 차단된 환경에서는 이미 설치한 호환 Chromium의 실행 파일 경로를 환경 변수 `CHROMIUM_PATH`에 지정해 볼 수 있습니다. 예를 들어 macOS·Linux에서는 `CHROMIUM_PATH="/실제/실행파일/경로" python export_video.py`로 실행합니다. 브라우저 버전에 따라 호환성이 달라질 수 있습니다.

스크립트는 각 프레임의 재생 시점을 $t=n/30$으로 정하고 0번부터 239번까지 총 240프레임을 그립니다. 렌더링에 8초가 넘게 걸려도 완성된 영상의 길이는 8초입니다. 영상에는 메뉴와 로고를 제외한 정사각형 작품만 담기며 소리는 없습니다.

**8초짜리 영상이 반복될 때마다 처음과 끝이 자연스럽게 이어질까요?** Tidal Lace의 실은 8초 뒤에 제자리로 돌아오지만 배경의 별은 다른 주기로 움직입니다. 끊김 없이 반복하려면 이 작품에서만 별을 고정하거나 별의 움직임도 8초 주기로 맞추세요. 그런 다음 0초와 8초의 화면을 비교하고 두 장면이 맞닿는 지점에서 움직임이 자연스러운지 확인하세요.

#### 6. 검토 후 게시하기

지금까지의 변경 사항은 내 컴퓨터에만 저장되어 있습니다. 내 GitHub 계정으로 작품을 공개하려면 처음부터 내 계정에 만든 포크를 복제해 작업하거나, 실습에서 만든 `art.js`, `math.js`, `index.html`, `17.jpg`를 포크의 로컬 사본으로 옮기세요. `git status`로 네 파일을 확인하고 커밋한 뒤 포크로 푸시합니다. **Settings → Pages**에서 선택한 배포 브랜치와 폴더에 네 파일이 모두 있어야 합니다. 이 전시는 `gh-pages` 루트를 사용하며 `main`과 자동으로 동기화되지 않습니다. 공개 주소 끝에 `#work-18`을 붙여 직접 열고 미리보기와 수식을 확인하세요. MP4와 출력 스크립트는 전시에 필요하지 않습니다.

**디자인 출처** AJ의 [Multiverse by HTML5 UP](https://html5up.net/multiverse)을 바탕으로 격자, 감상 화면, 로고, 수학 해설과 탐색 방식을 바꿨습니다. 템플릿을 재사용할 때는 출처와 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) [라이선스 파일](LICENSE.txt)을 유지하세요.

---

<a id="en"></a>

## 100% Code-Generated Real-Time Animations

**Every animation in [Living Mathematics](https://kisunyoon.github.io/living-math/) is generated 100% from code.** The browser draws every frame without using any external image or video files. The JPG files in this repository serve only as thumbnails in the gallery grid.

For each work, we described a scene and asked an AI coding assistant to **write a program that draws it and sets it in motion**. When you open a work, your browser runs the program to draw each frame.

### Two ways to make a dandelion sway

Imagine a white dandelion against a dark background, its fine hairs stirring in a breeze. You can describe that scene in much the same way to a video model or a coding assistant. Whether you ask for a clip or a program makes a difference when it comes time to revise the first draft.

| Task | Generating a video clip | Writing code with AI |
|---|---|---|
| Sample request | “Make a video of dandelion hairs swaying in a breeze.” | “Write code for a browser animation of dandelion hairs swaying in a breeze.” |
| First look | Watch the generated clip. | Run the program and watch the animation. |
| “Can the tips sway a little less?” | Depending on the tool, edit a selected region or regenerate the shot and choose a take. | Reduce the value that controls the sway of the tips. Compare both versions at the same point in time. |

**You can start without a drawing or an equation.** Describe what the scene looks like and how it moves. A coding assistant can suggest how to construct each shape and how to vary it over time. As you watch each draft, you decide which movements feel natural and which ones to refine.

<a id="prompts-en"></a>

### Three starting points and sample prompts

You can make a request like “Model this mathematically and implement it in JavaScript” more precise by specifying **what to calculate, what to deliver, and how to check the result**. Try adapting the following prompt to your subject.

> Break the scene down into points, curves, surfaces, or other simple elements. Define each element’s initial shape and position. Write equations for how its position or size changes over time. Explain what each variable controls on screen. Implement the equations as JavaScript functions. On each frame, use elapsed time to calculate the coordinates and draw the scene with Canvas 2D. Deliver a single HTML file I can open in a browser. Show me how to adjust the amplitude and speed of the motion independently.

Each example below adapts that prompt to a particular subject. You can use any one on its own. Attach a reference image for the second example.

#### 1. Describe the scene · [Dandelion](https://kisunyoon.github.io/living-math/#work-3)

> Draw a white dandelion seed head against a deep teal background. From a distance, it should look like a sphere. Up close, I want to be able to pick out individual hairs among thousands of fine strands. Let the stem and seed head sway slowly in a breeze. Give neighboring tufts slightly different rhythms.
>
> Choose a way to distribute the tufts evenly over a sphere and project them onto a plane. Keep the base of each hair attached to its tuft and let the hair bend more toward its tip. Express the bend as a function of time and fractional distance along the hair. Assign each tuft its own initial phase. Reuse that value across frames to prevent jitter.
>
> Explain the equations and variables, then implement them in JavaScript using Canvas 2D. Deliver a single HTML file. Show me which value to change to halve the bending of the hairs while keeping the seed head swaying at the same speed.

**What does the coding assistant do with this request?**

1. **Design the geometry.** Choose curves for the stem, the slender stalks radiating from the center, and the hairs at the end of each stalk.
2. **Arrange the hairs in space.** Distribute the tuft centers over a sphere, project them onto the screen, and arrange the hairs around each center like spokes.
3. **Choose functions for the motion.** Model the sway of the whole seed head separately from the bending of the hairs in each tuft.
4. **Choose colors, shading, and opacity.** Vary brightness with depth and adjust opacity so individual strands remain visible where they overlap.
5. **Write the animation code.** Evaluate the equations at the current animation time, connect the resulting points with lines, and redraw the scene each frame.

#### 2. Use an image to guide composition and proportions · Sunflower

> In the attached sunflower image, estimate the bloom’s diameter as a fraction of the frame width. Compare the size of the central seed disk with the length of the petals. Use those proportions to center the bloom in a square frame. Give it a short, thick stem and leave out the leaves.
>
> Draw the outlines and fine veins of each petal with curves. Keep the base of each petal attached to the bloom and let the tip respond to the breeze with a slight delay. Let the brown and ochre seeds drift gently around their individual resting positions. Assign each seed a fixed direction, period, and initial phase so the motion doesn’t form concentric waves.
>
> Explain the equations for petal bending and seed displacement separately. Draw every element in JavaScript with Canvas 2D. Deliver a single HTML file that runs without the reference image. Show me how to reduce the range of seed motion to two thirds of its original value while keeping the petals moving as before.

#### 3. Start with a mathematical idea · [Spherical Harmonics](https://kisunyoon.github.io/living-math/#work-10)

> Draw a three-dimensional surface with turquoise lines and dots against a dark background. Let three broad ridges turn slowly around an axis as fine ripples travel over them. Keep the camera fixed.
>
> Use spherical harmonics to model the distance from the center to the surface as a function of direction and time. Explain why the term you chose produces three ridges. Add a separate term for the ripples. Define the angle conventions and units, and show how the phase changes over time. Choose coefficients that keep the radius positive and show why that works.
>
> Express the surface points in three-dimensional Cartesian coordinates and project them onto a plane. Implement the animation in JavaScript with Canvas 2D and deliver a single HTML file. Give me separate controls for the rotation speed of the ridges and the amplitude of the ripples. Check that the three ridges keep turning when the ripple amplitude is zero.

This last prompt describes a variation on the exhibited work. The original uses a signed radial coordinate. When it becomes negative, the point crosses the origin and appears on the opposite ray. The positive radius in this exercise rules out that effect.

You can also combine these approaches. Start with a verbal description, refine the composition with a reference image, then ask the assistant to explain the equations behind a movement you like.

### How a phrase becomes motion

Consider what “bend more toward the tip” means in [**Dandelion**](https://kisunyoon.github.io/living-math/#work-3). Let $s$ measure position along a hair, from 0 at the base to 1 at the tip. The following term in `puff()`, the drawing function in [art.js](art.js), controls how far each hair bends from side to side.

$$
\Delta x = 6s^2\sin(3t+i)
$$

Here $t$ is the elapsed time in seconds and $i$ is the tuft’s index. This term contributes no motion at the base. The maximum displacement is 1.5 drawing units halfway along the hair and 6 at the tip. The index shifts the timing from one tuft to the next. **Changing the coefficient from 6 to 3 halves the amount of bending.** The arrangement of the tufts and the sway of the whole seed head remain unchanged.

You could ask for this edit in plain language. “Keep the whole seed head swaying as it does now, but halve the distance each tip moves from side to side relative to its base.” Watch the revised animation to check that only the intended movement has changed.

```mermaid
flowchart TD
  A["Describe the appearance and motion"] --> B["AI writes code for the shape and motion"]
  B --> C["Run the draft in a browser"]
  C --> D{"Does it move as intended?"}
  D -->|No| E["Specify what to keep and what to change"]
  E --> B
  D -->|Yes| F["Check the math notes and test on a small screen"]
  F --> G["Publish on GitHub Pages"]
```

### What happens in your browser?

During playback, your browser calculates the positions of the points and lines at each moment and draws the corresponding frame. This process requires no further calls to an AI model.

```mermaid
flowchart TD
  A["Load files from GitHub Pages"] --> B["Show JPG previews in the grid"]
  B --> C["Open a work"]
  C --> D["gallery.js passes the work ID and animation time"]
  D --> E["art.js computes positions and colors and draws on Canvas 2D"]
  E -->|While playing| D
  C --> F["Read the equation and notes from math.js"]
```

<a id="comparison-en"></a>

### What are the benefits and costs of asking AI for code?

Consider the two ways of making the dandelion scene. With a video model, you **generate a clip**, edit it, and play the finished video. In this gallery, we **ask a coding assistant to write a program**, refine the code, and let the viewer’s browser draw the scene.

The difference becomes clearer when you ask for a revision. **“I like the composition. Could you halve the sway of the hair tips and let me watch this scene for five minutes?”** What would each approach involve?

#### Advantages of working with code

**1. You can change one movement precisely while preserving the rest of the scene.**

Playing a clip at half speed slows down the whole dandelion. The tips still travel just as far from side to side. To shorten that distance, you might regenerate a selected region or edit the motion of the hairs separately, depending on the tool. Regeneration can also change the shapes and arrangement you wanted to keep.

In [Dandelion](https://kisunyoon.github.io/living-math/#work-3), changing the coefficient for hair bending from 6 to 3 does the job. The tufts keep their arrangement and the seed head sways at the same speed. **Giving a movement its own control** saves you the work of restoring other details after an edit.

**2. You can compare drafts that differ in just one respect.**

You can compare two generated clips at the same timestamp. But if the lighting and composition have changed along with the motion, it can be hard to tell which change makes one version feel more natural.

In this gallery, you can set the bending amplitude to 6, 4, or 3 and compare the three versions at 1, 3, and 5 seconds. The `render()` function in [art.js](art.js) resets the random number generator to the same seed for each frame. As long as the program draws random numbers in the same order, details such as the length of each hair stay consistent. Git can record exactly which values changed.

**3. You can reuse the same code to extend a scene or create variations.**

To fill five minutes with an eight-second clip, you could repeat it, create additional footage, or adjust the playback speed. In this gallery, the program keeps evaluating the equations as time advances beyond eight seconds. You can watch for five minutes without generating five minutes of footage in advance. The 15-second slideshow interval simply controls when the viewer advances to the next work.

You can also reuse the code to try different colors or amplitudes. Editing those values yourself can **reduce the number of paid generation runs**. For a simple color correction, a conventional video editor may already do everything you need.

#### Additional costs and practical considerations

Beyond the cost of the tools, consider the time you spend designing and debugging the animation, the work the viewer’s device has to do, and the battery power it uses.

**1. The first draft requires translating visual effects into rules.**

You can ask a video model to show light passing through the translucent bell of a jellyfish and choose a take with the texture you like. To create that effect in code, someone has to specify how far the glow spreads, how bright overlapping lines become, and how transparent the bell should be. Even if AI writes the code, you still need to identify and adjust anything that looks unnatural. For one short photorealistic shot, this can take longer than generating and editing a clip.

**2. Independent controls take work to design and verify.**

If the generated code uses a single speed setting for every movement, slowing the hairs may slow the stem as well. You first need to separate those controls. Changing the particle count can also change the order in which the program uses random numbers and rearrange existing particles.

When asking for an edit, **specify both what should change and what should stay fixed**. Compare still frames and watch several seconds of motion in both versions. If you publish equations alongside the work, as this gallery does, check that the notes in [math.js](math.js) still match the calculation.

**3. You need to test playback on the devices your audience uses.**

A device decodes a finished video for playback. In this gallery, the browser calculates the geometry and draws it every frame. Dandelion alone has 330 tufts of 32 hairs each, or 10,560 hairs per frame. On some devices, drawing them live can result in less fluid motion or faster battery drain than playing an encoded video.

The gallery uses still previews in the grid and draws only the selected work. [gallery.js](gallery.js) caps each side of the canvas at 1,350 pixels. Before publishing, compare the live scene with an encoded version on a phone. If you reduce the line count to improve performance, check that the finer details are still visible.

**4. Delivering an MP4 adds a rendering and encoding step.**

If a video tool supplies a clip in the format you need, you can take it straight into an editor. This program draws to a browser canvas. To deliver an MP4, you need to render individual frames and encode them. An eight-second clip at 30 frames per second requires 240 frames.

For a seamless loop in either workflow, check the transition from the last frame back to the first. In a coded animation, the subject may return to its starting position every eight seconds while the stars in the background follow different cycles. You may need to synchronize those cycles or keep the stars still.

#### Which approach costs less?

**Both a finished video and this gallery can use static hosting, and neither requires an AI call each time someone watches.** Both can incur data transfer charges. We have not measured total cost or power consumption under matched conditions for this exhibition.

For a practical comparison, keep the target duration and visual quality the same and record the following.

| What to track | AI-generated clip | AI-assisted animation code |
|---|---|---|
| Production expenses | Generation and extension charges, including discarded takes | Coding assistant fees and any compute charges for rendering a video |
| Production time | Reviewing takes, regenerating regions, editing, and joining shots | Designing rules, revising code, debugging, and testing on different devices |
| Web playback | Video data transferred and device workload during playback | Code and image data transferred, plus the cost of calculating and drawing frames live |

For **a short clip you plan to use once**, the deciding factor may be how quickly you can get a usable take. For **a long-running exhibition or a scene that needs frequent, precise adjustments**, weigh the time it takes to build the controls against the time they could save on later revisions.

### A practical example · Make the rings in Radiolaria pulse more gently

In [art.js](art.js), `poreScale(i, time)` assigns two oscillations to each of the 390 outer rings. For ring $i$ at time $t$ in seconds, the diameter multiplier is

$$
f_i(t)=1+0.085\sin(\omega_i t+\alpha_i)+0.035\sin(\nu_i t+\beta_i).
$$

Each sine value lies between −1 and 1, so $0.88 \le f_i(t) \le 1.12$. These bounds hold even if a ring never reaches either extreme. The program samples angular frequencies and initial phases once per ring, then multiplies both semiaxes of the projected ellipse by the same factor. This separates the pulse from the apparent flattening caused by rotation.

**Optional exercise.** Work in a separate copy of the repository so this edit won’t affect the Tidal Lace tutorial. In the return expression of `poreScale`, change `.085` and `.035` to `.0425` and `.0175`. This halves the deviation from 1 at every instant and bounds the multiplier between 0.94 and 1.06. Update both coefficients in `mathNotes[10]` in [math.js](math.js) as well. Replace `0.88 and 1.12` with `0.94 and 1.06`, `0.12` with `0.06`, and `±12%` with `±6%`. Reload `index.html#work-11` and check the equation and **Model notes**.

<a id="lab-en"></a>

### Hands-on tutorial · Build an eleventh work, Tidal Lace

Draw a ring of turquoise threads with three broad folds traveling in one direction and seven fine ripples traveling in the other. Keep the center open. By the end of step 3, you should see eleven cards in your local gallery. Open the last card to watch the animation. The public exhibition still contains ten works.

In step 4, you’ll try a variation. Steps 5 and 6 explain how to export a video and publish your work. Both are optional. You can follow the code examples on their own or use the prompts to work with an AI assistant.

#### 1. Set up a working copy and check the original gallery

```bash
git clone https://github.com/kisunyoon/living-math.git
cd living-math
git switch -c study/tidal-lace
```

If you already have a working copy with no pending changes, run only the last command from the repository root. If you don’t use Git, choose **Code → Download ZIP** on GitHub and extract the archive. Start in the folder containing both `index.html` and `art.js`. Open `index.html` in a browser and check that all ten cards and the first animation load. If using a coding assistant, open the repository or attach the five source files below.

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

Check the answer against the first card. Its `data-index="2"` attribute tells the gallery to use `puff()` for the drawing and `mathNotes[2]` for the explanation. The link is [#work-3](https://kisunyoon.github.io/living-math/#work-3). The number in the URL is the internal ID plus one.

#### 2. Describe the shape and motion separately

> **Prompt B · Sketch a first pass**<br>
> Design a square piece called Tidal Lace. Draw a hollow ring of 36 turquoise threads on navy. Keep the camera fixed. Make three broad folds travel in one direction and seven fine ripples in the other. Use an 800-unit square centered at (0, 0). Reuse line, S, C, T, and t from art.js. Use the existing timer and avoid adding libraries. Show just the drawing function and explain each coefficient.

To reproduce this example, append the entire function below once at the end of `art.js`. If you try a different AI draft instead, keep the name `tidalLace` and adjust the notes in step 3 to match its equations. Start with 36 threads. The card will appear after registration in step 3.

```js
function tidalLace() {
  const count = 36
  const phase = T * t / 8
  for (let i = 0; i < count; i++) {
    const a = T * i / count
    const b = 0.55 * S(a)
    const ink = i % 12 === 0 ? '#c1fff686' : '#37ebd82b'
    line(ink, 1, 144, s => {
      const u = T * s
      const r = 212 + 46 * S(3*u + b - phase)
                    + 15 * C(7*u - 2*b + 2*phase)
      return [r * C(u), r * S(u) + 28 * S(a + phase)]
    })
  }
}
```

`T` is 2π, `t` is time in seconds, and `S` and `C` are sine and cosine. `line` draws each thread with 144 segments. Limiting `b` to ±0.55 radians keeps the broad folds visible when many threads overlap.

Follow a single thread. As time advances, the angle `u` increases at a point of constant phase in the broad wave (`3u + b − phase`) and decreases at a point of constant phase in the fine wave (`7u − 2b + 2phase`). Since positive y points down on the screen, the broad folds travel clockwise and the fine ripples counterclockwise. The two waves overlap, so the outline won’t necessarily show ten distinct peaks.

The radius differs from 212 by at most 46 + 15, giving bounds of 151 and 273. Even with a vertical shift of up to 28 units, each thread stays within 301 units of the center. The canvas extends 400 units in each direction.

#### 3. Register the work and make its thumbnail

The highest ID in this version is 16. The new work is **eleventh in the grid**, but gaps in the arrays give it **internal ID 17**. The URL uses the ID plus one, so it ends in **#work-18**.

**3.1** In `render()` in `art.js`, append `, '123448 020914 68ffea'` after the final palette string `'092b37 02061a 6af9dc'`. Append `, tidalLace` after `reactionDiffusion` in the drawing function array. Keep all existing `null` slots.

**3.2** In `math.js`, add a comma after entry 16 in `mathNotes`, then insert this entry for ID 17.

```js
17: [
  'Counter-rotating waves',
  'r = 212 + 46 sin(3u + b − p)\n    + 15 cos(7u − 2b + 2p)',
  'The angle u runs along one thread. For thread i of N, a = 2πi/N and b = 0.55 sin(a). As p = 2πt/8 advances, three broad folds and seven fine ripples travel in opposite directions.',
  'The radius stays between 151 and 273 drawing units. Each loop also shifts vertically by 28 sin(a + p). The threads repeat after eight seconds. The background stars follow a different clock.'
]
```

**3.3** In `index.html`, insert this card immediately before `</main>`. The viewer reads the card’s `h2`, `p`, and `div`.

```html
<article class="thumb" data-kind="Mathematics" data-index="17">
  <a class="image" href="#work-18" aria-label="View Tidal Lace">
    <img src="17.jpg" alt="Tidal Lace">
    <span class="play">▶</span>
  </a>
  <h2>Tidal Lace</h2>
  <p>Counter-rotating waves</p>
  <div hidden>Three broad folds travel against seven fine ripples.</div>
</article>
```

**3.4** Save the three files and open your local `index.html`. Remove any existing `#work-…` fragment, append `#work-18`, press Enter, then **reload the page**. The viewer reads the address on initial load. The new thumbnail will be missing for now.

Check the title **Tidal Lace** and expand **Model notes**. If reduced motion is enabled, tap the artwork to play. After viewing 36 threads, change `const count = 36` to `const count = 180` in `tidalLace()`. Save and reload. The ring should look brighter and denser, with its center still open.

**3.5** In the tab showing your local gallery, open the **Console** in your browser’s developer tools. Run the entire snippet, including the outer braces. It downloads an 800 × 800 image of the frame at one second. Save it beside `index.html` with the exact name `17.jpg`. Reload and close the viewer to check the last card.

```js
{
  const cover = document.createElement('canvas')
  cover.width = cover.height = 800
  render(cover.getContext('2d'), 17, 1)
  const link = document.createElement('a')
  link.download = '17.jpg'
  link.href = cover.toDataURL('image/jpeg', 0.94)
  link.click()
}
```

> **Prompt C · Check the wiring**<br>
> Verify that all existing IDs and links are intact. Check that the new palette, drawing function, mathNotes entry, and card use ID 17 and the URL ends in #work-18. If the card opens on a blank canvas, investigate the first console error. Leave the existing works and logo untouched.

#### 4. Compare the same moments across versions

Before editing, run the snippet from 3.5 with the final argument of `render()` set to 1, 3, then 5. Set `link.download` to `'before-1.jpg'`, `'before-3.jpg'`, and `'before-5.jpg'` respectively. Now ask for the edit below or make it yourself.

> **Prompt D · Change one variable**<br>
> Compare the original and revised versions at 1, 3, and 5 seconds. Reduce only the fine ripple amplitude from 15 to 10. Keep thread count, color, broad folds, and playback speed fixed. Update the formula and the bounds in Model notes to match. List anything you could not verify.

In `tidalLace()` in `art.js`, replace only `15 * C(7*u` with `10 * C(7*u`. In entry 17 of `math.js`, change `15 cos` to `10 cos` and `151 and 273` to `156 and 268`. **Keep the work ID at 17.**

Save and reload. Capture `after-1.jpg`, `after-3.jpg`, and `after-5.jpg` and compare matching times. The fine ripples should be shallower while the broad folds rotate at the same speed. Run the original snippet from 3.5 for your chosen version and replace `17.jpg`. Rename the download if the browser appended a suffix such as `(1)`.

| Symptom | First test |
|---|---|
| The threads collapse into a single line | Check the per-thread values of `a` and `b` and the vertical shift. |
| The points flicker like static | Keep each particle’s initial values stable across frames. |
| The center turns white | Lower the opacity of overlapping strokes under `lighter` compositing. |
| Motion stutters on a phone | Test 180 versus 120 threads, then 144 versus 96 segments separately. Compare frame times. |
| Refresh opens the wrong work | Check the ID independently of grid position, then open the deep link directly. |

On both a phone and a desktop, open the first work and the new one. Check that advancing from the last work takes you back to the first. Test pause and resume, rotate the screen, and try the reduced motion setting. The viewer limits the canvas to 1,350 pixels per side and waits at least 31 ms between animation frames. The actual frame rate depends on the device and the scene.

#### Separate exercise · A silver seed sphere (optional)

To export Tidal Lace, skip this exercise and go to step 5.

Describe the shape and motion separately. Turn a request like “make it dreamier” into a few details you can look for in the first draft.

> **Prompt E · Design your own study**<br>
> On a separate practice branch, make a silver seed sphere inspired by the hairs of Dandelion and the slow folds of Spherical Harmonics. Place 240 anchors on a sphere using the golden angle. Attach 16 filaments to each. Fix each root and limit tip displacement to six units. Assign each filament a phase once. Keep the sphere still so I can judge the tips. Start with 48 anchors. Show the equation first. After implementation, compare root positions at 0 and 4 seconds.

Let $s$ run from 0 at the root to 1 at the tip. A displacement of $d_i(s,t)=6s^2\sin(2t+\phi_i)$ perpendicular to the filament satisfies both constraints. Reduce 6 for a smaller excursion or 2 for slower motion.

#### 5. Optional · Export a fixed number of frames to MP4

Save the script as `export_video.py` beside `index.html` in the folder where you completed step 3. The default ID 17 exports Tidal Lace to `work-18.mp4`. To test the original gallery instead, change 17 to 10 in the first settings line. This exports Radiolaria to `work-11.mp4`. The script stops if the output file already exists.

You need Python 3 and [FFmpeg](https://ffmpeg.org/download.html) with `libx264`. Install FFmpeg separately and make sure your terminal can run `ffmpeg`. The command `ffmpeg -version` below only checks the installation.

```python
from pathlib import Path
import os
import base64
import subprocess
from playwright.sync_api import sync_playwright

art_id, fps, seconds, size = 17, 30, 8, 1080
root = Path(__file__).resolve().parent
out = root / f"work-{art_id + 1}.mp4"
if out.exists():
    raise FileExistsError(out)

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
    page = browser.new_page(reduced_motion="reduce")
    page.goto((root / "index.html").as_uri())
    if not page.locator(f'.thumb[data-index="{art_id}"]').count():
        raise ValueError(f"No card for ID {art_id}. Check index.html.")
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

Run these commands from the repository root. Substitute `python3` or `py` for `python` if your system uses that command.

```bash
python -m pip install playwright
python -m playwright install chromium
ffmpeg -version
python export_video.py
```

**Troubleshooting.** For `No card for ID 17`, check the card from step 3 and the folder containing the script. For `FileExistsError`, rename the previous output before retrying. If the browser download is blocked, you can try an installed Chromium build by setting `CHROMIUM_PATH` to its executable. On macOS or Linux, for example, use `CHROMIUM_PATH="/actual/path/to/chromium" python export_video.py`. Compatibility varies by browser version.

The script samples $t=n/30$ for frames 0 through 239. Rendering may take longer than eight seconds. The finished clip lasts eight seconds, has no sound, and shows only the square artwork, without the menus or logo.

**Will the clip loop smoothly?** The threads in Tidal Lace return to their starting positions after eight seconds, but the stars in the background move on different cycles. For a seamless loop, hold the stars still for this work or give them an eight-second cycle. Compare the frames at zero and eight seconds, then watch the motion across the cut.

#### 6. Review and publish

So far, only your local copy has changed. To publish from your own fork, either work in a clone of that fork from the beginning or copy `art.js`, `math.js`, `index.html`, and `17.jpg` into it. Check the four files with `git status`, commit them, and push to your fork. Include all four in the branch and folder selected under **Settings → Pages**. This exhibition uses the root of `gh-pages`, which does not automatically track `main`. Open the published URL with `#work-18` appended and verify the thumbnail and equations. The gallery does not need the MP4 or export script.

**Design credit.** The gallery adapts [Multiverse by HTML5 UP](https://html5up.net/multiverse) by AJ. Changes include the grid, viewer, animated logo, mathematical notes, and navigation. Retain the template credit and [license file](LICENSE.txt) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
