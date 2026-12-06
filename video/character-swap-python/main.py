"""Submit a video character swap job on Lovely Router and poll until completion."""

import argparse
import os
import sys
import time
import requests

ORIGIN = "https://lovelyrouter.com"


def main() -> None:
    parser = argparse.ArgumentParser(description="Swap a character into a video clip.")
    parser.add_argument("--video", required=True, help="Public URL of the source video clip")
    parser.add_argument("--character", required=True, help="Public URL of the reference character image")
    parser.add_argument("--model", default="minimax-h3-character-swap", help="Video replacement model ID")
    args = parser.parse_args()

    api_key = os.environ.get("LOVELY_API_KEY")
    if not api_key:
        sys.exit("Set LOVELY_API_KEY first (create one at https://lovelyrouter.com/signup)")

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    res = requests.post(
        f"{ORIGIN}/v1/videos/replacements",
        headers=headers,
        json={"model": args.model, "video_url": args.video, "character_image_url": args.character},
        timeout=60,
    )
    res.raise_for_status()
    job = res.json()
    job_id = job["id"]
    print(f"Created job {job_id} (request id: {res.headers.get('x-lovely-request-id', 'n/a')})")

    while True:
        poll = requests.get(f"{ORIGIN}/v1/videos/replacements/{job_id}?wait=25", headers=headers, timeout=45)
        poll.raise_for_status()
        data = poll.json()
        status = data.get("status")
        print(f"  status: {status}")
        if status in ("completed", "succeeded"):
            print("Video URL:", data.get("video_url") or data.get("output_url"))
            if data.get("cost_usd") is not None:
                print(f"Billed cost: ${data['cost_usd']:.4f}")
            return
        if status in ("failed", "canceled"):
            sys.exit(f"Job ended with status={status}: {data.get('error')}")
        time.sleep(3)


if __name__ == "__main__":
    main()
