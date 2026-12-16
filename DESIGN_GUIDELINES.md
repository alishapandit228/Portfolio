# Alisha Pandit · Design system

## Identity

Alisha Pandit is the portfolio identity throughout the hero, navigation, footer and sharing metadata. The custom AP monogram replaces the cloud identity icon in every branding placement and the favicon. The tagline remains “Soft aesthetics. Strong architecture.” The existing photograph, original project facts, résumé and optional interactive desk/atlas are preserved.

The reference repository was reviewed for hierarchy, editorial composition, project exploration and interaction patterns. Its markup, styles and assets were not copied into this implementation. The portrait orbit, custom technical sketches, violet/cyan palette and shared Jinja case-study components form this portfolio’s own design.

## Visual language

Dark is the default: charcoal `#111218`, surface `#191b24`, lavender `#c0adff`, cyan `#90d8dc`. The light palette uses `#f5f4f9`, `#242238` and violet `#6d4bad`. Inter supports readable UI copy; Cormorant Garamond adds restrained italic accents. Fonts are built by the existing Vite pipeline with system fallbacks.

Glass is concentrated in the fixed header and portrait caption. Most cards use opaque or near-opaque surfaces instead of expensive page-wide backdrop filters. Project illustrations are labelled architecture sketches, not fabricated screenshots or live metrics. The role list describes interests, not employment history.

## Interaction and accessibility

- All content is visible without waiting for scroll animations. IntersectionObserver adds a short entrance only after an element enters the viewport.
- Reduced-motion preferences disable decorative animation, role rotation, custom cursor and smooth scrolling. A pause control freezes decorative motion, including the optional animated atlas. Background movement pauses when the document is hidden.
- The mobile menu supports Escape, outside dismissal and inert hidden links. Desktop navigation retains normal links.
- Native modal dialogs trap focus, close with Escape and restore their trigger. The same Jinja case-study content supports standalone routes and no-JavaScript links.
- The single violet dot cursor moves into the top-layer dialog when needed; touch, reduced-motion and embedded PDF viewing retain native behavior.
- Use visible focus rings, semantic headings, descriptive labels, real link targets and sufficient text contrast. Key palette text combinations exceed 4.5:1 in both themes.
- Header and portrait glass fall back to solid surfaces with reduced-transparency preferences. Orbit artwork is clipped within the hero rather than hiding page overflow.

## Content and constraints

Avoid invented metrics, employment dates, demos or production claims. Keep Arogya source unlinked. Use the cached backend for GitHub statistics; unavailable calendars or requests must show an honest state with a profile link. Render the contact form only when backend delivery is configured; otherwise use a deliberate email panel. Hide unpublished blog promotion.

The optional command palette was omitted to keep the navigation focused. Existing FastAPI routes, admin/authentication, contact handler, privacy, résumé generator and deployment mechanisms stay intact.
