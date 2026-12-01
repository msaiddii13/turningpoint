# Design system and blueprints

## Direction
A trajectory turns upward at an exact point. Navy #092D49, teal #138D98, text teal #0E7580, gold #C6A354, white #FFFFFF, paper #F6F4EF, muted navy #526675. Gold decorative on paper; gold on navy. 8px baseline; 16/24/32/48/64/96 section rhythm. Display 48–78px, headings 30–44px, body 16–19px, labels 12–14px. Arabic 1.8 body leading. Desired IBM Plex Sans Arabic and Cairo, with local system Arabic font fallback; English Georgia italic emphasis and system sans. No font network build dependency. 12-column flexible grid, maximum width 1320px; mobile one column. Thin borders, square editorial panels, pill actions. Focus ring navy on light, gold on navy; native reduced motion. The provided brand orbit is cropped without redrawing. Decorative SVG trajectory and elliptical rings.

## Page blueprints
- Home (Creative Ideas Store, QF, INSEAD): editorial split hero and orbit artwork; statistics; audience doors; numbered services slider; five-step methodology; featured program slider; personal journey feature; founder monogram; knowledge teaser; closing CTA.
- About (Creative Ideas Store About, QF): manifesto and paragraphs; vision/mission split; values reveal grid; philosophy band; reasons list.
- Services (McKinsey, Qatar Skills): index and seven sectors; dedicated government alignment and national targets; consultation table; methodology; productivity diagnostic.
- Programs (Misk, Edraak, Qatar University, INSEAD): eight categories; searchable four-filter program catalog; calendar month/list views; details dialog; registration and bespoke request.
- Academy (CCL, QLC): ascending level buttons and detail pane; applied projects; placement questionnaire.
- Personal (Modarby profile pattern, FranklinCovey): journey; five packages; Life by Design; path quiz; 90-day IDP.
- Initiatives (Misk): featured lab; status-marked filterable initiative grid.
- Founder (consulting positioning): founder monogram, biography and evidence caveat; expertise; future books; expert inquiry.
- Partners: partnership categories, approved logo placeholders; sample case-study structure without claims.
- Knowledge (Al Jazeera, CIS Blog): editorial mock articles, filters, planned podcast, meetups and future library.
- Contact (CIS Contact): bilingual form, demo confirmation, location placeholder, unconfigured contact channels.

## UX laws
Jakob: familiar nav, filters and labeled fields. Hick: audience paths and filter controls. Fitts: large buttons. Miller: chunked steps. Von Restorff: gold-accent key actions. Serial position: primary actions first and closing CTA last. Doherty: synchronous local interaction; no artificial delay. Aesthetic-usability: consistent typography and spacing. Goal gradient: quiz progress. Peak-end: recommendation and plan. Gestalt: cards group metadata; related controls in one region.

## Anti-slop check
No invented testimonials, partner logos, prices or course schedules claimed as real. No gradient blobs, emoji icons, sparkle glyphs, glass effects, auto-rotation or parallax. Brand artwork retains its original gradients; all new motif graphics are lines. Distinct editorial, table, split and ladder sections. No stock founder. Native keyboard dialogs, focus styles and reduced motion. No external photography retrieved or claimed verified; graphic editorial placeholders used. Browser tests are recorded separately; no Lighthouse or formal WCAG certification claimed.

## Calculated contrast of representative text pairs

| Text | Background | Ratio | AA normal text |
|---|---|---:|---|
| #092D49 | #FFFFFF | 14.16:1 | Pass |
| #092D49 | #F6F4EF | 12.88:1 | Pass |
| #0E7580 | #FFFFFF | 5.42:1 | Pass |
| #0E7580 | #F6F4EF | 4.93:1 | Pass |
| #526675 | #FFFFFF | 5.97:1 | Pass |
| #526675 | #F6F4EF | 5.43:1 | Pass |
| #C6A354 | #092D49 | 5.91:1 | Pass |
| #E1C783 | #092D49 | 8.56:1 | Pass |
| #D3E0E5 | #092D49 | 10.49:1 | Pass |
| #435764 | #F1F2ED | 6.70:1 | Pass |
| #FFFFFF | #0E626D | 7.03:1 | Pass |
| #D6E0E5 | #08263E | 11.53:1 | Pass |

These are representative computed pairs, not an automated accessibility audit of every UI state. Gold on white is decorative only.
