"""Phase 0: the voice loop. Speak Tamil, Chitti answers aloud.

Run with:  python -m chitti.main
Add --text to type instead of speaking (handy for testing the brain alone).
"""
import sys
import time

from dotenv import load_dotenv

from chitti.brain import Brain


def main() -> None:
    load_dotenv()
    typing_mode = "--text" in sys.argv
    brain = Brain()
    print("Chitti is ready. Press Ctrl+C to stop.\n")

    if not typing_mode:
        from chitti.audio import play_wav, record_until_enter
        from chitti.speech import speech_to_text, text_to_speech

    while True:
        if typing_mode:
            heard = input("You: ")
        else:
            input("Press Enter, then speak.")
            recording = record_until_enter()
            # Lesson 4: a latency budget. Time each step from "done speaking"
            # to Chitti's first sound, so we know which one to speed up.
            t0 = time.perf_counter()
            heard = speech_to_text(recording)
            t1 = time.perf_counter()
            print(f"You said: {heard}")

        answer = brain.reply(heard)
        print(f"Chitti: {answer}")

        if not typing_mode:
            t2 = time.perf_counter()
            audio = text_to_speech(answer)
            t3 = time.perf_counter()
            print(
                f"  (ears {t1 - t0:.1f}s + brain {t2 - t1:.1f}s + voice {t3 - t2:.1f}s"
                f" = {t3 - t0:.1f}s until Chitti starts talking)"
            )
            play_wav(audio)
            print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPoyittu varen! (Goodbye)")
