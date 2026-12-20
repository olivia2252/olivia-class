# 올리비아 수업자료

수업 시간에 쓰는 실습 페이지와 자료 모음입니다.
홈페이지: https://olivia2252.github.io/olivia-class/

## 자료 목록

| 자료 | 경로 | 설명 |
|---|---|---|
| 드론 비행 시뮬레이터 | [`drone-simulator/`](drone-simulator/) | 3D 쿼드콥터 조종, 링 코스, 바람·무게·기울기 실험 |

## 드론 비행 시뮬레이터 조작

| 키 | 동작 |
|---|---|
| W / S | 전진 · 후진 |
| A / D | 왼쪽 · 오른쪽 이동 |
| ↑ / ↓ | 상승 · 하강 |
| ← / → | 기수 회전 |
| C | 카메라 전환 (추적 / FPV / 위에서) |
| R | 다시 시작 |

터치 화면에서는 화면 아래 조이스틱 2개로 조종합니다.

## 폴더 구조

폴더가 곧 홈페이지 주소가 됩니다. 예를 들어 `drone-simulator/index.html`은
`/olivia-class/drone-simulator/` 주소로 열립니다.

```text
olivia-class/
├─ index.html            # 자료 목록 (홈페이지 첫 화면)
├─ 404.html              # 없는 주소로 들어왔을 때 보여줄 페이지
├─ drone-simulator/      # 자료 1개 = 폴더 1개, 안에 index.html
├─ lessons/              # 수업 차시별 자료
├─ assets/               # 공통 이미지·파일
└─ .github/              # Issue·PR 템플릿, 자동 검사
```

## 자료 추가하는 법

1. 새 폴더를 만들고 그 안에 `index.html`을 넣습니다. (폴더 이름은 영문 소문자와 `-` 사용)
2. 루트 `index.html`의 자료 목록에 카드를 하나 추가합니다.
3. 위 자료 목록 표에도 한 줄 추가합니다.

## 작업 규칙

- `main`은 배포본입니다. 직접 고치지 말고 `feature/자료이름`, `fix/고칠내용` 브랜치에서 작업한 뒤 Pull Request로 합칩니다.
- 커밋은 한 가지 변경씩 작게 나누고, 메시지는 `feat:`, `fix:`, `docs:`로 시작합니다.
- 질문·오류·자료 요청은 Issue로 남깁니다. 템플릿이 자동으로 뜹니다.
- 수업이 시작되면 Release에 `v1.0`처럼 버전을 남겨 그 학기 자료를 고정합니다.

자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 보세요.
