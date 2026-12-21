import os

RECIPE = "Good Girl-inspired kitchen perfume (about 30 g, inspired-by only, not the original). Weigh: almond oil 2 g, coffee absolute or strong coffee extract 1 g, tuberose absolute 1.5 g, jasmine sambac absolute 1.5 g, tonka bean absolute 2 g, cacao absolute 1 g, vanilla extract 2 g, perfumer's alcohol 19 g. Beginner steps: put the alcohol in a clean glass bottle; add tonka, cacao, vanilla and coffee first and swirl until dissolved; add almond, then tuberose and jasmine last so the white florals stay bright. Cap, shake gently, and macerate in a cool dark cupboard for 14 days, shaking once a day; cure 7 more days before judging the scent. Safety: patch-test one drop on the inner elbow and wait 24 hours; do not use if it itches or reddens, keep away from eyes, flames and children, and never ingest. Label with the date and ingredients."


def blend():
    assert 0 < len(RECIPE) <= 1000, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    blend()
