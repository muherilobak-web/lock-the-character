# Lock the Character, Lock the Look — reusable AI video formula entry.
import os

TEXT = """LOCK THE LOOK
1) MASTER SHEET: front/side/3-4, 6 expressions/poses, full-body. Anchors face/eyes/nose/hair/proportions/outfit/palette/prop. Nia/NIA1: round face, amber eyes, black bob+red clip, #0E7C7B hoodie, #E3A008 shorts, brass key.
2) LOCK model/version/ratio/base-seed; vary+log shot-seed. Reference strength .70-.85 or LoRA 20-30 crops; anchors verbatim. Vary action/place/camera/emotion only; chain last-frame>next, re-anchor master each shot/scene.
3) SHOT [trigger+anchors][action][emotion][dialogue][place][camera size/angle/move][fixed style/light]; neg redesign/extra fingers; 1 action/3-5s. Ex NIA1 waves/joy/"Hi!"/market/medium-pan.
4) VOICE own/licensed: 1 TTS/clone; lock ID/pitch/speed/accent, music separate. Lines pre-animation, one mic/room; lip-sync to audio, never re-voice.
5) QC contact-sheet vs master: reject thumbnail mismatch face/hair/outfit/palette/prop. Face raise strength/inpaint; outfit/hands inpaint/regen; lip-sync re-offset; voice re-render locked, -14 LUFS."""

def main():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.abspath(os.sep)
    out_dir = os.path.join(base, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
