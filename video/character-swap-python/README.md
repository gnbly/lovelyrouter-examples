# Character Swap API (Python)

Replace a person in an existing video clip with a reference character portrait while keeping the original motion, camera movement and audio, billed per finished second on [Lovely Router](https://lovelyrouter.com/use-cases/character-replacement).

## Run

```bash
export LOVELY_API_KEY=lr-...
pip install -r requirements.txt
python main.py \
  --video "https://example.com/clip.mp4" \
  --character "https://example.com/character.jpg"
```

- Docs: https://lovelyrouter.com/docs/api/video-replacements
- Live per-second prices: https://lovelyrouter.com/pricing
