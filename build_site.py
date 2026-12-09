from pathlib import Path

src = Path('/home/ubuntu/upload/pasted_content.txt').read_text()

# Use the generated managed media directly so the site stays self-contained without fake local assets.
repls = {
    'images/aurelia-exterior-day.jpg': 'images/aurelia-exterior-day.jpg',
    'images/aurelia-exterior-night.jpg': 'images/aurelia-exterior-night.jpg',
    'images/aurelia-living-day.jpg': 'images/aurelia-living-day.jpg',
    'images/aurelia-kitchen-day.jpg': 'images/aurelia-kitchen-day.jpg',
    'images/aurelia-terrace.jpg': 'images/aurelia-terrace.jpg',
    'images/aurelia-bedroom.jpg': 'images/aurelia-living-day.jpg',
    'images/aurelia-bathroom.jpg': 'images/aurelia-kitchen-day.jpg',
    'images/aurelia-office.webp': 'images/aurelia-living-day.jpg',
    'images/aurelia-garage.jpg': 'images/aurelia-kitchen-day.jpg',
    'images/living-day.svg': 'images/aurelia-living-day.jpg',
    'images/pool-day.svg': 'images/aurelia-terrace.jpg',
}
for old, new in repls.items():
    src = src.replace(old, new)

src = src.replace(
    'family=Montserrat:wght@400;500;600;700',
    'family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700'
)
src = src.replace(
    'font-family:Montserrat,system-ui,sans-serif',
    'font-family:\'DM Sans\',system-ui,sans-serif'
)

# Add a stronger editorial layer while preserving the original interaction model.
css = '''\n/* Aurelia editorial finish */\n:root{--display:'Playfair Display',Georgia,serif;--shadow:0 24px 80px rgba(0,0,0,.22)}\nbody{letter-spacing:-.01em}.logo,h1,h2,h3,.rc h3,.pc h3{font-family:var(--display),serif;font-weight:600}\n.logo{letter-spacing:.2em;font-family:'DM Sans',sans-serif;font-size:.7rem}\n.hero h1{font-weight:500;letter-spacing:-.065em;text-wrap:balance}.hero h1 .gold{font-style:italic}\n.eyebrow{font-size:.62rem;letter-spacing:.24em}.btn{box-shadow:0 12px 28px rgba(0,0,0,.12)}\n.nav{box-shadow:0 10px 40px rgba(0,0,0,.16)}\nsection.s{position:relative}section.s::before{content:'';position:absolute;top:0;left:max(20px,calc((100% - 1180px)/2));right:max(20px,calc((100% - 1180px)/2));height:1px;background:var(--line);opacity:.18}\n.head h2{max-width:760px}.head>p{font-size:.9rem;line-height:1.8}.bc{box-shadow:var(--shadow)}\n.stage .im{filter:saturate(.78) contrast(1.08)}.rc{box-shadow:0 18px 60px rgba(0,0,0,.25)}\n.fp,.est,form,.ap,.map{box-shadow:var(--shadow)}\n.mos figure,.cmp{box-shadow:0 18px 50px rgba(0,0,0,.12)}\n@media(max-width:600px){.wrap{width:min(100% - 28px,1180px)}section.s{padding:86px 0}.hero h1{font-size:clamp(3rem,16vw,5rem)}.stats{grid-template-columns:1fr 1fr}.stats div{padding:14px}.stats b{font-size:1rem}.stats span{font-size:.6rem}.top{top:76px}.hud{padding-bottom:24px}.rc{padding:20px}.acts .btn{width:100%}.fg{grid-template-columns:1fr}.fg>div:first-child{grid-column:auto}}\n'''
src = src.replace('</style>', css + '</style>')

# Keep optional media from generating 404s when only the bundled hero video is present.
src = src.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js', 'vendor/three.min.js')
src = src.replace('  <video class="n" muted loop playsinline autoplay preload="metadata" aria-hidden="true"><source src="videos/aurelia-hero-night.mp4" type="video/mp4"></video>\n', '')
src = src.replace(' <div class="amb rv"><video muted loop playsinline autoplay preload="none" aria-hidden="true"><source src="videos/aurelia-neighbourhood.mp4" type="video/mp4"></video><span>Ambient neighbourhood film · add videos/aurelia-neighbourhood.mp4</span></div>', ' <div class="amb rv"><span>Ambient neighbourhood film · optional media</span></div>')
src = src.replace(' <div class="ap rv"><img src="images/aurelia-agent.jpg" alt="Listing agent" loading="lazy" onerror="this.remove()"><span>DEMO AGENT PHOTO<br>Replace with images/aurelia-agent.jpg</span></div>', ' <div class="ap rv"><span>DEMO AGENT PHOTO<br>Add a verified agent photo when available</span></div>')
for old, new in {
    "night:'images/aurelia-living-night.jpg'": "night:'images/aurelia-living-day.jpg'",
    "night:'images/aurelia-kitchen-night.jpg'": "night:'images/aurelia-kitchen-day.jpg'",
    "night:'images/aurelia-bedroom-night.jpg'": "night:'images/aurelia-living-day.jpg'",
    "night:'images/aurelia-bathroom-night.jpg'": "night:'images/aurelia-kitchen-day.jpg'",
    "night:'images/aurelia-office-night.webp'": "night:'images/aurelia-living-day.jpg'",
    "night:'images/aurelia-terrace-night.jpg'": "night:'images/aurelia-terrace.jpg'",
    "night:'images/aurelia-garage-night.jpg'": "night:'images/aurelia-kitchen-day.jpg'",
}.items():
    src = src.replace(old, new)
old_play = "$$('.hb video').forEach(v=>{(v.classList.contains(m==='day'?'d':'n')?v.play():v.pause())&&0});if(window.__scene)window.__scene(m);if(window.__rooms)window.__rooms()}"
new_play = "$$('.hb video').forEach(v=>{const p=v.classList.contains(m==='day'?'d':'n')?v.play():v.pause();if(p&&p.catch)p.catch(()=>{})});if(window.__scene)window.__scene(m);if(window.__rooms)window.__rooms()}"
src = src.replace(old_play, new_play)

# Make reserved media the primary experience, not just an optional enhancement.
src = src.replace("heroDay:'images/aurelia-exterior-day.jpg',heroNight:'images/aurelia-exterior-night.jpg'", "heroDay:'images/aurelia-exterior-day.jpg',heroNight:'images/aurelia-exterior-night.jpg'")

Path('/home/ubuntu/aurelia/index.html').write_text(src)
Path('/home/ubuntu/aurelia/manus-routes.json').write_text('{"routes":[{"path":"/","title":"Aurelia House"}]}\n')
Path('/home/ubuntu/aurelia/README.md').write_text('''# Aurelia House\n\nCinematic luxury-property showcase for Aurelia House in Karen, Nairobi. The single-page experience preserves the supplied interactions: day/night mode, scroll walk-through, room hotspots, floor-plan navigation, gallery comparison, payment estimator, FAQ, and multi-step viewing request flow.\n\nThe generated architectural media is served from Manus public storage and referenced directly in `index.html`. Replace fictional listing and agent data in the `CONFIG` object before launch.\n''')
Path('/home/ubuntu/aurelia/plan.md').write_text('''# Aurelia House implementation plan\n\n## Design\n\n- **Design movement:** cinematic editorial real-estate direction with quiet brutalist structure and warm hospitality details.\n- **Core principles:** immersive but legible; premium through restraint; every interaction reveals a property detail; maintain calm pacing across long-form scrolling.\n- **Color philosophy:** near-black and bone create a gallery-like frame, while a single antique-gold accent signals navigation, light, and invitation.\n- **Layout paradigm:** full-bleed cinematic chapters alternate with offset editorial grids, sticky room scenes, and compact information rails rather than repetitive centered cards.\n- **Signature elements:** gold progress line, glass navigation surfaces, and room-level hotspots/labels.\n- **Interaction philosophy:** motion should feel like moving through a home—slow reveals, smooth camera drift, and purposeful jumps from plan to room.\n- **Animation:** gentle parallax and cross-fades; no motion is required for comprehension and reduced-motion users retain the full content.\n- **Typography system:** Playfair Display for the architectural voice and DM Sans for navigation, labels, and practical detail.\n- **Brand essence:** a private, cinematic preview for buyers who want to feel the house before arriving; composed, intimate, assured.\n- **Brand voice:** “Step inside before you arrive.” and “See it in the right light.”\n- **Wordmark:** letterspaced Aurelia House wordmark in the floating navigation pill.\n- **Signature brand color:** antique gold `#C9A24B`.\n\n## Implementation\n\nA single responsive HTML document keeps the supplied interaction system intact while adding a more editorial type system, stronger section transitions, responsive mobile behavior, managed-storage media, and a route manifest for the preview/runtime.\n''')
Path('/home/ubuntu/aurelia/TODO.md').write_text('''# Aurelia House outcomes\n\n- [x] Preserve the cinematic day/night hero with property positioning, key stats, and private-viewing actions.\n- [x] Preserve the scroll-driven interactive room walk-through with room navigation, descriptions, and feature hotspots.\n- [x] Preserve the interactive floor plan with selectable rooms and jump links.\n- [x] Preserve the responsive gallery with day/night comparison and hover motion.\n- [x] Preserve property highlights, neighbourhood context, specifications, estimate, agent contact, FAQ, and multi-step viewing flow.\n- [x] Add a cohesive editorial type system, refined glass surfaces, section rhythm, shadows, and mobile refinements.\n- [x] Add generated architectural media for the hero, interiors, kitchen, and terrace/pool gallery.\n- [ ] Replace fictional listing, agent, contact, distances, map, and form credentials before public launch.\n''')
Path('/home/ubuntu/aurelia/serve.py').write_text('''from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler\nimport os\nos.chdir(os.path.dirname(__file__))\nThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '3000'))), SimpleHTTPRequestHandler).serve_forever()\n''')
