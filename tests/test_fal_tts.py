# fal.ai API를 통한 TTS (ElevenLabs) 테스트
"""
fal.ai의 ElevenLabs 통합 API를 통해 TTS (Text-to-Speech)를 테스트하는 스크립트

사용법:
    1. .env 파일에 FAL_KEY 설정
    2. python tests/test_fal_tts.py

참고: fal.ai는 순수 음악 전곡 생성보다는 TTS/보이스클론에 강점이 있음
"""

import os
import time
import requests
from urllib.request import urlretrieve


def generate_tts_with_fal(
    text: str,
    voice_id: str = "default",
    output_filename: str = "tests/output_tts.mp3"
) -> str:
    """
    fal.ai ElevenLabs TTS API로 음성 생성

    Args:
        text: 변환할 텍스트
        voice_id: 음성 ID (기본값 사용 가능)
        output_filename: 저장할 파일명

    Returns:
        생성된 오디오 파일 경로
    """
    api_key = os.environ.get("FAL_KEY")
    if not api_key:
        raise ValueError(
            "FAL_KEY 환경변수가 설정되지 않았습니다.\n"
            "https://fal.ai/dashboard 에서 발급 후:\n"
            "export FAL_KEY='your_key_here'"
        )

    headers = {
        "Authorization": f"Key {api_key}",
        "Content-Type": "application/json"
    }

    print(f"🗣️  TTS 생성 요청 중...")
    print(f"   텍스트: {text[:50]}...")

    # fal.ai ElevenLabs TTS 엔드포인트
    response = requests.post(
        "https://fal.run/fal-ai/elevenlabs/tts",
        headers=headers,
        json={
            "text": text,
            "voice_id": voice_id,
            "model": "eleven_multilingual_v2"
        },
        timeout=60
    )
    response.raise_for_status()
    result = response.json()

    # 결과 다운로드
    audio_url = result.get("audio_url") or result.get("output", {}).get("audio_url")
    if not audio_url:
        raise RuntimeError(f"응답에서 audio_url을 찾을 수 없음: {result}")

    print(f"✅ 생성 완료! 다운로드 중...")
    urlretrieve(audio_url, output_filename)
    print(f"   저장 완료: {output_filename}")

    return output_filename


def test_korean_tts():
    """한국어 TTS 테스트"""
    print("=" * 60)
    print("🗣️  fal.ai ElevenLabs TTS 테스트 (한국어)")
    print("=" * 60)
    print()

    test_texts = [
        "안녕하세요, 이것은 AI 음성 합성 테스트입니다.",
        "여름밤의 꿈같은 분위기를 담은 음악을 들어보세요.",
        "Hello, this is a voice synthesis test in English.",
    ]

    results = []
    for i, text in enumerate(test_texts, 1):
        print(f"\n[{i}/{len(test_texts)}] 테스트")
        print(f"   텍스트: {text}")
        try:
            filepath = generate_tts_with_fal(
                text=text,
                output_filename=f"tests/output_tts_{i}.mp3"
            )
            results.append({"text": text[:30], "status": "성공", "file": filepath})
        except Exception as e:
            print(f"   ❌ 실패: {e}")
            results.append({"text": text[:30], "status": "실패", "error": str(e)})

    print("\n" + "=" * 60)
    print("📊 TTS 테스트 결과 요약")
    print("=" * 60)
    for r in results:
        emoji = "✅" if r["status"] == "성공" else "❌"
        print(f"{emoji} {r['text']}... : {r['status']}")

    return results


if __name__ == "__main__":
    test_korean_tts()
