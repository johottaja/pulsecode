import json
from itertools import count


def make():
    print("Making pulse...")

    token_counter = count(20000)

    tags = [
        "a", "abbr", "address", "area", "article", "aside", "audio",
        "b", "base", "bdi", "bdo", "blockquote", "body", "br", "button",
        "canvas", "caption", "cite", "code", "col", "colgroup",
        "data", "datalist", "dd", "del", "details", "dfn", "dialog", "div", "dl", "dt",
        "em", "embed",
        "fieldset", "figcaption", "figure", "footer", "form",
        "h1", "h2", "h3", "h4", "h5", "h6", "head", "header", "hgroup", "hr", "html",
        "i", "iframe", "img", "input", "ins",
        "kbd",
        "label", "legend", "li", "link",
        "main", "map", "mark", "menu", "meta", "meter",
        "nav", "noscript",
        "object", "ol", "optgroup", "option", "output",
        "p", "param", "picture", "pre", "progress",
        "q",
        "rp", "rt", "ruby",
        "s", "samp", "script", "section", "select", "small", "source", "span", "strong", "style", "sub", "summary", "sup",
        "table", "tbody", "td", "template", "textarea", "tfoot", "th", "thead", "time", "title", "tr", "track",
        "u", "ul",
        "var", "video",
        "wbr",
    ]

    palette_colors = [
        "slate", "gray", "zinc", "neutral", "stone",
        "red", "orange", "amber", "yellow", "lime",
        "green", "emerald", "teal", "cyan", "sky",
        "blue", "indigo", "violet", "purple", "fuchsia",
        "pink", "rose",
    ]
    color_steps = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]

    display_classes = ["block", "inline-block", "inline", "hidden", "contents"]
    layout_classes = [
        "container", "flex", "inline-flex", "grid", "inline-grid",
        "table", "flow-root", "flex-row", "flex-col", "flex-wrap",
        "items-start", "items-center", "items-end", "items-stretch", "items-baseline",
        "justify-start", "justify-center", "justify-end", "justify-between", "justify-around", "justify-evenly",
        "content-start", "content-center", "content-end", "content-between", "content-around", "content-evenly",
        "self-auto", "self-start", "self-center", "self-end", "self-stretch",
    ]
    positioning_classes = [
        "static", "fixed", "absolute", "relative", "sticky",
        "top-0", "right-0", "bottom-0", "left-0", "inset-0",
        "z-0", "z-10", "z-20", "z-30", "z-40", "z-50",
    ]

    spacing_scale = [
        "0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "4", "5", "6", "7", "8", "9", "10",
        "11", "12", "14", "16", "20", "24", "28", "32", "36", "40", "44", "48", "52", "56",
        "60", "64", "72", "80", "96",
    ]
    spacing_classes = (
        [f"m-{s}" for s in spacing_scale]
        + [f"mx-{s}" for s in spacing_scale]
        + [f"my-{s}" for s in spacing_scale]
        + [f"mt-{s}" for s in spacing_scale]
        + [f"mr-{s}" for s in spacing_scale]
        + [f"mb-{s}" for s in spacing_scale]
        + [f"ml-{s}" for s in spacing_scale]
        + [f"p-{s}" for s in spacing_scale]
        + [f"px-{s}" for s in spacing_scale]
        + [f"py-{s}" for s in spacing_scale]
        + [f"pt-{s}" for s in spacing_scale]
        + [f"pr-{s}" for s in spacing_scale]
        + [f"pb-{s}" for s in spacing_scale]
        + [f"pl-{s}" for s in spacing_scale]
        + [f"gap-{s}" for s in spacing_scale]
        + [f"gap-x-{s}" for s in spacing_scale]
        + [f"gap-y-{s}" for s in spacing_scale]
        + [f"space-x-{s}" for s in spacing_scale]
        + [f"space-y-{s}" for s in spacing_scale]
    )

    width_height_classes = [
        "w-auto", "w-px", "w-full", "w-screen", "w-min", "w-max", "w-fit",
        "h-auto", "h-px", "h-full", "h-screen", "h-min", "h-max", "h-fit",
        "min-w-0", "min-w-full", "min-h-0", "min-h-full", "min-h-screen",
        "max-w-none", "max-w-xs", "max-w-sm", "max-w-md", "max-w-lg", "max-w-xl", "max-w-2xl", "max-w-3xl", "max-w-4xl", "max-w-5xl", "max-w-6xl", "max-w-7xl", "max-w-full", "max-w-prose",
    ] + [f"w-{s}" for s in spacing_scale] + [f"h-{s}" for s in spacing_scale]

    typography_classes = [
        "font-sans", "font-serif", "font-mono",
        "font-thin", "font-extralight", "font-light", "font-normal", "font-medium", "font-semibold", "font-bold", "font-extrabold", "font-black",
        "text-xs", "text-sm", "text-base", "text-lg", "text-xl", "text-2xl", "text-3xl", "text-4xl", "text-5xl", "text-6xl", "text-7xl", "text-8xl", "text-9xl",
        "text-left", "text-center", "text-right", "text-justify",
        "uppercase", "lowercase", "capitalize", "normal-case",
        "italic", "not-italic",
        "underline", "line-through", "no-underline",
        "tracking-tighter", "tracking-tight", "tracking-normal", "tracking-wide", "tracking-wider", "tracking-widest",
        "leading-none", "leading-tight", "leading-snug", "leading-normal", "leading-relaxed", "leading-loose",
        "truncate", "text-ellipsis", "text-clip",
    ]

    border_radius_shadow_classes = [
        "border", "border-0", "border-2", "border-4", "border-8",
        "rounded-none", "rounded-sm", "rounded", "rounded-md", "rounded-lg", "rounded-xl", "rounded-2xl", "rounded-3xl", "rounded-full",
        "shadow-sm", "shadow", "shadow-md", "shadow-lg", "shadow-xl", "shadow-2xl", "shadow-inner", "shadow-none",
        "outline-none", "ring-0", "ring-1", "ring-2", "ring-4", "ring-8",
    ]

    background_effects_classes = [
        "bg-transparent", "bg-current", "bg-black", "bg-white",
        "bg-cover", "bg-contain", "bg-auto",
        "bg-center", "bg-top", "bg-right", "bg-bottom", "bg-left",
        "bg-no-repeat", "bg-repeat", "bg-repeat-x", "bg-repeat-y", "bg-repeat-round", "bg-repeat-space",
        "opacity-0", "opacity-5", "opacity-10", "opacity-20", "opacity-25", "opacity-30", "opacity-40", "opacity-50", "opacity-60", "opacity-70", "opacity-75", "opacity-80", "opacity-90", "opacity-95", "opacity-100",
        "mix-blend-normal", "mix-blend-multiply", "mix-blend-screen", "mix-blend-overlay", "mix-blend-darken", "mix-blend-lighten",
        "backdrop-blur-none", "backdrop-blur-sm", "backdrop-blur", "backdrop-blur-md", "backdrop-blur-lg", "backdrop-blur-xl", "backdrop-blur-2xl", "backdrop-blur-3xl",
    ]

    interaction_transition_classes = [
        "cursor-auto", "cursor-default", "cursor-pointer", "cursor-wait", "cursor-text", "cursor-move", "cursor-not-allowed",
        "select-none", "select-text", "select-all", "select-auto",
        "pointer-events-none", "pointer-events-auto",
        "overflow-auto", "overflow-hidden", "overflow-visible", "overflow-scroll",
        "overflow-x-auto", "overflow-x-hidden", "overflow-y-auto", "overflow-y-hidden",
        "transition-none", "transition-all", "transition", "transition-colors", "transition-opacity", "transition-shadow", "transition-transform",
        "duration-75", "duration-100", "duration-150", "duration-200", "duration-300", "duration-500", "duration-700", "duration-1000",
        "ease-linear", "ease-in", "ease-out", "ease-in-out",
        "delay-75", "delay-100", "delay-150", "delay-200", "delay-300", "delay-500", "delay-700", "delay-1000",
        "transform", "transform-gpu", "transform-none",
        "scale-0", "scale-50", "scale-75", "scale-90", "scale-95", "scale-100", "scale-105", "scale-110", "scale-125", "scale-150",
        "rotate-0", "rotate-1", "rotate-2", "rotate-3", "rotate-6", "rotate-12", "rotate-45", "rotate-90", "rotate-180",
    ]

    bg_classes = [f"bg-{color}-{step}" for color in palette_colors for step in color_steps]
    text_color_classes = [f"text-{color}-{step}" for color in palette_colors for step in color_steps]
    border_color_classes = [f"border-{color}-{step}" for color in palette_colors for step in color_steps]
    ring_color_classes = [f"ring-{color}-{step}" for color in palette_colors for step in color_steps]
    divide_color_classes = [f"divide-{color}-{step}" for color in palette_colors for step in color_steps]
    from_color_classes = [f"from-{color}-{step}" for color in palette_colors for step in color_steps]
    via_color_classes = [f"via-{color}-{step}" for color in palette_colors for step in color_steps]
    to_color_classes = [f"to-{color}-{step}" for color in palette_colors for step in color_steps]

    gradients = [
        "bg-gradient-to-t", "bg-gradient-to-tr", "bg-gradient-to-r", "bg-gradient-to-br",
        "bg-gradient-to-b", "bg-gradient-to-bl", "bg-gradient-to-l", "bg-gradient-to-tl",
    ]

    state_prefixes = ["hover", "focus", "active", "disabled", "visited", "checked", "first", "last", "odd", "even", "required", "invalid"]
    state_base = [
        "underline", "opacity-75", "opacity-100", "scale-95", "scale-100", "shadow", "shadow-lg",
        "ring-2", "ring-4", "border", "border-2",
    ]
    state_classes = [f"{state}:{cls}" for state in state_prefixes for cls in state_base]

    responsive_prefixes = ["sm", "md", "lg", "xl", "2xl"]
    responsive_base = [
        "block", "hidden", "flex", "grid", "flex-row", "flex-col",
        "p-2", "p-4", "p-6", "m-2", "m-4", "m-6",
        "text-sm", "text-base", "text-lg", "text-xl",
        "w-full", "max-w-md", "max-w-xl", "max-w-3xl",
    ]
    responsive_classes = [f"{prefix}:{cls}" for prefix in responsive_prefixes for cls in responsive_base]

    all_classes = (
        display_classes
        + layout_classes
        + positioning_classes
        + spacing_classes
        + width_height_classes
        + typography_classes
        + border_radius_shadow_classes
        + background_effects_classes
        + interaction_transition_classes
        + gradients
        + bg_classes
        + text_color_classes
        + border_color_classes
        + ring_color_classes
        + divide_color_classes
        + from_color_classes
        + via_color_classes
        + to_color_classes
        + state_classes
        + responsive_classes
    )
    all_classes = list(dict.fromkeys(all_classes))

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
