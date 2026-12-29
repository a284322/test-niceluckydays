# 심리테스트 상자 (test.niceluckydays.com)

무료 심리테스트 6종. 회원가입·설치 없이 3분이면 결과가 나오고, 결과 카드를 이미지(PNG)로 저장하거나 링크로 공유할 수 있습니다.

## 테스트

| 파일 | 제목 | 문항 | 유형 |
|---|---|---|---|
| `money.html` | 2027 내 돈이 새는 곳 · 재물운 유형 | 10 | 8 |
| `love.html` | 은근히 티 나는 내 연애·밀당 스타일 | 10 | 5 (기존 공유 링크용 유형 8개 유지) |
| `burnout.html` | 지금 내 멘탈·번아웃 위험도 | 8 | 6 |
| `animal.html` | 동물로 보는 내 진짜 성격 | 10 | 8 |
| `travel.html` | 지금 나한테 딱 맞는 여행지 유형 | 8 | 6 |
| `luck2027.html` | 2027년 나를 빛낼 행운 키워드 | 8 | 8 |

홈(`index.html`), 소개(`about.html`), 개인정보처리방침(`privacy.html`) 포함.

## 구조

- `content.py` — 6개 테스트의 문항·선택지(유형별 점수)·결과 유형 문구. **문구를 고칠 때는 여기만 고치고 `build.py`를 다시 돌린다.**
- `build.py` — HTML·sitemap·robots·styles.css 생성기. `GA_ID` 환경변수(기본 `G-B6R2PBMDW1`).
- `site.css` — 사이트 기본 CSS. `styles.css`는 `site.css` + `_meta/family-bar-2026-12-04/family-bar-v4.css`를 합쳐 생성된다(직접 고치지 말 것).
- `quiz.js` — 퀴즈 엔진 + 결과 카드(Canvas 1080×1350) + 링크 공유. `?r=유형키`로 결과 딥링크.
- `make_og.py` — `assets/og-cover.png` 생성.
- `check_site.py` — 로컬 390px 검증(플로우·오버플로·PNG 다운로드).

## 빌드

```
GA_ID=G-B6R2PBMDW1 python3 build.py
```

CSS나 `quiz.js`를 고치면 `build.py`의 `CSS_VER`를 올려 캐시를 갱신한다.

## 배포

GitHub Pages(`a284322/test-niceluckydays`, main / root) + 가비아 DNS `test` CNAME → `a284322.github.io.`. HTTPS 강제 적용됨.

## 광고·분석

- AdSense `ca-pub-7905972440351261`, 수동 배너 슬롯 `6595337008`(상단)·`2808135239`(하단). 자동 광고는 이 서브도메인에서 페이지 제외(모바일 앵커가 선택 버튼을 가리지 않게).
- GA4 `G-B6R2PBMDW1` (속성 `심리테스트 상자 (test.niceluckydays.com)`).
