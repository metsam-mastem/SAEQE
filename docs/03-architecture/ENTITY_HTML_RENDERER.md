# SAEQE Entity HTML Renderer

**Status:** Implemented as a local, dependency-free rendering primitive; visual assets remain draft artwork.

## Purpose

Convert a validated entity presentation envelope into an accessible HTML fragment. This is the first concrete visual host for the envelope contract; it is not a full application shell or a canon approval.

## API

```python
from saeqe_memory.entity_renderer import render_entity_html

fragment = render_entity_html(envelope, reduced_motion=False)
```

The caller is responsible for serving the repository root (or rewriting the fixed asset paths through a trusted asset host) so the relative SVG paths resolve.

## Safety and accessibility

- The envelope is validated before rendering.
- Entity-to-asset paths are selected from a fixed internal allowlist; caller input never becomes a path.
- User-facing text is HTML-escaped and inserted as text, never interpreted as markup.
- The fragment uses a polite live region and descriptive image alternative text.
- Active presentation states may use the corresponding motion SVG; reduced-motion mode always selects the static icon.
- System fallback uses the neutral SAEQE mark.
- No audio is autoplayed or synthesized by this renderer.
- The artwork remains marked as draft pending owner canon approval.

## Limits

This function emits a fragment, not a complete page, browser component, sanitizer, animation controller, audio player, or production CDN integration. Browser/device rendering and assistive-technology review remain required before release.
