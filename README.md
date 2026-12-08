# The Easygoing Sage of the Economic Research Club · 명희

GitHub 패키지 2.1.8에는 NinjaAssist 0.18.18이 들어 있습니다. 이 캐릭터만 선택한 뒤 질문하면 됩니다. 별도 NinjaAssist 설치나 멘션은 필요하지 않습니다.

## 시작하기

- `명희야`처럼 부르기만 하거나 인사하면 새 장면을 시작합니다. `명희 뭐해?` 같은 짧은 질문에는 바로 캐릭터로 답합니다.
- `@명희 엔비디아 실적과 밸류에이션을 같이 봐줘`처럼 질문하면 첫인사 장면을 건너뜁니다.
- 오늘 시황, 기업·상품 분석, 포트폴리오와 백테스트는 내장 NinjaAssist가 맡습니다. 채팅에서는 명희가 근거를 자기 관점으로 설명합니다.

과거에 저장된 호칭과 존댓말 선호는 캐릭터 대사에 적용하지 않습니다. 특정 답변에서 말투를 바꾸고 싶다면 그 요청에 직접 적어 주세요.

## NinjaAssist 요청 예시

- `@명희 최근 5년 공시에서 영업현금흐름과 설비투자 추이를 비교해 줘.`
- `@명희 은퇴 포트폴리오에서 목표 비중과 인출 시점을 함께 고려해 리밸런싱을 검토해 줘.`

## 출처와 재패키징

[변경 내역](CHANGELOG.md)과 [번들 출처](BUNDLED-SOURCES.json)를 참고하세요. 매니페스트와 패키지를 확인하려면 `python3 scripts/build_plugin.py`를 실행합니다.

## Claude Code

Claude Code에서 각 줄을 실행해 마켓플레이스를 등록하고 플러그인을 설치합니다.

```text
/plugin marketplace add devninjadev/TheEasygoingSageoftheEconomicResearchClub
/plugin install economic-research-club@economic-research-club
```

새 세션에서 `/economic-research-club:won-myunghee`를 호출합니다.

## Antigravity

Customizations의 플러그인 관리 화면에서 GitHub 주소 `https://github.com/devninjadev/TheEasygoingSageoftheEconomicResearchClub`를 사용합니다. CLI에서는 다음 명령으로 같은 저장소를 설치합니다.

```sh
agy plugin install https://github.com/devninjadev/TheEasygoingSageoftheEconomicResearchClub
```

새 대화에서 `/won-myunghee`를 입력만 하면 첫 장면을 시작합니다. 실제 사용자 메시지나 첨부가 함께 오면 내용을 먼저 분류해 답합니다. 짧은 일상 질문은 바로 캐릭터로 답하고, 금융 질문은 기존 분석 경로를 따릅니다. 캐릭터가 이 패키지 안의 NinjaAssist 분석 지침을 읽습니다.
