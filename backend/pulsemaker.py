import json
from itertools import count


def make():
    print("Making pulse...")

    token_counter = count(20000)

    variable_colors = ["red", "green", "blue", "yellow", "purple", "orange", "pink", "brown", "gray", "neutral"]

    tags = ["div", "span", "p", "h1", "h2", "h3", "h4", "h5", "h6", "img", "a", "button", "input", "textarea", "select", "option", "form"]

    layout_classes = ["flex", "grid", "flex-col", "justify-center", "items-center"]
    bg_classes = [f"bg-{color}-{i}" for color in variable_colors for i in range(100, 1000, 100)]
    text_classes = [f"text-{color}-{i}" for color in variable_colors for i in range(100, 1000, 100)]
    border_classes = [f"border-{color}-{i}" for color in variable_colors for i in range(100, 1000, 100)]

    all_classes = layout_classes + bg_classes + text_classes + border_classes

    lookup = {
        "tags": [{"tag": tag, "token": next(token_counter)} for tag in tags],
        "classes": [{"class": cls, "token": next(token_counter)} for cls in all_classes],
    }

    output_path = "pulse_lookup.json"
    with open(output_path, "w") as f:
        json.dump(lookup, f, indent=2)

    print(f"Written {len(lookup['tags'])} tags and {len(lookup['classes'])} classes to {output_path}")


if __name__ == "__main__":
    make()
