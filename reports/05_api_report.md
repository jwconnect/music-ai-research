# 음악 생성 AI — API 우선 전략 보고서

**작성일**: 2026-06-12  
**원칙**: API 우선, 로컬 모델 다운로드 금지

---

## ⚠️ 교훈

21GB HeartMuLa 모델을 로컬에 설치했으나 CPU-only 환경에서 실행 불가(30초 곡 = 8시간+).  
**앞으로 음악/AI 프로젝트는 항상 API 먼저 조사, 저렴한 서비스 우선 탐색.**

---

## 🎯 추천 저렴 음악 생성 API

### 1. MiniMax Music 2.6 (Replicate) — ⭐ 최우선

| 항목 | 내용 |
|------|------|
| **가격** | **$0.15 per output** (매우 저렴) |
| **모델 ID** | `minimax/music-2.6` |
| **입력** | 가사(lyrics) + 프롬프트(prompt) 또는 instrumental 모드 |
| **출력** | mp3/wav/pcm, 최대 44100Hz, 256000bps |
| **특징** | 가사 자동 생성(lyrics_optimizer), 구조 태그 지원([Intro],[Verse],[Chorus] 등) |
| **실행 시간** | 약 54초 |
| **링크** | https://replicate.com/minimax/music-2.6 |

```python
# Replicate Python API 예시
import replicate
output = replicate.run(
    "minimax/music-2.6",
    input={
        "prompt": "E minor, 90 BPM, acoustic guitar ballad, male vocal, emotional",
        "lyrics": "[Verse]\nI still remember you...",
        "audio_format": "mp3"
    }
)
```

### 2. Replicate — 기타 음악/오디오 모델

| 모델 | 기능 | 대략적 가격 |
|------|------|-----------|
| `minimax/music-2.6` | 전곡 생성 (가사+악기) | $0.15/곡 |
| `gemini-3.1-flash-tts` | Google TTS (70+ 언어) | 저렴 |
| `seedance-2.0` | ByteDance 비디오+오디오 | 중간 |

### 3. fal.ai — 오디오/음악 모델

| 항목 | 내용 |
|------|------|
| **오디오 섹션** | Audio 카테고리 확인 (docs.fal.ai) |
| **장점** | 빠른 추론, 다양한 모델 통합 |
| **링크** | https://fal.ai/docs |

### 4. 기타 고려 서비스

| 서비스 | 특징 | 가격 |
|--------|------|------|
| **Suno API** | 최고 품질 음악 생성 | 월 구독 (상대적으로 비쌈) |
| **Udio API** | Suno 대안 | 월 구독 |
| **Stable Audio** | Stability AI, 오픈소스 모델도 있음 | API 또는 로컬 |
| **MusicGen (Meta)** | 오픈소스, API 서비스 있음 | 저렴 |

---

## 💰 비용 비교 (1곡 기준)

| 서비스 | 예상 비용 | 실행 시간 | 품질 |
|--------|----------|----------|------|
| **MiniMax (Replicate)** | **$0.15** | ~54초 | 중상 |
| Suno | $8~15/월 구독 | 빠름 | 최상 |
| Udio | $10~30/월 구독 | 빠름 | 최상 |
| Google TTS | 거의 무료 | 즉시 | 보통 |
| 로컬 HeartMuLa | 전기료+시간 | 8시간+ | 상 |

---

## 🔧 즉시 테스트 가능한 방법

### Replicate API 사용 (MiniMax Music 2.6)

```bash
# 1. API 키 발급: https://replicate.com/account/api-tokens
# 2. curl로 테스트

curl -s -X POST \
  -H "Authorization: Token $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "version": "minimax/music-2.6",
    "input": {
      "prompt": "Korean ballad, piano, emotional, slow tempo",
      "lyrics": "[Verse]\n당신을 기억해요\n그날의 따스한 햇살을",
      "audio_format": "mp3"
    }
  }' \
  https://api.replicate.com/v1/predictions
```

### Python SDK

```bash
pip install replicate
```

```python
import replicate
import os

os.environ["REPLICATE_API_TOKEN"] = "your_token"

output = replicate.run(
    "minimax/music-2.6",
    input={
        "prompt": "Korean ballad, piano, emotional, slow tempo",
        "lyrics": "[Verse]\n당신을 기억해요\n그날의 따스한 햇살을",
        "audio_format": "mp3",
        "bitrate": 256000,
        "sample_rate": 44100
    }
)

# output URL에서 MP3 다운로드
print(output)
```

---

## 📋 프로젝트 적용 시나리오

### 시나리오 A: 빠른 프로토타입
- **Replicate + MiniMax Music 2.6**
- $0.15/곡, 가사+프롬프트 입력
- 1~2분 내 결과 확인

### 시나리오 B: 고품질 상업용
- **Suno API** 또는 **Udio API**
- 월 구독, 최고 품질
- 전문 음악 제작 수준

### 시나리오 C: 저비용 대량 생성
- **MusicGen API** (Replicate/fal.ai)
- instrumental 중심, 더 저렴
- 배경음악, BGM 등에 적합

---

## 🚀 다음 단계

1. **Replicate 계정 생성** 및 API 키 발급
2. **MiniMax Music 2.6로 한국어 가사 테스트** ($0.15)
3. 결과 확인 후 Suno/Udio와 비교
4. songsee로 생성된 오디오 분석 및 평가

---

## 📌 핵심 명령어 (이미 설치된 도구)

```bash
# songsee로 오디오 분석
export PATH=$PATH:$HOME/go/bin
songsee generated.mp3 --viz spectrogram,mel,chroma,mfcc -o analysis.png

# 가상환경 (HeartMuLa 로컬 — 향후 GPU 환경에서만 사용)
cd ~/heartmula-research && . .venv/bin/activate
```

---

**결론**: API 우선으로 전환. MiniMax Music 2.6 ($0.15/곡)로 즉시 테스트 시작. 로컬 21GB 모델은 보관만.
