import random
import json

def generate_ui_matrix(count=5000):
    # Core variables to ensure Pulse hex-mapping coverage
    components = [
        "Landing Page", "User Dashboard", "Settings Panel", "E-commerce Grid", 
        "Auth Modal", "Newsletter Signup", "Pricing Table", "Kanban Board", 
        "Chat Interface", "Profile Page", "Search Results", "Hero Section",
        "Feature Comparison", "Navigation Mega-menu", "Data Table"
    ]
    layouts = [
        "Centered Flexbox", "3-column CSS Grid", "Sticky Sidebar with Main Content", 
        "Bento Box Grid", "Split Screen (50/50)", "Multi-step Wizard", 
        "Masonry Layout", "Fixed Header with Scrollable Content"
    ]
    themes = [
        "Glassmorphism", "Dark mode", "High-contrast", "Light minimalist", 
        "Retro/Brutalist", "Soft Neumorphism", "Enterprise Professional", "Cyberpunk"
    ]
    colors = [
        "Red", "Orange", "Amber", "Yellow", "Lime", "Green", "Emerald", "Teal",
        "Cyan", "Sky", "Blue", "Indigo", "Violet", "Purple", "Fuchsia", "Pink",
        "Rose", "Slate", "Gray", "Zinc", "Neutral", "Stone", "Taupe", "Mauve",
        "Mist", "Olive", "Black", "White"
    ]
    densities = ["Compact (tight padding)", "Standard", "Spacious (airy)", "Information-dense"]
    radii = ["Sharp (rounded-none)", "Medium (rounded-md)", "Soft (rounded-2xl)", "Full (rounded-full)"]

    prompts = set()

    while len(prompts) < count:
        # Randomly sample from the matrix
        c = random.choice(components)
        l = random.choice(layouts)
        t = random.choice(themes)
        clr = random.choice(colors)
        d = random.choice(densities)
        r = random.choice(radii)

        # Construct the unique prompt
        prompt = (f"Build a {t} {c} using a {l} layout. "
                  f"Apply a {clr} color palette with {d} spacing and {r} corners. "
                  f"Output clean React + Tailwind JSX.")
        
        prompts.add(prompt)

    return list(prompts)

if __name__ == "__main__":
    from pathlib import Path
    unique_prompts = generate_ui_matrix(5000)
    out = Path(__file__).parent.parent / "data" / "pulse_prompts.json"
    with open(out, "w") as f:
        json.dump(unique_prompts, f, indent=2)

    print(f"Generated {len(unique_prompts)} unique instructions.")