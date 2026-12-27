"""50 new Codex pictures for the 5 trial versions: same ideas as assets/codex, other people, places, angles and light. python3 versions/work/gen.py [v1 v2 ...] [name ...]   skips what exists
v1 v3 v5 = landscape 3:2 (picture on top), v2 v4 = portrait 2:3 (picture beside him)"""
import sys, os, subprocess, glob, shutil, time
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.abspath("versions/assets"); LAND = {"v1", "v3", "v5"}
ST = ("Photorealistic candid photograph, real skin texture, {asp}. Invented ordinary Indian adults only, nobody famous, no resemblance to any real person. Deadpan humour but respectful, no blood. "
      "FRAMING, very important: every person's whole head and hair, both arms, elbows and hands, and every important object, sit completely inside the picture with clear empty space of at least 10 percent on every side; nobody is cut off by the left, right or top edge. "
      "Absolutely no words, letters, numbers, captions, logos, brand marks or watermark anywhere (screens, dials, bottles, posters and clocks carry no writing).")
P = {
"v1": dict(
 die="a large framed portrait of a smiling overweight man in his early 50s with a moustache and glasses, standing on a carved wooden sideboard, thick white and red rose garland around the frame, two brass oil lamps, cool morning window light, seen slightly from the side",
 conf="man about 26, clearly adult, slim with thin arms, curly hair, clean shaven, oversized faded maroon vest|he stands near the dumbbell rack of a bright modern gym with a blue wall, shoulders slumped, holding his own elbow, looking down, two muscular men training happily behind him|he sits slumped on a wooden bench on a sunny balcony beside a row of completely dried out potted plants, as droopy as they are",
 sugar="an overweight woman about 45 in a blue salwar kameez on a living room sofa, staring in shock at a small glucose meter in her raised hand, an open box of laddoos on the coffee table in front of her, warm evening lamp light",
 pressure="an overweight man about 50, bald with a grey beard, on a chair in a small green-walled clinic, a blood pressure cuff on his arm, puffed cheeks and wide worried eyes, a woman doctor beside him squeezing the bulb and looking at the round dial in alarm",
 skinnyfat="a shirtless adult man about 35 in track pants with thin arms, narrow shoulders and a soft round pot belly, standing sideways in front of a bathroom mirror, pinching his belly with a disappointed face, white tiles, bright light, full figure from head to knees",
 sleep="an overweight man about 48 with grey hair sitting up against the headboard of his bed at night, wide awake with dark circles, hugging a pillow, his wife sleeping peacefully beside him, warm orange street light through the curtain",
 brain="an overweight man about 38 with a beard standing at his front door, patting his pockets with a totally blank confused face, his keys clearly hanging from his own shirt collar, bright daytime hallway",
 bones="an overweight woman about 65 with grey hair in a bun and a cotton sari sitting on a hospital bed with one forearm in a white plaster cast, sad face, a young male doctor beside her holding up a glowing X-ray of a broken forearm bone",
 fall="an overweight man about 70 in a white vest and checked lungi sitting on the bathroom corridor floor after slipping, one hand on his lower back, pained face, one rubber slipper lying apart, his adult son kneeling to help him"),
"v2": dict(
 die="a tall ornate gold framed portrait of a cheerful overweight man in his 40s with curly hair in a formal jacket, hanging on a pale blue wall with a long jasmine and marigold garland, incense smoke rising from a small shelf below it, soft side light, straight-on view",
 conf="man about 30, clearly adult, slim with thin arms, side parted hair, glasses, thin moustache, oversized mustard t-shirt|he stands alone in the corner of an old red-walled gym hugging a small water bottle to his chest, eyes down, a huge muscular man lifting a barbell behind him|he sits hunched on the edge of a bed in a grey rainy room, next to a tall completely withered brown sunflower in a pot, bending exactly like it",
 sugar="an overweight man about 55 with grey hair standing in his kitchen, holding a small glucose meter up at arm's length and gasping at it, a big bowl of rasgullas in his other hand, daylight from a window",
 pressure="an overweight man about 38 with thick curly hair sitting on a pharmacy stool, an electronic blood pressure cuff around his upper arm, his face red and sweating, while a male pharmacist next to him covers his own mouth in surprise, bright white light",
 skinnyfat="a shirtless adult man about 40 with glasses in shorts, thin arms and legs, flat chest and a round pot belly, standing sideways on a bathroom scale and looking down past his belly in disbelief, pale green room, full body from head to feet",
 sleep="an overweight man about 35 with a beard lying on his back in bed seen from directly above, wide open tired eyes, arms on top of the blanket, a dark ceiling fan shadow across the sheet, cold blue moonlight, whole upper body in view",
 brain="an overweight woman about 50 in a yellow kurti standing in her living room, searching around with a puzzled blank face, her glasses clearly pushed up on top of her own head, one hand on her cheek, warm daylight",
 bones="an overweight man about 58 with a moustache in a wheelchair in a hospital corridor, his forearm in a blue plaster cast and sling, gloomy face, a woman doctor standing behind him holding up a glowing X-ray of a broken forearm bone",
 fall="an overweight woman about 70 in a purple sari sitting on the bottom steps of a home staircase after slipping, holding her knee with a pained face, a walking stick on the floor, her husband bending down offering his hand"),
"v3": dict(
 die="a round framed portrait of a laughing overweight man about 60 with white hair, on a small home prayer table with a heavy yellow marigold garland, a tray of flowers and a row of small lit clay lamps, dark room, warm candle light, low angle",
 conf="man about 24, clearly adult, slim with thin arms, buzz cut, light stubble, oversized faded green tank top|he sits on a gym bench under neon purple light with his hands tucked between his knees, looking at the floor, two broad muscular men laughing together behind him|he stands slumped in a dry garden at golden hour beside a bare, dead, bent little tree, his posture the same as the tree",
 sugar="an overweight man about 32 with a short beard and office shirt at his desk, looking horrified at a small glucose meter in his hand, a half eaten chocolate cake and a soft drink glass in front of him, late evening desk lamp",
 pressure="an overweight woman about 55 in a pink kurta at home on a sofa, a blood pressure cuff on her arm, hand on her forehead, very worried, a male home nurse in blue scrubs kneeling next to her and frowning at the round dial, afternoon sun",
 skinnyfat="an adult man about 28 with long hair tied back, wearing a tight plain white t-shirt and jeans, thin arms, narrow shoulders and a soft round pot belly pushing out the t-shirt, standing sideways at an open wardrobe, both hands on his belly, looking down at it with a disappointed face, warm bedroom light, full figure from head to knees",
 sleep="an overweight woman about 42 in bed at night lying on her side with wide open exhausted eyes, both hands under her cheek, a round analog clock without numerals on the bedside table, dim red night lamp",
 brain="an overweight man about 60 with a grey moustache in a supermarket aisle, scratching his head and staring blankly ahead, an empty shopping basket in his other hand, bright white store light, plain unlabelled boxes on the shelves",
 bones="an overweight man about 50 with a bald head at an orthopaedic clinic desk, one arm in a white cast resting on the desk, looking miserable, an older grey-haired doctor beside him pointing at a glowing X-ray of a broken arm bone on a light box",
 fall="an overweight man about 75 with a white beard and sweater who has slipped in a park and is sitting on the path among autumn leaves, one hand on his hip, pained face, his walking stick beside him, his teenage grandson, clearly about 19, helping him up"),
"v4": dict(
 die="a black framed portrait of a proud overweight man about 45 with a thick beard in a white kurta, hanging on a red brick wall, orange and white flower garland draped around it, one tall brass lamp burning below, dusk light, seen slightly from below",
 conf="man about 28, clearly adult, slim with thin arms, wavy medium hair, small goatee, oversized faded blue sleeveless shirt|he stands in front of a big gym mirror with his arms crossed over his chest, avoiding his own reflection, a very muscular man flexing next to him|he sits on the floor against a white wall, knees up, beside a completely dried out money plant hanging down from its stand, face as lifeless as the plant",
 sugar="an overweight man about 48 with glasses and a moustache at a street side tea stall table, looking at a small glucose meter in his hand with his mouth wide open, a plate full of jalebis in front of him, bright noon light",
 pressure="an overweight man about 60 with white hair lying half upright in the centre of a hospital bed seen from the foot end, both his arms and hands well inside the picture with wide empty space left and right, blood pressure cuff on his arm, eyes popping with worry, a nurse in white standing beside him looking shocked at the round dial in her hand, cool daylight",
 skinnyfat="a shirtless adult man about 45 with a moustache, wrapped in a towel at the waist, thin arms and shoulders and a round pot belly, standing sideways and measuring his belly with a plain yellow tape without markings, sad face, blue tiled room, head to knees",
 sleep="an overweight man about 55 with a moustache sitting on the edge of his bed at night, feet on the floor, both hands on his tired face with wide open eyes, messy bed behind him, pale moonlight from a window",
 brain="an overweight man about 30 in a hoodie standing in the middle of his kitchen holding a frying pan in one hand and a shoe in the other, looking from one to the other with a blank confused face, morning light",
 bones="an overweight woman about 55 with short hair in a clinic, one arm in a white cast and sling, crying face, a tall male doctor next to her holding up a big glowing X-ray of a broken arm bone with both hands, teal wall",
 fall="an overweight man about 68, bald, in a blue tracksuit sitting on the kitchen floor after slipping on a puddle, one hand on his back and the other on the floor, pained face, his wife in a green sari hurrying to hold his shoulders"),
"v5": dict(
 die="a silver framed portrait of a friendly overweight man about 38 with glasses and a double chin, on a white table covered with rose petals, big pink and white flower garland around the frame, many small candles, bright airy room, gentle daylight, straight-on",
 conf="man about 32, clearly adult, slim with thin arms, short beard, receding hair, oversized faded orange vest|he stands beside an outdoor street gym on a beach promenade, hiding his thin arms behind his back, eyes down, two muscular men doing pull ups behind him|he sits sunk deep in an old armchair by a window next to a fully dried out brown bonsai on a table, head hanging to the same side as the bonsai",
 sugar="an overweight woman about 35 in office clothes at a party table, looking in panic at a small glucose meter in her hand, a big cream birthday cake with one slice missing in front of her, colourful festive lights behind",
 pressure="an overweight man about 42 with a goatee on a train platform health camp chair, blood pressure cuff on his upper arm, holding his chest and looking nervous, a young woman doctor beside him staring at the round dial with raised eyebrows, morning sun",
 skinnyfat="a shirtless adult man about 30, clean shaven with spiky hair, in swimming shorts next to a pool, thin arms and legs, narrow shoulders and a round pot belly, standing sideways looking down at his belly with a disappointed face, bright sun, head to knees",
 sleep="an overweight man about 60, bald, lying on a living room sofa at night under a thin blanket, one arm behind his head, wide awake staring up with tired red eyes, cold flickering television light on his face, television not visible",
 brain="an overweight man about 52 with glasses standing in a parking lot full of cars, turning his palms up with a blank lost face, clearly having forgotten where he parked, car key in one hand, overcast daylight, no readable plates",
 bones="an overweight man about 68 in a brown sweater sitting on an examination table, his wrist and forearm in a white cast, worried face, a woman doctor with grey hair beside him holding a glowing X-ray of a broken wrist bone up to the window light",
 fall="an overweight woman about 66 in a floral nightdress sitting on the living room carpet after tripping, one hand on her hip, pained embarrassed face, a crumpled rug edge beside her, her adult daughter crouching to support her arm"),
}
def one(j):
    v, n = j; d = f"{ROOT}/{v}"; os.makedirs(d, exist_ok=True); names = ["conf1", "conf2"] if n == "conf" else [n]
    if all(os.path.exists(f"{d}/{x}.png") for x in names): return f"{v} {n} there"
    asp = "landscape 3:2 picture (1536x1024)" if v in LAND else "portrait 2:3 picture (1024x1536)"; st = ST.format(asp=asp); w = f"/tmp/cxv/{v}_{n}"; os.makedirs(w, exist_ok=True)
    if n == "conf":
        who, a, b = P[v][n].split("|"); q = f"Use your image generation tool twice. Both pictures show the SAME invented {who} (skinny, not ill). Picture 1, save as conf1.png: {a}. Picture 2, save as conf2.png (use picture 1 as reference for his face and clothes): {b}. {st} Save both in this folder."
    else: q = f"Generate an image with your image generation tool: {P[v][n]}. {st} Save it in this folder as {n}.png."
    t = time.time(); subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "workspace-write", q + " Do it once, then stop."], cwd=w, stdin=subprocess.DEVNULL, stdout=open(f"{w}/log.txt", "w"), stderr=subprocess.STDOUT, timeout=900)
    ok = [x for x in names if os.path.exists(f"{w}/{x}.png")]; [shutil.copy(f"{w}/{x}.png", f"{d}/{x}.png") for x in ok]
    return f"{v} {n} {'ok' if len(ok) == len(names) else 'FAILED ' + open(f'{w}/log.txt').read()[-250:]} {time.time() - t:.0f}s"
if __name__ == "__main__":
    A = sys.argv[1:]; V = [a for a in A if a in P] or list(P); K = [a for a in A if a not in P]
    J = [(v, n) for n in (K or ["die", "conf", "sugar", "pressure", "skinnyfat", "sleep", "brain", "bones", "fall"]) for v in V]
    with ThreadPoolExecutor(5) as e:
        for r in e.map(one, J): print(r, flush=True)
