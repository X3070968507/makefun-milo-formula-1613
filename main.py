import os

# Revised: trimmed under the 1000-char gate and added concrete settings
# (motion value, sound levels, camera language) the first draft lacked.
ENTRY = """MILO FORMULA - paste verbatim; change only [SCENE]:
[LOCK] Milo: round orange tabby, cream muzzle/belly/paws, 3 forehead stripes, green eyes, teal collar+brass bell, no clothes; fixed proportions, painterly 2D. Lantern: red paper, gold ribs, warm core. Indigo/teal night rain, amber key, wet reflections, slow push-ins.
Template: '[LOCK]+[SCENE]+[CAMERA]; negative: redesign, extra limbs, text, style shift.'
Workflow: 1) Midjourney stills, 4 refs (front/side/face/lantern): --cref --cw 100 --sref --sw 250 --ar 16:9; approve. 2) Runway/Kling image-to-video 5s, motion 3/10, fixed seed, extend last frame. 3) Reject drift; 1080p, one LUT.
Sound lock: rain -18dB, lantern hum 220Hz+soft bell, piano C-E-G motif/scene, no dialogue, duck music -6dB under hum.
Scenes: 1 rainy street wide, Milo under awning; 2 puddle close-up, reflection flickers; 3 alley follow, lantern swings; 4 bridge, rain eases, hum rises; 5 doorway, glow warms Milo, piano resolves, framing echoes 1."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
