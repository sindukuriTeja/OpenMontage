"""Generate full-length narration WAV for mori-no-seishin (210 seconds)."""
import json
import wave
from pathlib import Path
from piper import PiperVoice
from piper.config import SynthesisConfig

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "piper_models" / "en_US-lessac-medium.onnx"
CONFIG = ROOT / "piper_models" / "en_US-lessac-medium.onnx.json"
OUT_WAV = ROOT / "remotion-composer" / "public" / "narration_mori.wav"
PROPS   = ROOT / "remotion-composer" / "public" / "demo-props" / "mori-no-seishin.json"

# Full script timed to ~210 seconds at a slow, cinematic pace.
# Each paragraph is separated by a blank line which Piper treats as a long pause.
SCRIPT = """
In the oldest forests, time moves differently.
The air is thick with the memory of rain, and the light falls in long gold threads through the canopy above.

Here, ancient trees stand as silent witnesses to centuries of slow, unhurried change.
Their roots reach deeper than any question we could ask of them.

A spirit stirs among the roots and the fog.
It has no name that human tongues can shape.
It is called by wind, drawn forward by the scent of cedar and cold stone and rain.

The gate opens only to those who have learned to listen.
Not with their ears, but with the quiet place behind their thoughts.

Moss-covered stones hold the memory of ten thousand seasons.
Of winters that swallowed the world, and springs that returned it.
Of summers that burned gold and slow, and autumns that scattered everything like letters never sent.

Light finds its way even into the deepest canopy.
Each beam a thread connecting sky to earth, a reminder that nothing is truly sealed from the warmth above.

Rivers carry the forest's secrets to the sea.
The spirit follows the water, reading its ancient language.
The language of stone worn smooth, of banks carved patient and deep, of reflections that hold the sky upside down.

The oldest tree remembers the first rain.
It has felt the weight of every season since, and has not once complained.
Its roots reach deeper than any question we could bring to it.
Its branches hold more silence than any cathedral we have built.

Under a moonless sky, the spirit finally dances.
There is no audience. There is no stage. There is only the motion, and the dark, and the soft percussion of wind in high branches.

Petals fall like forgotten words.
White and slow against the dark, each one a thought released, a weight set gently down.

In the grove, fireflies write poetry in light.
Brief, brilliant, unreadable. The best kind.

The forest holds its breath.

As dawn approaches, the mist retreats to the valleys.
The darkness thins, and the shapes of things return.
First as shadows. Then as outlines. Then, slowly, as themselves.

Gold replaces silver. Warmth replaces wonder.
The golden hour arrives without announcement, as all the best things do.

When the forest speaks plainly, it speaks in light.
The spirit listens, grateful, unhurried, unchanged.

The journey was never about the destination.
It was about learning to be still in a world that never stops moving.
About finding the long silence underneath the noise.

The eternal forest asks nothing of you.
It does not need your understanding. It does not need your praise.
It asks only that you remember it.
That somewhere in the life you return to, you carry a small piece of this quiet with you.

The forest remembers every soul that passed beneath its branches.
And the spirit endures, as it always has,
moving between the roots and the rain and the long gold light of morning.

There is a kind of peace that cannot be built or bought.
It can only be found.
And it is always here, waiting, patient as stone, quiet as moss, enduring as the oldest tree.

Return to this place whenever the world grows too loud.
The forest will be here. The spirit will be here.
And so, in some small way, will you.
"""

def main() -> None:
    config_path = str(CONFIG) if CONFIG.exists() else None
    print(f"Loading model: {MODEL.name}")
    voice = PiperVoice.load(str(MODEL), config_path=config_path)

    # Slow pace for cinematic feel
    syn_config = SynthesisConfig(
        speaker_id=0,
        length_scale=1.3,   # 30% slower than default
    )

    print("Generating narration (this takes ~30 seconds)...")
    OUT_WAV.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT_WAV), "wb") as wf:
        voice.synthesize_wav(SCRIPT.strip(), wf, syn_config=syn_config)

    # Report duration
    with wave.open(str(OUT_WAV)) as wf:
        dur = wf.getnframes() / wf.getframerate()
    print(f"Narration saved: {OUT_WAV.name}  ({dur:.1f}s / {dur/60:.1f} min,  {OUT_WAV.stat().st_size//1024} KB)")

    if dur < 180:
        print(f"WARNING: narration is only {dur:.0f}s — video is 210s. Consider adding more script.")

    # Wire into props
    with open(PROPS, "r", encoding="utf-8") as f:
        props = json.load(f)

    props["audio"] = {
        "narration": {
            "src": "narration_mori.wav",
            "volume": 1.0
        }
    }

    with open(PROPS, "w", encoding="utf-8") as f:
        json.dump(props, f, indent=2)

    print("Props updated.")
    print("\nRun:  python render_demo.py mori-no-seishin")

if __name__ == "__main__":
    main()
