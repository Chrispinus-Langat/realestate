# Aurelia House implementation plan

"
    "## Design

"
    "- **Design movement:** cinematic editorial real-estate direction with quiet brutalist structure and warm hospitality details.
"
    "- **Core principles:** immersive but legible; premium through restraint; every interaction reveals a property detail; maintain calm pacing across long-form scrolling.
"
    "- **Color philosophy:** near-black and bone create a gallery-like frame, while a single antique-gold accent signals navigation, light, and invitation.
"
    "- **Layout paradigm:** full-bleed cinematic chapters alternate with offset editorial grids, sticky room scenes, and compact information rails rather than repetitive centered cards.
"
    "- **Signature elements:** gold progress line, glass navigation surfaces, and room-level hotspots/labels.
"
    "- **Interaction philosophy:** motion should feel like moving through a home—slow reveals, smooth camera drift, and purposeful jumps from plan to room.
"
    "- **Animation:** gentle parallax and cross-fades; no motion is required for comprehension and reduced-motion users retain the full content.
"
    "- **Typography system:** Playfair Display for the architectural voice and DM Sans for navigation, labels, and practical detail.
"
    "- **Brand essence:** a private, cinematic preview for buyers who want to feel the house before arriving; composed, intimate, assured.
"
    "- **Brand voice:** “Step inside before you arrive.” and “See it in the right light.”
"
    "- **Wordmark:** letterspaced Aurelia House wordmark in the floating navigation pill.
"
    "- **Signature brand color:** antique gold `#C9A24B`.

"
    "## Implementation

"
    "A single responsive HTML document keeps the supplied interaction system intact while adding an editorial type system, stronger section transitions, local media, the dedicated neighbourhood film, responsive touch behavior, and a route manifest for the preview/runtime.
