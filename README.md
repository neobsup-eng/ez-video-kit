# 부동산이지 업데이트 영상 디자인 키트

마케팅팀과 개발팀이 올리는 「N월 N주차 부동산이지 업데이트」 영상을 같은 디자인으로 맞추는 Claude Code 플러그인입니다.
기능이 겹쳐도 괜찮고, 화면 디자인만 맞추면 됩니다.

## 설치 (Claude Code에 두 줄)

```
/plugin marketplace add https://github.com/neobsup-eng/ez-video-kit.git
/plugin install ez-update-video-kit@ez-video-kit
```

설치 후 Claude Code를 한 번 다시 열어 주세요.

## 쓰는 법

Claude Code에 이렇게 쓰고 플로우 반영 내역을 그대로 붙여넣습니다.

```
이번 주 업데이트 영상 만들어줘
(반영 내역 붙여넣기)
```

시안 한 장 → 확인 → 렌더 → 배경음악 고르기 → 완성본 → 썸네일 → 제목·설명 → 기능별 쇼츠 순서로 진행합니다.
처음 한 번은 Python 3.10+, ffmpeg, Node.js 18+가 필요합니다. 없으면 Claude가 무엇을 설치할지 알려 줍니다.

## 디자인 한눈에

| 후킹 | 오프닝 | 파란 챕터 화면 |
|---|---|---|
| ![후킹](guide/img/g01.jpg) | ![오프닝](guide/img/g02.jpg) | ![챕터](guide/img/g03.jpg) |
| **실제 화면 + 빨간 테두리** | **정리** | **엔딩 → 이지 로고** |
| ![실제 화면](guide/img/g05.jpg) | ![정리](guide/img/g06.jpg) | ![엔딩](guide/img/g07.jpg) |

| 쇼츠 | 쇼츠 엔딩 | 썸네일 |
|---|---|---|
| ![쇼츠](guide/img/g09.jpg) | ![쇼츠 엔딩](guide/img/g10.jpg) | ![썸네일](guide/img/g11.jpg) |

- 화면 1920×1080, 글꼴 Pretendard, 왼쪽 위 이지 로고(배경판 없이), 오른쪽 위 「이지 무료사용 / 설명글 링크👇」
- 무료사용 주소는 엔딩 영상과 유튜브 설명란에만 넣습니다
- 영상 순서: 후킹 2장면 → 오프닝 → 기능마다 파란 챕터·설명·정리 → 엔딩 「모두 무료로 이용!」 → 맨 끝 이지 로고 3초
- 효과음은 정해진 5가지만 씁니다. 배경음악은 들어 있지 않으니 상업용 무료 곡을 골라 출처를 남겨 주세요
- 캡처에 고객 이름·전화번호·주소가 보이면 안 됩니다(예시 데이터로)

자세한 규칙은 [SKILL.md](plugins/ez-update-video-kit/skills/ez-update-video-kit/SKILL.md)에 있습니다.
