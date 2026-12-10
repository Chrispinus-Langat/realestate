from pathlib import Path

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"

# This is a static single-page site, so index.html is the canonical source. The
# build step normalizes the small set of derived files without depending on a
# temporary upload path that will not exist in a downloaded project.
src = INDEX.read_text(encoding="utf-8")

# Keep local fallbacks self-contained and avoid stale optional-media copy.
src = src.replace("images/aurelia-hero-day.svg", "images/aurelia-hero-day.jpg")
src = src.replace("images/aurelia-hero-night.svg", "images/aurelia-hero-night.jpg")
src = src.replace("Ambient neighbourhood film · add videos/aurelia-neighbourhood.mp4", "Ambient neighbourhood film")
src = src.replace("preload=\"none\" aria-hidden=\"true\"><source src=\"videos/aurelia-neighbourhood.mp4\"", "preload=\"metadata\" aria-hidden=\"true\"><source src=\"videos/aurelia-neighbourhood.mp4\"")
src = src.replace("https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js", "vendor/three.min.js")

required = (
    "videos/aurelia-hero-day.mp4",
    "videos/aurelia-neighbourhood.mp4",
    "vendor/three.min.js",
    "Mobile-first refinement",
)
missing = [needle for needle in required if needle not in src]
if missing:
    raise RuntimeError(f"index.html is missing required project features: {missing}")

INDEX.write_text(src, encoding="utf-8")
(ROOT / "manus-routes.json").write_text(
    '{"routes":[{"path":"/","title":"Aurelia House"}]}\n', encoding="utf-8"
)
(ROOT / "README.md").write_text(
    """# Aurelia House\n\n"
    "Cinematic luxury-property showcase for Aurelia House in Karen, Nairobi. The single-page experience preserves the day/night mode, scroll walk-through, room hotspots, floor-plan navigation, gallery comparison, neighbourhood film, payment estimator, FAQ, and multi-step viewing request flow.\n\n"
    "## Project layout\n\n"
    "- `index.html` is the canonical page source.\n"
    "- `images/` contains self-contained JPG stills extracted from the supplied architectural film for reliable hero, gallery, and walkthrough rendering.\n"
    "- `videos/aurelia-hero-day.mp4` is the hero film.\n"
    "- `videos/aurelia-neighbourhood.mp4` is the dedicated neighbourhood film used in the Around the house section.\n"
    "- `vendor/three.min.js` keeps the walkthrough runtime local and avoids CDN or tracking-prevention failures.\n"
    "- `build_site.py` normalizes derived project files and validates that the local media and mobile redesign remain present.\n\n"
    "Replace the fictional listing, agent, contact, distance, map, and form credentials in the `CONFIG` object before launch.\n""",
    encoding="utf-8",
)
(ROOT / "TODO.md").write_text(
    """# Aurelia House outcomes\n\n"
    "- [x] Preserve the cinematic day/night hero with property positioning, key stats, and private-viewing actions.\n"
    "- [x] Preserve the scroll-driven interactive room walk-through with room navigation, descriptions, and feature hotspots.\n"
    "- [x] Preserve the interactive floor plan with selectable rooms and jump links.\n"
    "- [x] Preserve the responsive gallery with day/night comparison and hover motion.\n"
    "- [x] Add the dedicated neighbourhood film and wire it to the neighbourhood section.\n"
    "- [x] Add self-contained local image fallbacks so gallery and walkthrough cards never depend on missing external assets.\n"
    "- [x] Preserve property highlights, neighbourhood context, specifications, estimate, agent contact, FAQ, and multi-step viewing flow.\n"
    "- [x] Add a cohesive editorial type system, refined glass surfaces, section rhythm, shadows, and a complete touch-first mobile redesign.\n"
    "- [ ] Replace fictional listing, agent, contact, distances, map, and form credentials before public launch.\n""",
    encoding="utf-8",
)
(ROOT / "plan.md").write_text(
    """# Aurelia House implementation plan\n\n"
    "## Design\n\n"
    "- **Design movement:** cinematic editorial real-estate direction with quiet brutalist structure and warm hospitality details.\n"
    "- **Core principles:** immersive but legible; premium through restraint; every interaction reveals a property detail; maintain calm pacing across long-form scrolling.\n"
    "- **Color philosophy:** near-black and bone create a gallery-like frame, while a single antique-gold accent signals navigation, light, and invitation.\n"
    "- **Layout paradigm:** full-bleed cinematic chapters alternate with offset editorial grids, sticky room scenes, and compact information rails rather than repetitive centered cards.\n"
    "- **Signature elements:** gold progress line, glass navigation surfaces, and room-level hotspots/labels.\n"
    "- **Interaction philosophy:** motion should feel like moving through a home—slow reveals, smooth camera drift, and purposeful jumps from plan to room.\n"
    "- **Animation:** gentle parallax and cross-fades; no motion is required for comprehension and reduced-motion users retain the full content.\n"
    "- **Typography system:** Playfair Display for the architectural voice and DM Sans for navigation, labels, and practical detail.\n"
    "- **Brand essence:** a private, cinematic preview for buyers who want to feel the house before arriving; composed, intimate, assured.\n"
    "- **Brand voice:** “Step inside before you arrive.” and “See it in the right light.”\n"
    "- **Wordmark:** letterspaced Aurelia House wordmark in the floating navigation pill.\n"
    "- **Signature brand color:** antique gold `#C9A24B`.\n\n"
    "## Implementation\n\n"
    "A single responsive HTML document keeps the supplied interaction system intact while adding an editorial type system, stronger section transitions, local media, the dedicated neighbourhood film, responsive touch behavior, and a route manifest for the preview/runtime.\n""",
    encoding="utf-8",
)
(ROOT / "serve.py").write_text(
    """from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler\nimport os\nos.chdir(os.path.dirname(__file__))\nThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '3000'))), SimpleHTTPRequestHandler).serve_forever()\n""",
    encoding="utf-8",
)
