# Strategy Radar

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

> "어느 업종에 들어가야 하는가"를 검증 가능한 세 개의 숫자로 바꿉니다 — 하이프 점수, 이익 풀의 위치, 소득 분포.

대부분의 커리어 조언은 두 가지 중 하나만 줍니다. 맞지만 쓸모없는 상식, 아니면 남의 운입니다. 이 저장소는 세 번째를 제시합니다. **먼저 하이프를 반증하고, 다음으로 돈이 어느 단계에 남는지 찾고, 소득을 모델링한 뒤, 90일 계획을 씁니다.** 그중 두 단계는 실행 가능한 코드이고, 나머지 두 단계는 질문이 미리 적힌 템플릿입니다.

## 무엇을 대체하는가

| 흔히 받는 답 | 왜 쓸 수 없는가 |
|---|---|
| "AI는 전망이 밝다" | 맞지만 반증 불가능하고 의사결정에 도움이 안 됨 |
| "나도 했으니 너도 할 수 있다" | 표본 크기 1의 생존자 편향 |
| 40쪽짜리 업종 보고서 | 결론이 "2030년 시장은 X조 원" |

Strategy Radar는 이 셋을 **순위**와 **그 순위가 틀리는 조건**을 함께 내는 프로세스로 대체합니다.

## 빠른 시작

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) 업종 점수 매기기 (5개 항목, 각 0–2점)
python scripts/hype_score.py --name "전고체 배터리" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) 소득 경로 계산 (의존성 없음)
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) 내 파라미터로 실행
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Agent 스킬로 설치

이 저장소는 **Agent Skills** 규약(`SKILL.md` + YAML frontmatter)을 따르므로, 호환 클라이언트는 그대로 불러올 수 있습니다.

| 환경 | 방법 |
|---|---|
| **DeepSeek Harness / DSH** | 폴더째 skills 디렉터리로 복사 (예: `resources/runtime/office-skills/strategy-radar/`) |
| **Claude Code / 호환 클라이언트** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **아무 LLM 채팅** | `SKILL.md`를 시스템 프롬프트에 붙여넣기. 인용된 `references/*.md`만 나중에 추가 |

자세한 내용은 [INSTALL.md](INSTALL.md).

## 구성

```
strategy-radar/
├─ SKILL.md                  진입점: 2개 모드, 5개 원칙, 출력 규칙
├─ references/               방법론 핸드북 11권
│  ├─ 00-method-map.md       7종 기관, 8축 비교, 5개 메타 원칙
│  ├─ 01-consulting.md       McKinsey 7단계 / BCG / Bain / Big4
│  ├─ 02-geopolitics.md      Eurasia / 워게임 / GPR 지수 / 제재 데이터
│  ├─ 03-macro.md            브리지워터 기계 / IMF-BIS-Fed / 재귀성
│  ├─ 04-buyside-sellside.md 바이사이드 CMA / PIMCO / 골드만 / CICC 6단 구성
│  ├─ 05-industry-frameworks.md 5포스 / S커브 / 수급표 / 비용곡선
│  ├─ 06-quant.md            팩터 계보 / 알파 파이프라인 / 과최적화 도구
│  ├─ 07-math-translation.md 방법론 → 수학적 대상, 한 장의 표
│  ├─ 08-hype-filter.md      하이프 5지표 + 4가지 역사적 교훈
│  ├─ 09-value-pool.md       이익 풀 분석 + 삽 파는 논리
│  └─ 10-income-model.md     소득 4승수, 7개 경로, 박사 학위의 기회비용
├─ workflows/                실행 가능한 4개 워크플로
├─ assets/                   프로필 schema, YAML 예시, 스코어카드, 보고서 템플릿
├─ scripts/                  income_model.py, hype_score.py
└─ tools/                    push_to_github.py (REST API, gh CLI 불필요)
```

## 다섯 가지 원칙

1. **모든 분석은 정보를 확률분포로 압축하는 일이다.** 불확실성 없는 점추정은 분석이 아니다.
2. **판단의 가치는 P&L까지의 거리에 비례한다.** 보고서 → 제안 → 포지션 → 소유권, 한 단계마다 자릿수가 바뀐다.
3. **재현 가능해야 확장 가능하다.** 재현할 수 없으면 "전문가 판단"이라고 명시해야 한다.
4. **이익 풀은 체인 끝에 있지 않다.** 대체 불가능한 투입재가 마진의 대부분을 가져가고, 소비자 브랜드는 가장 적게 가져간다.
5. **소득 ≈ 업종 매출총이익률 × 직무 희소성 × P&L까지의 거리 × 소유권.** 네 가지 모두 바꿀 수 있지만 순서가 중요하다.

## 실행되는 두 가지

**하이프 필터.** 5개 항목을 각 0–2점으로 채점. 주문/FID가 0이면 총점은 5/10에서 상한이 걸립니다. 앞의 네 항목은 서사로 오염되기 쉽지만 계약서는 그렇지 않기 때문입니다.

**소득 모델.** 포화 곡선 + 할인 누적:

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

항상 세 개의 숫자를 냅니다. 10년차 중앙값, P10(실패했을 때의 착지점), 20년 할인 누적(기회비용). 중앙값만 보고하는 것은 자기기만입니다.

## 데이터 고지

모든 급여·시장 규모·기업가치는 **2025–2026년 자릿수 추정치**이며, 공개 채용 공고, 지원자 자기신고(levels.fyi / WSO), 언론 보도, 헤드헌터 범위를 근거로 합니다. 예측도, 투자 조언도, 보상 보장도 아닙니다. 실제 중앙값은 온라인에서 보는 숫자보다 낮은 경우가 많은데, 보고 자체에 생존자 편향이 있기 때문입니다. 결론을 내리기 전에 파라미터를 자신의 값으로 바꾸십시오.

## 라이선스

MIT. [LICENSE](LICENSE) 참조.
