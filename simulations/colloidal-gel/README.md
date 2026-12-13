# Colloidal Gel — 60 μm 관찰 박스

기존 Living Mathematics의 Gel-Slow.html을 original.html로 복사해 보존했다. 원본의 레이아웃과 스타일을 사용하고 계산 엔진과 궤적, 3D 렌더러를 새로 작성했다. 공개 갤러리와 무관하게 실행하는 독립 실험이다.

[공개 작품](https://kisunyoon.github.io/living-math/Gel-Slow.html) · [C++ 엔진](gel.cpp) · [17회 결과](summary.csv) · [장기 군집 분석](persistent.csv)

![동일한 seed 42에서 인력 세기에 따른 군집 성장과 평균제곱변위](comparison.png)

## 현재 갤러리 버전

저장소 루트에서 다음 명령을 실행한다. Python 3.11 이상과 Node.js 22 이상을 권장한다. 첫 빌드는 루트 HTML에 이미 담긴 121개 시점의 궤적과 이 폴더의 수치, 템플릿, 자바스크립트를 조합한다. 루트의 공개 파일은 변경하지 않는다.

```bash
cd simulations/colloidal-gel
python smooth/build.py
cmp Gel-Slow.html ../../Gel-Slow.html
node smooth/gallery-test.cjs Gel-Slow.html
```

90초 동안 120개 간격을 4등분해 보간한다. [화면](smooth/gallery.html.in)과 [재생 코드](smooth/gallery.js)를 따로 수정할 수 있다. 갤러리 썸네일은 Node에서 @napi-rs/canvas를 설치하고 `node smooth/cover.cjs Gel-Slow.html`을 실행해 frame29.jpg로 만든다.

### 물리 계산부터 다시 시작하기

아래 예시는 새 작업 폴더에서 seed 42 하나만 계산한다. 실제 실행 환경에 따라 궤적이 달라질 수 있다. 재계산 결과를 저장된 통계와 섞지 않도록 별도 폴더를 사용한다.

```bash
python -m pip install -r requirements.txt
work=$(mktemp -d)
cp -r gel.cpp analyze.py summarize.py smooth "$work/"
(
 cd "$work"
 mkdir -p runs
 g++ -std=c++17 -Ofast -march=native gel.cpp -o gel
 ./gel 0.059 7 42 48000 400 keep
 python summarize.py
 python smooth/pack.py
 python smooth/build.py --repacked
 node smooth/gallery-test.cjs Gel-Slow.html
)
```

## 17개 조건 비교판

아래 빌드 명령을 실행한 뒤 Gel-60um.html을 브라우저로 연다. 인터넷 연결 없이 동작한다. 초기 조건은 0.059d, 7 kBT, seed 42이다. 표의 Load 버튼으로 계산을 전환한다. 마우스 드래그, 중앙 단면 조절, 일시정지와 재시작을 지원한다. View ↺는 관찰 방향과 두께를 초기화한다. 표시 시간은 22.5초로 맞췄고, 종료 후 카메라만 움직인다. 실행마다 실제 계산 스텝 수가 다르므로 물리 시간은 비교할 수 없다.

## 물리적 대응

[Lu et al., Nature 453, 499–503 (2008)](https://www.nature.com/articles/nature06931) 및 [저자 공개 PDF](https://peterlu.org/pdf/publications/2008/Nature_453_499_2008.pdf)의 Fig. 1–4와 Methods를 참고했다. 대표 실험은 지름 1.12 μm, 체적분율 0.045, 온도 약 25°C이다. 측정 반지름의 불확실성 ±10 nm를 입도분포로 해석하지 않았다. 단분산 구 13,213개를 한 변 60 μm의 주기 박스에 넣었다. 원 논문의 현미경 스택과 같은 크기다. Fig. 1 재구성은 한 변 56 μm이고 원 논문의 유체 시뮬레이션에는 10,000개가 들어간다. 관찰 영역을 주기 경계로 치환했으므로 벽면과 바깥 입자의 영향을 정확히 모사하지 않는다.

단위 길이는 d, 에너지는 kBT다. 중심 거리 d 미만이면 무한대, d 이상 d+δ 미만이면 −ε, 그 밖은 0인 사각 우물을 사용했다. 세기는 우물 깊이이며 힘의 단위가 아니다. 고분자 회전반경과 콜로이드 반지름의 비 0.059 및 0.018을 유효 폭 비율로 근사했고, 원 논문에서 비교한 사각 우물 폭 0.04a=0.02d도 계산했다. 0.059d의 정확한 환산은 66.08 nm이고 논문의 명목 고분자 회전반경 33 nm의 두 배와는 반올림 차이가 난다.

B₂* = 1 − [(1+δ/d)³−1] [exp(ε/kBT)−1]. 고분자 농도 3.20 mg/mL의 실험 유체 B₂* = −1.47을 기준으로 역산했다. 3.31 mg/mL 대응 시험은 우물 깊이가 농도에 정비례한다고 단순 가정했다. 원 논문의 군집 질량분포 n(s) 피팅을 대체할 수 없는 민감도 시험이다. 유효 폭 0.018d의 같은 B₂*도 이론 비교용이다. 5–12 kBT는 네트워크를 찾기 위한 강한 인력 탐색값이다. 0.059d, 7 kBT에서 B₂*는 약 −205로, 측정한 유체 값과 큰 차이가 난다.

## 동역학과 한계

무작위 비중첩 초기 배치에서 시작한다. 매 스윕마다 우물 안의 모든 쌍에 1−exp(−ε/kBT)의 확률로 보조 결합을 생성하고 결합된 군집 단위로 병진을 제안한다. 각 축 변위는 ±0.14d × (군집 크기)^−0.32 범위에서 균등하게 뽑는다. 겹침은 거절한다. 보조 결합은 매번 다시 뽑는다. 이는 사각 우물의 볼츠만 가중치를 보조 결합으로 분해한 군집 몬테카를로다. 형성 속도와 이동성은 제안 알고리즘에 의존한다. 유체역학적 상호작용과 명시적 고분자, 용매 점도, 혼합 이력 및 현미경 촬영시간은 구현하지 않았다. 논문의 약 2시간 정지 시간과 비교할 수 없다.

- 121회 측정 중 마지막 31회는 전체 진행 구간의 마지막 1/4이다. 사후 비교 지표이며 열역학적 임계점 기준이 아니다.
- largest는 주기 경계에서 우물 범위 내 모든 입자쌍을 잇는 최대 군집 입자 수다. 깊이 0에서도 같은 기하학 기준을 유지한다. largest_116은 컷오프를 1.16d로 바꾼 값이다.
- Faces는 논문의 1.16d 기준을 사용해 주기 연결을 자르고 중심이 벽에서 반지름 이내인 입자를 통해 한 군집이 대향 면에 닿는지 본다. Wrap은 우물 컷오프의 주기 그래프에서 폐경로가 박스를 감는지 검사한다. 두 판정은 컷오프와 경계 모두 달라 서로 대체할 수 없다. 마스크는 x=1, y=2, z=4의 합이다.
- MSD는 주기 경계를 풀고 전체 중심 이동을 제거한 좌표로 후반부에서 3개 저장 간격마다 시간 원점을 정해 평균한다. log_slope는 가장 긴 지연과 짧은 지연 두 점의 로그 기울기다. persistent.csv는 후반부 21개 시점 모두에서 최대 군집에 속한 입자만 따로 본다. 이 선택 자체가 이동성을 낮게 추정할 수 있다. retained_pair_fraction은 중간과 끝에 공통인 접촉의 비율이며 중간의 이탈과 복귀를 구분하지 않는다.
- S(q)는 48³ 격자에 선형 가중치로 할당한 입자 밀도의 푸리에 세기를 입자 수로 나누고 할당 함수를 보정한 구각 평균이다. 10개 저주파 구간의 근삿값이다. 응력 이완이나 탄성률은 계산하지 않았다.
- 표시용 41개 프레임은 축당 12비트 위치와 4비트 군집 크기 색으로 저장된다. 보간 경로에서 입자가 겹쳐 보일 수 있다. Show sampled frames only를 켜면 보간을 끈다. 통계는 양자화하기 전 좌표에서 계산했다.

## 재현

Linux, Bash, C++17을 지원하는 g++, Python 3, NumPy, SciPy, Matplotlib, Node.js가 필요하다. 원본 대형 좌표 바이너리는 제외했고 각 실행의 통계, 표시용 좌표와 빌드 입력은 포함했다.

이미 계산된 데이터로 HTML 재생성 및 로직 검사

```bash
python build.py
node test.cjs
```

전체 재계산은 새로 압축을 푼 별도 폴더에서 수행한다. runs에는 실행당 약 38 MB의 비압축 좌표가 생긴다. CPU, 부동소수점 및 컴파일러 차이로 개별 궤적은 달라질 수 있다.

```bash
bash run.sh
bash matched.sh
bash extended.sh
bash repeats.sh
mv data archived_data
OPENBLAS_NUM_THREADS=1 python summarize.py
python core.py
python build.py
python plot.py
node test.cjs
```

단일 실행은 ./gel 0.059 7 45 48000 400 keep 형식이다. 순서대로 폭 비율, 깊이, 시드, 총 스윕, 저장 간격, 좌표 저장 플래그다. 시각화용으로 총 스윕은 저장 간격의 120배로 둔다. 현재 셀 리스트는 폭 비율 0.0714 미만을 지원한다. 같은 파일명은 기존 data 캐시가 재사용되므로 새 조건은 고유 파일명을 쓴다.


전체 재계산 후 다음 명령으로 121개 시점의 부드러운 비교판도 생성할 수 있다. raw 좌표 17개가 모두 필요하다.

```bash
python smooth/pack.py
python smooth/build.py --all
node smooth/check.cjs Gel-Smooth-All.html
```

## English guide

The published 90-second player shows 13,213 spheres at 4.5% volume fraction, with a 5.9% square-well range, depth 7 kBT and seed 42. The connected cluster persists in the late samples, but the measured MSD continues to grow. The sweep count has no calibrated conversion to seconds.

Run the first command block to rebuild the gallery player from the embedded trajectory. The second block starts from the C++ solver in a temporary directory. For the 17-run comparison, use `python build.py` followed by `node test.cjs`. The repository includes 41-frame previews, JSON diagnostics and CSV logs. Recompute the unwrapped double-precision coordinates with the four shell scripts before running the 121-frame comparison build. The original 1,850-sphere player is retained as original.html for the legacy stylesheet.
