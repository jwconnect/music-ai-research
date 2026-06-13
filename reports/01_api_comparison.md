# 음악 생성 AI 프로젝트 연구 보고서

**작성일**: 2026-06-12  
**연구자**: cjw  
**환경**: Linux (CPU-only, 16GB RAM)

---

## 1. 프로젝트 목표

오픈소스 AI 음악 생성 도구 **HeartMuLa**를 설치하고, 가사 + 태그 기반 전곡 생성 파이프라인을 구축 및 검증합니다. 현재 머신(CPU-only)의 한계를 파악하고, 실행 가능한 대안을 모색합니다.

---

## 2. 하드웨어/소프트웨어 환경

- **OS**: Linux 6.14.0-37-generic
- **CPU**: Intel Core i7-4600U (듀얼코어 / 4스레드)
- **RAM**: 16GB (여유 약 8GB)
- **GPU**: 미탑재 (CPU-only 환경)
- **Python**: 3.10.20 (가상환경: uv)
- **디스크**: 219GB 중 143GB 여유
- **기타 설치 도구**: uv, Go 1.22, ffmpeg, songsee

---

## 3. HeartMuLa 설치 결과

### 3.1 설치 성공 항목

1. **저장소 클론**: `~/heartmula-research`
2. **가상환경 생성**: Python 3.10 + uv pip
3. **heartlib 패키지 설치**: 의존성 충돌 해결
   - `datasets` 업그레이드 (pyarrow 호환성)
   - `transformers` 4.57.0 → 5.11.0 업그레이드
4. **소스 코드 패치 2건 적용**:
   - **RoPE 캐시 재초기화**: `modeling_heartmula.py`의 `setup_caches()`에 meta-device 로딩 후 RoPE 캐시 빌드 로직 추가
   - **HeartCodec ignore_mismatched_sizes**: `music_generation.py`의 2개 `from_pretrained()` 호출에 `ignore_mismatched_sizes=True` 추가 (VQ codebook scalar vs 0-d tensor 불일치 해결)
5. **모델 체크포인트 다운로드 완료**:
   - HeartMuLaGen (메타): tokenizer + config
   - HeartMuLa-oss-3B: 15GB (4개 safetensors 샤드, 4.6G+4.6G+4.6G+0.9G)
   - HeartCodec-oss: 6.2GB (2개 safetensors 샤드)

### 3.2 CPU 성능 벤치마크

| 항목 | 결과 |
|------|------|
| 실행 모드 | CPU, lazy_load=true |
| 오디오 길이 | 30,000ms (30초) |
| 추론 스텝 | 375 스텝 |
| **1스텝당 소요 시간** | **약 79초** |
| **총 예상 소요 시간** | **약 8시간+** |
| VRAM 사용 | 해당없음 (CPU-only) |
| RAM 사용 | 추정 6~8GB (lazy_load 시 순차적 로딩) |

**결론**: 현재 CPU 환경에서는 HeartMuLa 3B 모델 실행이 **비실용적**입니다. GPU 환경 필수.

---

## 4. 사용 가능한 도구 목록

| 도구 | 카테고리 | 기능 | 설치 상태 | 실행 가능 여부 |
|------|----------|------|----------|-------------|
| **HeartMuLa** | 음악 생성 | 가사 + 태그 → 전곡 생성 (오픈소스 Suno 대안) | ✅ 설치 완료 | ❌ CPU에서 비실용적 |
| **songsee** | 오디오 분석 | 스펙트로그램, Mel, Chroma, MFCC 시각화 | ✅ 설치 완료 | ✅ 즉시 사용 가능 |
| **ComfyUI** | 통합 생성 워크플로우 | AudioCraft/MusicGen 등 노드 기반 | ❌ 미설치 | GPU 필요 |
| **AudioCraft** | 음악 생성 | Meta의 MusicGen, AudioGen, MAGNeT | ❌ 미설치 | FFmpeg-dev 라이브러리 부재로 설치 실패 |

---

## 5. songsee 사용법

songsee는 Go로 작성된 CLI 오디오 시각화 도구입니다. 설치 완료 및 실행 확인됨.

```bash
# PATH 설정 (필요시)
export PATH=$PATH:$HOME/go/bin

# 기본 스펙트로그램 생성
songsee track.mp3

# 다중 패널 시각화 (2x2 그리드)
songsee track.mp3 --viz spectrogram,mel,chroma,mfcc -o analysis.png

# 시간 슬라이스 분석
songsee track.mp3 --start 12.5 --duration 8 -o slice.png

# 사용 가능한 시각화 타입
# spectrogram, mel, chroma, hpss, selfsim, loudness, tempogram, mfcc, flux
```

**데모 결과**: `~/heartmula-research/assets/test_analysis.png` — 440Hz 사인파 테스트 톤의 4패널 분석 생성 완료.

---

## 6. 향후 실행 전략

### 전략 A: GPU 클라우드 사용 (⭐ 권장)

| 서비스 | GPU | 비용 | 장점 |
|--------|-----|------|------|
| **Google Colab (무료)** | T4 (16GB VRAM) | 무료 | HeartMuLa 3B lazy_load로 가능 |
| **Lambda Labs** | A10/RTX 6000 | 시간당 과금 | 안정적, 빠른 다운로드 |
| **HuggingFace Spaces** | - | 무료(데모) | 설치 없이 웹에서 테스트 |

HeartMuLa 데모: https://heartmula.github.io/

### 전략 B: 더 가벼운 모델 탐색

| 모델 | 크기 | 특징 |
|------|------|------|
| **MusicGen-small** | 300MB | Meta, 텍스트/멜로디 컨디셔닝 |
| **Stable Audio Open** | 1.1GB | Stability AI, 텍스트 → 오디오 |
| **Riffusion** | 500MB | Stable Diffusion 기반 스펙트로그램 생성 |

### 전략 C: HeartMuLa 3B 최적화 (현재 머신에서 시도 가능)

- **int8/4bit 양자화**: `transformers` + `bitsandbytes` 적용
- **float16 사용**: `--mula_dtype=float16` (CPU autocast는 bf16 미지원)
- **더 짧은 오디오**: `--max_audio_length_ms=10000` (10초) → 2시간+ 예상
- **결론**: CPU 최적화로도 여전히 비실용적

---

## 7. 파일 및 디렉토리 경로

```
~/heartmula-research/
├── .venv/                      # Python 3.10 가상환경
├── src/heartlib/               # 소스 코드 (패치 적용됨)
│   ├── heartmula/
│   │   └── modeling_heartmula.py    # RoPE 캐시 패치
│   └── pipelines/
│       └── music_generation.py      # HeartCodec 패치
├── ckpt/                       # 모델 체크포인트
│   ├── HeartMuLa-oss-3B/       # 15GB
│   ├── HeartCodec-oss/         # 6.2GB
│   ├── tokenizer.json
│   └── gen_config.json
├── assets/
│   ├── lyrics.txt              # 테스트 가사 샘플
│   ├── tags.txt                # 테스트 태그 샘플
│   ├── test_tone.wav           # 440Hz 테스트 톤
│   └── test_analysis.png       # songsee 분석 결과
└── examples/
    └── run_music_generation.py # 실행 스크립트
```

---

## 8. 핵심 명령어

```bash
# 가상환경 활성화
cd ~/heartmula-research && . .venv/bin/activate

# HeartMuLa 음악 생성 (GPU 환경용)
python ./examples/run_music_generation.py \
  --model_path=./ckpt \
  --version="3B" \
  --lyrics="./assets/lyrics.txt" \
  --tags="./assets/tags.txt" \
  --save_path="./assets/output.mp3" \
  --mula_device=cuda \
  --codec_device=cuda \
  --lazy_load=true \
  --max_audio_length_ms=240000

# songsee 오디오 분석
export PATH=$PATH:$HOME/go/bin
songsee ./assets/test_tone.wav --viz spectrogram,mel,chroma,mfcc -o analysis.png
```

---

## 9. 참고 링크

- HeartMuLa GitHub: https://github.com/HeartMuLa/heartlib
- HeartMuLa Paper: https://arxiv.org/abs/2601.10547
- HeartMuLa 데모: https://heartmula.github.io/
- HeartMuLa HuggingFace: https://huggingface.co/HeartMuLa
- songsee: https://github.com/steipete/songsee
- License: Apache-2.0

---

## 10. 연구 결론

1. **HeartMuLa는 오픈소스 AI 음악 생성 분야의 최신 모델**이며, Apache-2.0 라이선스로 상업적 사용 가능합니다.
2. **3B 모델은 최소 8GB VRAM이 필요**하며, 16GB VRAM에서 comfortable하게 실행됩니다.
3. **현재 CPU-only 머신에서는 직접 실행이 불가능**합니다 (30초 곡 기준 8시간+).
4. **실제 음악 생성을 위해서는 GPU 클라우드(Colab, Lambda 등)로 이전**하거나, **더 가벼운 모델(MusicGen-small 등)을 탐색**해야 합니다.
5. **songsee 오디오 분석 도구는 즉시 사용 가능**하며, 생성된 음악의 품질 평가에 유용합니다.

---

**다음 단계 제안**: Google Colab 노트북 작성하여 HeartMuLa 3B GPU 실행, 또는 MusicGen-small 로컬 설치 시도.
