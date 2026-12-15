import os

ENTRY = """SAME FACE, ANY SCENE: paste LOCK verbatim;no paraphrase.
FACE: Ines Varga,34,long oval face,high cheekbones,close straight brows,deep-set hazel eyes one eye-width apart,straight narrow nose,mole left of mouth,full lower lip,cleft chin,centre-part black jaw bob,freckles,matte olive skin.
STYLE+LIGHT: Portra 400,fine grain,teal/rust/cream only,soft key camera-left 45°,warm 3200K fill,cool hair rim,gentle contrast;no HDR,beauty filter,cartoon.
TEMPLATE: [LOCK]+[SCENE:___]+[POSE:relaxed,gaze to lens]+[WARDROBE:rust knit]+[CAMERA:85mm,eye-level,waist-up]. Slots only;fixed seed/ref. Negative:different woman,changed eyes/hair,extra mole,plastic skin.
3 SCENES,same LOCK: 1 dawn bakery,tray;2 rainy tram stop,umbrella down;3 library ladder,reaching for book. Face,bob,mole,palette,key identical.
CHECK pass/fail: mole side? eyes/brows/cleft? bob/part? key left,warm fill,cool rim? palette teal/rust/cream only? hands 5 fingers,no waxy skin? Fail:regenerate,never edit LOCK. New face:swap FACE only."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
