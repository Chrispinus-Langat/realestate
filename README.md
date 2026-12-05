# Aurelia House — Complete Demo Website Package

This is the complete extracted project structure for the fictional Aurelia House luxury property website.

## Files and folders

- `index.html` — complete single-file website with inline CSS and JavaScript.
- `images/` — local SVG fallbacks and media replacement notes.
- `videos/` — video folder with the required MP4 filenames and format guidance.
- `media-manifest.md` — maps every website media role to its production filename and current fallback.

## Run locally

Serve this folder from its root:

```bash
python3 -m http.server 3000
```

Then open `http://localhost:3000`.

## Important media note

The generated architectural images from the Manus preview are managed storage assets, not local repository files. The website references those preview assets first and automatically falls back to the local SVGs in `images/` if they are unavailable. For Vercel or another independent host, replace the managed URLs in `index.html` with local files or a production CDN URL.

Before launch, replace all fictional property, price, address, agent, licence, contact, neighbourhood, map, legal and JSON-LD values. Add the real MP4 files under `videos/` when available.

The package now includes locally attached architectural reference images in `images/`. See `images/image-sources.md` for the licensing warning and mapping. These are demo references, not proof of the actual Aurelia House property.

The walkthrough now maps and displays a local image for every room: living room, kitchen, primary bedroom, bathroom, home office, terrace/pool and garage.

The room journey is presented as a vertical full-screen sequence rather than a compact grid. Each room image fills a large viewport-height panel and the next room appears as the visitor scrolls.

The room viewing section now uses a clean full-screen vertical tour. The blank Three.js stage is hidden from the visual flow; each mapped room image fills the viewport with a readable cinematic text overlay, and the next room appears naturally as the visitor scrolls.

The 3D walkthrough has been restored with a visible hallway, room portals, image planes, scrolling camera movement, door-opening transitions, lazy room textures, keyboard arrows and WebGL/reduced-motion fallback behavior.

The 3D camera now targets the actual door corridor instead of the empty space ahead of it, with brighter ambient and warm portal lighting so the hallway is visible on first render.
The walk-through is intentionally a single sticky container: scroll advances the camera inward and changes one room image inside that same frame. The old all-at-once room-card stack is hidden.
