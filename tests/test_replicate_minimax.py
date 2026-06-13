# Replicate MiniMax 음악 생성 테스트
"""
Replicate API를 통해 MiniMax MusicGen 모델로 음악을 생성하는 테스트 스크립트

사용법:
    1. .env 파일에 REPLICATE_API_TOKEN 설정
    2. python tests/test_replicate_minimax.py

비용: 약 $0.15/생성 (Replicate MiniMax music-01 기준)
"""

import os
import time
import requests
from urllib.request import urlretrieve


def generate_music_with_replicate(
    prompt: str,
    duration: int = 10,
    output_filename: str = "output.wav"
) -> str:
    """
    Replicate API를 통해 MiniMax MusicGen으로 음악 생성

    Args:
        prompt: 음악 프롬프트 (장르, 스타일, 악기 등)
        duration: 생성할 음악 길이 (초, 기본 10초)
        output_filename: 저장할 파일명

    Returns:
        생성된 음악 파일 경로
    """
    api_token = os.environ.get("REPLICATE_API_TOKEN")
    if not api_token:
        raise ValueError(
            "REPLICATE_API_TOKEN 환경변수가 설정되지 않았습니다.\n"
            "https://replicate.com/account/api-tokens 에서 발급 후:\n"
            "export REPLICATE_API_TOKEN='your_token_here'"
        )

    headers = {
        "Authorization": f"Token {api_token}",
        "Content-Type": "application/json"
    }

    # MiniMax MusicGen 모델 (music-01)
    model_version = "mini-max/music-01:a0a0314e6b7fc4595a29f94b05ab2be46b5be0e2eb54cd1a7ebeb0e5a6570b23"

    # 1) 예측 요청
    print(f"🎵 음악 생성 요청 중...")
    print(f"   프롬프트: {prompt}")
    print(f"   길이: {duration}초")

    response = requests.post(
        "https://api.replicate.com/v1/predictions",
        headers=headers,
        json={
            "version": model_version,
            "input": {
                "prompt": prompt,
                "duration": duration,
                "top_k": 250,
                "top_p": 0.99,
                "temperature": 1.0,
            }
        }
    )
    response.raise_for_status()
    prediction = response.json()
    prediction_id = prediction["id"]
    print(f"   예측 ID: {prediction_id}")

    # 2) 완료 대기 (폴링)
    print(f"⏳ 완료 대기 중...")
    while True:
        status_response = requests.get(
            f"https://api.replicate.com/v1/predictions/{prediction_id}",
            headers=headers
        )
        status_response.raise_for_status()
        status_data = status_response.json()

        status = status_data["status"]
        if status == "succeeded":
            break
        elif status in ("failed", "canceled"):
            raise RuntimeError(f"예측 실패: {status_data.get('error', 'Unknown error')}")

        print(f"   상태: {status}...")
        time.sleep(2)

    # 3) 결과 다운로드
    output_url = status_data["output"]
    print(f"✅ 생성 완료! 다운로드 중...")
    print(f"   URL: {output_url}")

    urlretrieve(output_url, output_filename)
    print(f"   저장 완료: {output_filename}")

    return output_filename


def test_prompts():
    """다양한 프롬프트로 테스트 실행"""

    test_cases = [
        {
            "name": "K-Pop 스타일",
            "prompt": "K-pop style, upbeat electronic, female vocals, dreamy synth, summer vibes, 120 BPM",
            "duration": 10,
            "filename": "tests/output_kpop.wav"
        },
        {
            "name": "로파이 힙합",
            "prompt": "Lo-fi hip hop, chill beats, jazz piano, vinyl crackle, study music, relaxing",
            "duration": 10,
            "filename": "tests/output_lofi.wav"
        },
        {
            "name": "오케스트라",
            "prompt": "Epic orchestral, cinematic, string section, brass, dramatic, film score style",
            "duration": 10,
            "filename": "tests/output_orchestra.wav"
        },
        {
            "name": "한국어 가사 테스트",
            "prompt": "Korean ballad, emotional piano, female vocals singing about love and farewell, soft melody",
            "duration": 10,
            "filename": "tests/output_korean_ballad.wav"
        },
    ]

    print("=" * 60)
    print("🎵 Replicate MiniMax 음악 생성 테스트")
    print("=" * 60)
    print()

    results = []
    for i, test in enumerate(test_cases, 1):
        print(f"\n[{i}/{len(test_cases)}] {test['name']}")
        print("-" * 40)
        try:
            filepath = generate_music_with_replicate(
                prompt=test["prompt"],
                duration=test["duration"],
                output_filename=test["filename"]
            )
            results.append({
                "name": test["name"],
                "status": "성공",
                "file": filepath
            })
        except Exception as e:
            print(f"   ❌ 실패: {e}")
            results.append({
                "name": test["name"],
                "status": "실패",
                "error": str(e)
            })

    # 결과 요약
    print("\n" + "=" * 60)
    print("📊 테스트 결과 요약")
    print("=" * 60)
    for r in results:
        status_emoji = "✅" if r["status"] == "성공" else "❌"
        print(f"{status_emoji} {r['name']}: {r['status']}")
        if r["status"] == "성공":
            print(f"   파일: {r['file']}")
        else:
            print(f"   오류: {r.get('error', 'Unknown')}")

    return results


def single_test():
    """단일 테스트 (빠른 확인용)"""
    prompt = input("프롬프트 입력 (기본값: K-pop electronic): ").strip()
    if not prompt:
        prompt = "K-pop style electronic music, upbeat, synth pop, female vocals"

    duration = input("길이(초) (기본값: 10): ").strip()
    duration = int(duration) if duration else 10

    filename = input("출력 파일명 (기본값: tests/output.wav): ").strip()
    if not filename:
        filename = "tests/output.wav"

    return generate_music_with_replicate(prompt, duration, filename)


if __name__ == "__main__":
    import sys

    print("Replicate MiniMax 음악 생성 테스트")
    print()
    print("모드 선택:")
    print("  1. 전체 테스트 (4개 프롬프트)")
    print("  2. 단일 테스트 (사용자 입력)")
    print()

    # 자동으로 전체 테스트 실행 (인자 없으면)
    if len(sys.argv) > 1 and sys.argv[1] == "--single":
        single_test()
    else:
        print("전체 테스트를 실행합니다. (--single 로 단일 테스트)")
        print()
        test_prompts()
