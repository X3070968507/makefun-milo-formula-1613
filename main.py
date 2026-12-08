import os

ENTRY = """MILO FORMULA - paste verbatim every shot, change only [SCENE]:
[LOCK] Milo: small round orange tabby, cream muzzle/belly/paws, 3 forehead stripes, green eyes, pink nose, teal collar, brass bell, no clothes; same proportions, painterly 2D, soft ink outlines. Lantern: red paper, gold ribs, warm core. Night rain, indigo/teal palette, amber key light, wet reflections.
Template: '[LOCK] + [SCENE action/place] + [CAMERA lens/move] + negative: no redesign, extra limbs, text, style shift.'
Workflow: 1) Lock refs (front/side/expression/lantern) in Midjourney --cref --cw 100 --sref --sw 250 --ar 16:9; approve stills. 2) Animate approved frames image-to-video, 5s shots, low motion, fixed seed, extend from last frame. 3) Reject drift, upscale, one grade.
Sound: same rain bed, lantern hum, solo piano motif each scene, no dialogue.
Scenes: 1 rainy street, Milo under awning; 2 puddle close-up, reflection flickers; 3 alley, lantern swings; 4 bridge, rain eases; 5 doorway, lantern glow warms Milo, piano resolves."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
