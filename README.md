# 음악 생성 AI 연구 저장소

> **API-first 접근** — 로컬 모델 다운로드 없이 클라우드 API만 사용합니다.

## 📁 저장소 구조

```
music-ai-research/
├── README.md                       # 이 파일
├── reports/                        # 조사 보고서
│   ├── 01_api_comparison.md        # API 비교 (가격, 기능, 인증)
│   ├── 02_quality_reviews.md       # 실제 사용자 품질 리뷰 종합
│   ├── 03_extended_research.md     # 확장 조사
│   ├── 04_full_comparison.md       # 종합 비교
│   └── 05_api_report.md            # API 상세 보고서
├── tests/                          # API 테스트 코드
│   ├── test_replicate_minimax.py    # Replicate MiniMax 음악 생성 테스트
│   └── test_fal_tts.py            # fal.ai TTS 테스트
└── .env.sample                     # 환경변수 샘플 (API 키)
```

## 🎵 비교한 서비스

| 서비스 | 음질 | 보컬 | 악기 | 한국어 | 가격 | API |
|--------|------|------|------|--------|------|-----|
| **Suno v4** | ⭐⭐⭐⭐☆ | ⭐⭐⭐⭐☆ | ⭐⭐⭐⭐☆ | ⭐⭐⭐☆☆ | Pro $10/월 | ❌ (웹 전용) |
| **Udio 1.5** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐☆ | ⭐⭐⭐☆☆ | Pro $10/월 | ❌ (웹 전용) |
| **MiniMax (Replicate)** | ⭐⭐⭐☆☆ | ⭐⭐⭐☆☆ | ⭐⭐⭐☆☆ | ⭐⭐☆☆☆ | **$0.15/곡** | ✅ |
| **fal.ai** (TTS/비디오) | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ❌ | ⭐⭐⭐☆☆ | Pay-per-use | ✅ |

## 🏆 핵심 결론

- **품질 우선**: Udio or Suno (웹 인터페이스, Pro 구독)
- **가성비/테스트**: **MiniMax via Replicate** ($0.15/곡, API 호출 가능)
- **TTS/보이스클론/비디오**: fal.ai (ElevenLabs 통합)

## 🚀 테스트 방법

### 1. Replicate MiniMax 음악 생성

```bash
# .env 파일에 Replicate API 키 설정
cp .env.sample .env
# → REPLICATE_API_TOKEN=your_token_here

# 테스트 실행
python tests/test_replicate_minimax.py
```

### 2. Suno 무료 테스트 (웹)

1. [suno.ai](https://suno.ai) 에 가입
2. 하루 10곡 무료 생성 가능
3. 프롬프트 예시: `"K-pop style, dreamy synth-pop, female vocals, Korean lyrics about summer night"`

## ⚠️ 공통 한계

- **한국어 보컬**: 아직 어느 서비스도 네이티브 수준 미달 ("외국인 투" 느낌)
- **장기 일관성**: 2분 이상 트랙에서 보컬 톤/악기 일관성 유지 어려움
- **저작권**: 모든 AI 음악 생성 서비스가 훈련 데이터 저작권 논란 중
- **프롬프트 의존**: 결과물 품질이 프롬프트 작성 능력에 크게 좌우됨

## 📌 현실적 사용 권장

> **영어/한국어 혼용 실험적 트랙** 또는 **BGM 용도**로 활용하는 것이 현실적입니다.
> K-Pop 스타일 상업 음악을 기대하기보다는 프로토타입/아이디어 스케치 용도로 접근하세요.

## 📅 조사 기준

- **기간**: 2024-2025년 사용자 리뷰
- **출처**: YouTube 리뷰 영상, Reddit 커뮤니티, 기술 미디어 평가
- **기준**: 실제 사용자 품질 평가 중심

---

*작성일: 2026-06-12 | 작성자: jwconnect*
