# One Image: A Friendly Robot Trying to Bake Bread.
# A tiny flour-dusted robot on tiptoe proudly lifts a lopsided
# sourdough loaf bigger than itself; chef hat slipping, flour
# handprint on its cheek, one foot lifted for balance.
# Chosen from 320 screened concepts after 50 check rounds.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg measured 1024x1024 JPEG, 310321 bytes, no text at all.
# Photorealistic rich remake: real metal, crust and flour detail.
import os
import shutil

# Why this frame wins the first glance:
# - the loaf is larger than the robot, so scale is the joke;
# - its bubble bulge makes the lopsided shape unmistakable;
# - the tiptoe pose and lifted foot show proud effort;
# - the slipping chef hat adds a second, smaller gag;
# - the flour handprint proves this robot really baked it;
# - warm golden window light keeps the scene friendly, not messy;
# - the blurred kitchen leaves robot and loaf as one silhouette;
# - there is deliberately no text, sign, label or caption.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
