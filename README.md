# Aurelia House

Cinematic luxury-property showcase for Aurelia House in Karen, Nairobi. The single-page experience preserves the supplied interactions: day/night mode, scroll walk-through, room hotspots, floor-plan navigation, gallery comparison, payment estimator, FAQ, and multi-step viewing request flow.

The generated architectural media is served from Manus public storage and referenced directly in `index.html`. Replace fictional listing and agent data in the `CONFIG` object before launch.

## Local media layout

Place `index.html` inside the `aurelia-house` root. Keep media in sibling folders: `aurelia-house/images/` for JPG/WEBP/SVG images and `aurelia-house/videos/` for MP4 files. The HTML uses relative paths such as `images/aurelia-exterior-day.jpg` and `videos/aurelia-hero-day.mp4`.
The generated hero video is included at `videos/aurelia-hero-day.mp4`; add any optional night or neighbourhood clips beside it using the filenames already referenced by `index.html`.
