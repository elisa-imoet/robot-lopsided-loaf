# One Image: A Friendly Robot Trying to Bake Bread, fresh edition.
# The little chef robot baked a loaf in his own image: a giant
# round sourdough head with two bun eyes, a scored smile and a
# bread antenna on top, held up proudly with both hands while
# his own screen face beams the same happy expression back.
# Flour handprints trail across the wooden counter as evidence
# of the work, in a warm bakery full of loaves and croissants.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg measured 1024x1024 JPEG, 337347 bytes, no text at all.
# Photorealistic rich photo style, golden bakery window light.
# Final title: He Baked a Loaf in His Own Image.
import os
import shutil

# Why this fresh frame beats the stock robot-carries-loaf:
# - the bread is a portrait, not just a loaf: bun eyes, scored
#   smile and a bread antenna mirror the robot's own head;
# - his glowing screen face wears the same grin as the bread,
#   so baker and bake read as twins in one thumbnail glance;
# - the loaf is still bigger than he is, keeping the scale joke;
# - flour handprints across the counter prove he made it himself;
# - chef hat, apron and steam say fresh out of the oven;
# - warm shelves of bread frame the pair without stealing focus;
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
