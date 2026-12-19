# Mobile Prototype Agent Guide

## Prototype Instructions

### Wedding prototype decisions

- Invitation management (19 December 2026): use the production admin panel at `https://admin.valentinaericcardo.world` as the single source of truth for households, envelope recipients, guests, NFC links and RSVP information. Leave the historical Google Sheet unchanged and do not reimport it or sync it with the panel unless explicitly requested. Preserve existing codes when editing invitations so programmed tags continue to work.

- Final paper invitation (19 December 2026): use the supplied photograph and IMG_3678.mp4 as the opening reference. Set the frayed sage bow slightly higher, with its tails framing the green wax so the monogram remains visible on the closed gatefold. Pull the right tail, let the other strand slip left, then lift the wax with the right panel before the left panel opens. The inside has triangular paper folds. Keep one tap to open and show “Tocca il fiocco” while closed.

- Envelope materials and hint (9 December 2026): use the same blush paper for both panels, upper corners and invitation margins. Set “Tocca il sigillo” in white at 23px with a subtle shadow. Pulse between 70% and full opacity while closed and disable blinking under reduced motion.

- Envelope timing (9 December 2026): pull the right tail first. As soon as it clears the knot, slide the left strand off the edge of the envelope before the panels turn.

- Scroll choreography (8 November 2026): progressively reveal the dotted program route following the scroll viewport, then introduce stops/copy/Polaroids with short easing, without blocking scroll or hiding accessible content. Add distinct visible-only watercolor motion for the dress, Patagonia lake and RSVP letter. Honor reduced motion with static, fully visible content.

- Closing section alignment (8 November 2026): center the surprise copy/contact/WhatsApp action and gift copy/Patagonia card/bank detail, with balanced headings and stationery spacing. Clip each watercolor atlas icon explicitly to its own source rectangle so wide SVG viewports cannot expose neighboring artwork, especially the RSVP envelope.

- Watercolor icon family (8 November 2026): coordinate church, venue, champagne, dress, Patagonia, RSVP envelope, map pin and WhatsApp with the wooden sign's soft watercolor palette, using transparent artwork. Keep small action arrows/check/copy controls crisp. Reduce the program-to-woodland gap by 77px (theme margin-top 24px, padding-top 12px).

- Sign layer refinement (8 November 2026): use independent transparent `woodland-sign-post.png` and `woodland-sign-board.png` layers. The post has continuous reconstructed grain behind the board; avoid polygon clipping and stretched texture patches, which leave visible seams during motion.

- Woodland sign entrance (8 November 2026): animate the original watercolor post falling first, followed 300ms later by the arrow board, with a small bounce and settling rotation. Trigger once 180px before the emblem enters the scroll viewport, preserve layout and show the complete static sign with reduced motion.

- Woodland section emblem (8 November 2026): remove the “Il nostro bosco incantato” eyebrow/divider. Replace the forest line icon with a centered transparent watercolor wooden V ♡ R sign adapted from the stationery, using `public/assets/wedding/woodland-sign-vr.png`.

- Entrance responsiveness (8 November 2026): start handwriting as soon as the seal opens, concurrently with the envelope fade. Unlock the invitation and scrolling during opening; never wait for handwriting or photo landing to permit interaction. This supersedes the earlier inert-until-reveal rule.

- Hero Polaroid entrance (8 November 2026): release the two original photo prints 380ms before handwriting finishes, staggered by 160ms. Animate an accelerating drop with a 13px rebound and 2px settling bounce, ending at the approved positions and rotations. Keep layout space reserved and show static photos immediately with reduced motion.

- Signature timing (8 November 2026): keep the fountain-pen entrance fast, approximately three seconds including pen lifts and fade, to avoid making guests wait.

- Signature entrance (8 November 2026): after the envelope reveal, a green-and-gold fountain pen traces the supplied Cherolina glyph outlines once, revealing rose ink across both names. Preserve the accessible heading and stable hero dimensions; reduced-motion users see the completed signature immediately. Generated outlines live in `src/signature-paths.json`, reproducible with `scripts/build-signature.py` and the original font.

- Hero and woodland alignment (8 November 2026): remove the section menu and hamburger trigger; raise hero copy/collage and scroll arrow by 32px so the cue clears the home indicator. Center woodland story text, forest and dress icons, and the eyebrow divider.

- Polaroid captions refinement (8 November 2026): use Cormorant Garamond semibold, matching the editorial titles, for all three captions. Remove the duplicated event titles above the photos, retaining timing labels and location copy.

- Program photo treatment (8 November 2026): remove the visible program eyebrow and the separate address disclosure (and its menu entry). Keep Maps links in the timeline. Frame church, venue video and party image as square Polaroids with generous lower borders and Cherolina captions: “Il nostro Sì!”, “Ricevimento”, “Musica e Festa”.

- Typography (8 November 2026): match the approved stationery hierarchy: Cherolina for couple names, Cormorant Garamond for editorial titles, date and prose, Cutive Mono for addresses, times, labels and functional controls; Cormorant italic for the short RSVP invitation. Preview locally before any PR or publication.

- Approved copy (2 November 2026): use “Maggio”, “Il nostro Sì!”, “A seguire / Il Ricevimento”, “Il Fondaco dei Mercanti”, “Benvenuti nel Bosco Incantato” and the supplied two-paragraph woodland/amore explanation. Surprise heading and navigation are “Dediche e sorprese” (no additional icon needed). Gift section uses the supplied thoughtful-gifts introduction and “Verso la fine del mondo” for Patagonia, including the bank detail view.

- Copy voice (2 November 2026, revised): use second-person plural (voi) in editorial invitation text; use second-person singular (tu) for buttons, action links, operational instructions, errors prompting an action and their accessible labels (e.g. “Tocca il sigillo”, “Apri Google Maps”, “Salva le risposte”). Keep neutral attendance labels for individual RSVP rows.

- Icon refinements (2 November 2026): forest illustration uses detailed pines; clothing uses an elegant evening gown with a detached heart. RSVP envelope folds must be symmetric and its flanking wheat stems carefully drawn.

- Icon art direction (2 November 2026): the user rejected simplistic pictograms. Use bespoke editorial illustrations with architectural / organic detail, restrained engraving, transparent sage and antique-gold washes, and quiet motion. Keep them legible at actual mobile size; preserve the paper, layout and timeline anchors.

- Envelope recipient color (25 October 2026): personalized recipient names are white, with the same subtle shadow as the seal hint, at 22px.

- Envelope recipient (25 October 2026): personalized recipient text uses 22px, matching the size of “Tocca il sigillo”; retain balanced wrapping for longer household names.

- Gifts, single method (25 October 2026): remove the registry and its sample products entirely. Only a bank transfer toward Patagonia remains. Use warm optional-gift copy, keep “Un pensiero per noi”, the animated mountain icon and the existing empty-IBAN state. Navigation uses “Un pensiero per noi” instead of “Lista nozze”.

- Icon cleanup (25 October 2026): icon canvases must be transparent over the textured paper. Mask the route behind program drawings rather than painting cream rectangles. Keep forest trees in separate subpaths; animate Maps as one complete pin so its clip never cuts it; draw the RSVP heart above the envelope with no opaque fill.

- Animated icons (25 October 2026): use lightweight looping SVG/CSS scenes in the existing line style: church bell, venue windows lighting up, clinking glasses/music, swaying forest/fireflies, shirt, Patagonia waves/sun, RSVP heart, bouncing Maps pins and ringing WhatsApp handset. Pause offscreen loops, preserve timeline anchor geometry and honor reduced motion. Utility arrows get a small hover movement.

- Gift copy (25 October 2026): title “Un pensiero per noi”; introduce the two ways to contribute to the couple's dreams. First choice is “Aiutaci a raggiungere la fine del mondo” / “Un piccolo contributo al nostro viaggio in Patagonia.” with a restrained mountain-and-water line icon. Preserve the registry choice and blank IBAN. Add an envelope/heart line icon above RSVP.

- Copy simplification (25 October 2026): remove the firefly paragraph, roots/journey paragraph and closing sentence from the theme, retaining its opening explanation and no-dress-code note. Remove the theme's bottom divider. Surprise copy asks about a song, choreography or speech and explains that Luca Ferro collects ideas for the evening schedule; preserve his contact and WhatsApp action.

- Hero Polaroids (25 October 2026): replace the three couple snapshots with the two supplied Christmas instant prints, isolated from their tabletop on transparent backgrounds. Preserve the original physical paper frames and wide lower margins; do not add CSS photo borders or crop their contents. Keep church, Fondaco video and lights in the program.

- Photo placement (25 October 2026): the hero collage now uses the three supplied real couple photos (gardens kiss, selfie, snow). Move the church photo, Fondaco video, and party lights image into their corresponding program entries below the copy/Maps links. Preserve the print styling, timeline icons and responsive dotted route. This supersedes the old hero collage asset placement.

- Invitation refinements (25 October 2026): ceremony starts at 15:00 (hero and program). Keep Maps labels on one line. Add small line icons above the theme (forest and firefly dots) and clothing note (shirt with no-restriction mark), superseding the old no-botanical-overlay rule only for this requested theme icon. The closing theme sentence has weight 900. Remove the top rule and pink accent above the surprise heading.

- Directions refinement (25 October 2026): Maps links show a recognizable multicolor map pin and “Apri Google Maps”. Remove the top divider and pink accent above “Il nostro tema”; preserve the small rule below its eyebrow.

- Program icons (25 October 2026): add restrained line icons for the church, Fondaco dei Mercanti and the party (clinking glasses with music). Keep the three circular stops and winding dotted route; this supersedes the earlier instruction to avoid section icons for these program entries.

- Current visual source (12 September 2026): option 3, **Sotto gli alberi**, the third displayed generated mock `exec-eba18db5-f0d8-4c13-8a57-c887107fb9f0.png`. This choice supersedes the older collage-first composition below. Keep one continuous ivory paper with narrow dusty-pink edges, Cherolina names above the real church/video/lights collage, and fine olive tree etchings at the margins. The two upper corners use the same plain blush paper as the envelope panels (9 December 2026).
- The selected direction uses a numbered editorial program (01/02/03), direct Maps links, expandable address details, a simple wedding-list disclosure, and one rectangular green RSVP action. Avoid generic rounded cards, section icons, visible stars, heavy glow effects, and repeated large name blocks.
- Preserve the accepted simple intro reveal; it now dissolves directly from the closed envelope into the live invitation so there is no duplicate open-envelope image or second landing. The historical 3D requirement below is superseded by the later accepted simplified reveal. Keep the live status bar and home indicator above the intro, and the underlying invitation inert until the reveal completes.
- Generated v3 artwork is served as optimized WebP; supplied church, Fondaco video, lights photo and Cherolina remain the real project assets. RSVP is still a local preview (clearly labeled after a selection); IBAN remains blank. Do not imply answers have been sent or invent banking details. No new deployment is requested.
- Current botanical direction (21 September 2026): do not show generated tree or plant overlays in the live invitation—this applies to the hero, photo collage, program, and closing/RSVP area. Keep the ivory paper, photos, dusty-pink edges, route, and gold point accents. The closed-envelope hint “Tocca il sigillo” gently fades in and out without scaling; do not show a “Salta intro” control.
- Current program direction (21 September 2026): the “Il programma” section has no secondary “Ci vediamo qui.” heading and uses a light winding route with three circular stops instead of visible 01/02/03 numbers. The wedding-list heading uses Inter Variable at 35px; keep that font change scoped to this heading.
- Production direction (27 September 2026): the invitation fills the browser on real smartphones without simulated device chrome. On desktop, retain the phone simulator as the way to view the mobile invitation. Deploy the static site on the Ubuntu VM with Docker Compose; run cloudflared and Tailscale as host services. Tailscale is for remote administration only. RSVP remains a local preview for this release and must state clearly before selection that no response is sent; IBAN remains blank.
- Gift section direction (27 September 2026): offer two distinct in-invitation views: a bank transfer for the honeymoon and a wedding registry. Keep the actual IBAN empty until supplied. The registry initially contains clearly labeled editable examples, including a robot vacuum/mop with placeholder Amazon search links. Preserve the invitation's editorial paper styling and keep RSVP after the gift section. Do not deploy this change unless requested.
- Surprise section direction (27 September 2026): add a tasteful invitation section for guests who want to give a speech, dedication, or other surprise during the reception. Name Luca Ferro as the host coordinating requests and show the user-supplied contact +39 348 453 7261. The WhatsApp action must open Luca's chat with the user's prefilled message. Do not deploy this change unless requested.
- Invitation copy refinement (27 September 2026): use “Fate una sorpresa agli sposi...” as the surprise heading. Omit the decorative eyebrow above the surprise and gift sections and the numbered captions above both gift choices. Keep the RSVP preview notice inside the response choices, before an answer is selected, so the resting page stays uncluttered. The program's three circles must stay centered on the dotted route as text reflows.
- NFC/RSVP direction (27 September 2026): the old local RSVP preview guidance above is superseded. Personalize only the closed-envelope recipient from a valid six-character invitation URL. The real RSVP form loads each named person from the server and saves per-person attendance. Keep the same invitation design and reveal. The separate admin dashboard, protected API, CSV import/export and tracking are part of the official project. The user requested production deployment on 27 September 2026; the admin hostname is protected by Cloudflare Access for `aleric.machine@gmail.com` and by an application password.
- October 2026 content direction: add a restrained editorial "Il nostro tema / Benvenuti nel bosco incantato" section with the couple's firefly metaphor and an explicit no-dress-code note, without bringing back botanical overlays. Keep the wedding registry examples clearly provisional until actual products and links arrive. RSVP must collect attendance, dietary needs and child-menu choice for each person in the invited household and let guests revise those answers through the same link.
- Section navigation must scroll only the nearest `.mobile-scroll` using its own `scrollTo`, accounting for the preview scale. Do not call `scrollIntoView` on page sections: it also scrolls the overflow-hidden device frame and can reveal the off-screen keyboard artwork. Pixel hero height is 904px (952px screen minus the protected 48px navigation region), while iPhone is 852px.

- Visual source: the cream minimal torn-paper collage selected by the user.
- Keep the church photo in the upper-left, the supplied Fondaco video in the upper-right, and the warm dancing-lights image below.
- Maintain generous cream space between the collage and the `Valentina e Riccardo` name block.
- Palette stays warm cream, muted sage, dusty antique rose, and deep green; avoid very dark full-page green.
- The site opens with an interactive dusty-pink envelope: blind-embossed botanical paper, a centered `V&R` wax seal, and a layered physical opening. The top flap and seal must visibly hinge backward in 3D while the invitation rises from inside; do not represent opening as a hard image swap.
- After opening, the page must continue as the same ivory invitation card inside the pink envelope; do not cut to a separate standalone landing composition.
- Set the visible `Valentina & Riccardo` invitation lettering in the supplied Cherolina script font.
- Continue the invitation with a day timeline, tappable Google Maps cards for the church and reception, a wedding-list/IBAN section, and the RSVP as the final page section.
- Carry a restrained woodland motif through the invitation using fine, realistic botanical branch imagery sourced from a reusable online collection at the paper edges. Render the firefly feeling as many softly animated point-glows with no visible star shape; do not use wired string lights and explicitly avoid fantasy, magical, fairy, gothic, or kitsch styling.
- Keep the full invitation editorial and cohesive: comfortable mobile reading sizes, compact but airy vertical rhythm, softly bordered ivory cards, botanical details held at the paper edges, and one strong deep-green RSVP action.
- Keep RSVP inside the final invitation section instead of opening another sheet, so the response feels like the natural conclusion of the same paper invitation.

In ChatGPT Work Mode, run `sites-preview start "$PWD"`, open `http://terminal.local:4173/` in the cloud browser, and verify the rendered app and its primary interactions. Keep that preview open and tell the user to inspect it in the cloud browser; do not present the local URL as a user-facing chat link. In Codex Desktop, run the local server yourself, open the preview in the in-app browser, and provide the clickable local URL. Do not deploy to Sites unless the user explicitly asks to share, publish, or deploy. Do not give the user server-start instructions when you can run it.

Before planning or implementing any mobile-app change, read this `AGENTS.md` in full. It is the source of truth for the template's runtime and component guidance.

Before making substantial visual changes, use the Product Design plugin's `get-context` skill when the visual source is unclear or no longer matches the current goal. When the user gives durable prototype-specific design feedback, preferences, or decisions, record them in `AGENTS.md`.

When implementing from a selected generated mock, treat that image as the source of truth for layout, component anatomy, density, spacing, color, typography, visible content, and hierarchy.

## Editing Boundary

- Closed-envelope hint refinement (25 October 2026): keep “Tocca il sigillo” white and larger (22px), with a subtle shadow and gentle opacity pulse that remains readable throughout.

- Build app-specific UI in `src/Prototype.tsx` and `src/prototype.css`.
- Treat `src/App.tsx`, `src/main.tsx`, `src/styles.css`, `src/mobile/`, `public/assets/iphone/`, `public/assets/android/`, `public/assets/status/`, `vite.config.ts`, `worker/index.js`, and `scripts/prepare-sites-build.mjs` as protected runtime files. Do not edit, replace, remove, or recreate them unless the user explicitly asks to change the mobile runtime itself. For an explicit runtime change, update the affected lock hashes only after verifying the new runtime behavior.
- Run `npm run check:runtime` before preview or handoff. If it fails, restore the protected runtime instead of weakening or bypassing the check.
- `npm run build` preserves the mobile runtime and prepares the static Cloudflare Worker output required by Sites. Before a Sites handoff, confirm `dist/client/index.html`, `dist/server/index.js`, `dist/.openai/hosting.json`, and source `.openai/hosting.json` exist, then run `npm run test:sites`. Do not replace this project with a Vinext starter.

## Runtime Contract

- Preserve the mobile device runtime unless the user's task explicitly asks otherwise. Do not replace it with a standalone page. Visual fidelity applies to app-owned content inside the device screen, not to template-owned device chrome.
- Keep `App` composed around `PhoneFrame` -> `KeyboardProvider`, with `StatusBar`, app content, `HomeIndicator`, and `KeyboardDock` mounted inside the phone frame. `StatusBar` and the iOS home indicator are overlaid device chrome. When the Android keyboard is closed, the app viewport reserves the protected navigation-bar region instead of painting behind it. When the Android keyboard is open, preserve the current full-screen keyboard layout: its asset includes the IME navigation strip and the separate black navigation bar is hidden. iOS screens continue to paint behind the home-indicator area and own their safe-area content padding.
- Preserve the `iPhone` / `Pixel 10` device picker and both calibrated device presets. The Pixel screen is `427 x 952`; its `32 x 32` camera circle and `public/assets/android/navigation-bar.svg` bottom navigation bar are protected device chrome, not app content.
- Preserve the device picker's intentionally lightweight Codex styling in the top-right corner: its trigger wrapper is borderless and transparent, its trigger sizes to content, and its right-aligned menu uses the compact 3px inset plus the specified hairline and elevation shadow layers. Keep the prototype root and default app screen white.
- Preserve `StatusBar` as live device chrome, including its platform-specific typography, source status-icon assets, and spacing. Pixel 10 uses Roboto, Android indicators, and 32px top, left, and right padding. iPhone uses its iOS indicators, system typography, and calibrated spacing. Do not hardcode screenshot times like `9:41` into the status bar, replace its real-time clock, or move status bar content into app markup unless the user explicitly asks for a fixed/mock device time.
- `PhoneFrame` owns the calibrated device frame, screen portal, device picker, camera cutout, and custom cursor. Keep device assets in `public/assets/iphone/` and `public/assets/android/`; if an asset fails to load, repair the asset path or restore the asset instead of removing the frame, keyboard, or image render.
- Use `MobileScroll` directly for simple single-screen prototypes. Use `FlowStack` for conventional multi-screen flows whose routes can own their fixed header and footer; when using it, define each route as a `FlowScreen`: `{ id, header?, headerHeight?, footer?, footerHeight?, render }`, and use `flow.push(screen)`, `flow.pop()`, and `flow.replace(screen)` from `FlowStack` render callbacks or `useFlow()` instead of introducing another router.
- Use `Carousel` for a carousel, horizontal rail, swipeable cards, image or media strip, horizontally scrollable cards, chip rail, or other horizontal collection.
- For a layered app shell—such as a persistent composer, independently presented sheet, pushed/peek sidebar, or app-wide transition—compose directly in `Prototype.tsx` rather than forcing it through `FlowStack`. Keep app-owned fixed chrome as sibling layers outside `MobileScroll`.
- When using `FlowScreen`, put route-owned fixed headers or footers in `FlowScreen.header` or `FlowScreen.footer`. Set `headerHeight` to the visible app-toolbar height; `FlowStack` adds the device's top safe-area/status-bar inset automatically. Do not include `StatusBar` or its height in the header. Set `footerHeight` to the full app-footer height. `FlowScreen.footer` is an overlay, not reserved layout space; screens using it must add their own bottom content padding such as `padding-bottom: calc(var(--flow-footer-height) + var(--mobile-safe-area-height) + 24px)` so final content can scroll above the footer while still painting behind it.
- Render only scrollable content inside `MobileScroll`; it is for content that should move with scroll and rubber-band overscroll. Keep app-owned headers, nav bars, tabs, composers, and overlays outside it. This keeps scroll physics, safe areas, keyboard insets, scrollbars, and drag click suppression active without letting content paint under fixed chrome.
- Buttons, links, cards, and images inside `MobileScroll` should still allow drag scrolling when the pointer moves beyond tap slop. Use `data-scroll-drag="ignore"` only for rare controls that must own the drag gesture themselves.
- Do not add `var(--keyboard-height)` to ordinary screen/content padding inside `MobileScroll`; the scroll viewport already shrinks above the simulated keyboard. For custom fixed composers, search bars, or toast chrome, use `useKeyboardInsets().bottomInset`. It is relative to the app viewport: Android returns `0` while the closed-keyboard viewport already reserves navigation, then returns the keyboard height while open; iOS continues to clear the home indicator while closed and ride directly above the keyboard while open. Do not pin custom bottom chrome to `bottom: 0` or only `keyboardHeight`.
- Use `KeyboardInput`, `KeyboardTextarea`, or `MobileTextField` for every text-entry control. A raw `input` or `textarea` disconnects focus, keyboard animation, safe-area insets, and attached surfaces.
- Use `BottomSheet` for phone-scoped sheets. Its props are `open`, `onOpenChange`, `title`, optional `description`, optional `snap`, and `children`; it renders through the phone screen portal and dismisses the keyboard before opening.

## Horizontal Carousels

- Use `Carousel` for horizontally draggable cards, images, media, chips, or other horizontal collections. Do not recreate these with `overflow-x`, custom pointer handlers, or a generic div.
- `Carousel` can be nested directly inside `MobileScroll`. It owns horizontal gestures and automatically yields vertical gestures to the parent.
- Never put `data-scroll-drag="ignore"` on or around a `Carousel`; doing so prevents vertical parent scrolling when a gesture begins inside it.
- Do not add CSS scroll snapping to `Carousel`; its runtime owns momentum and release motion.
- Use `data-scroll-drag="ignore"` only when a control must prevent parent scrolling in every drag direction.

See `src/mobile/COMPONENTS.md` for the full component and gesture contract.

## Keyboard Rule

The simulated keyboard is a separate top-layer component. Before presenting anything that behaves like iOS navigation or modal UI, dismiss it first.

Call `keyboard.hide()` before:

- pushing, popping, or replacing FlowStack routes
- opening bottom sheets, action sheets, dialogs, menus, or navigation sheets
- starting transitions where the destination should not inherit text-input focus

`FlowStack` already hides the keyboard for `push`, `pop`, and `replace`. `BottomSheet` already hides it before opening. If you add new modal/sheet/navigation primitives, follow the same rule.

When a composer, search surface, or other keyboard-attached component closes, call `keyboard.hide()` in the same event before changing that component's open state. Position attached surfaces from `useKeyboardInsets()` rather than a separate timer or visibility flag so both dismiss together.

When any text-entry control loses focus, dismiss the simulated keyboard. If the control is custom or does not use the runtime's keyboard-aware fields, handle its blur event and call `keyboard.hide()` explicitly. Keep the keyboard open only when focus is moving directly to another text-entry control that should share the same keyboard session.

## Interaction Rules

- On the open-envelope hero, use only a thick, translucent downward arrow as the scroll cue—no label, track, or conventional “Continua sull'invito” pill. Keep it tappable to reach the invitation content. Introduce the same animated arrow as soon as the seal-opening reveal finishes, so it continues seamlessly into the hero.
- Keep the envelope intro accessible: the underlying invitation must be inert and hidden from assistive technology until the intro closes, then focus moves to the scroll cue. Show “Tocca il sigillo” only while the envelope is closed; remove it immediately when opening begins so it never repeats over the revealed invitation. Keep the post-reveal pause brief.

- Do not trigger buttons or inputs after a pointer has become a drag. Preserve the drag suppression behavior in `MobileScroll`.
- Do not allow native browser image/file dragging inside the phone frame. Preserve the phone-level `dragstart` suppression and non-draggable image styles so scroll drags that begin on images still scroll the prototype.
- Use `KeyboardInput`, `KeyboardTextarea`, or `MobileTextField` for text entry so the simulated keyboard and safe-area insets stay connected.
- Fixed phone chrome should not animate with pushed screens. Screen content can animate; the status bar, camera cutout, and preview chrome should stay put.
- Keep the keyboard below the home indicator/safe area layer in z-index, and above ordinary app UI while visible.
- Keep the home indicator as the topmost safe-area layer in the z-index above everything else in the prototype.

- Action styling (9 November 2026): remove horizontal rules between program stops. Restyle WhatsApp as a soft sage action with a readable editorial title and typewriter sublabel; style the Patagonia choice as textured stationery with a larger watercolor and a distinct sage coordinate action.


- Browser refinements (9 November 2026): match recipients exactly to the hint typography; render the wax monogram in the supplied Cherolina font. Remove the three program illustrations while retaining route stops and a continuous dotted path. Remove “Come vestirsi”, the resting RSVP household summary and the footer privacy disclosure. Always label the RSVP entry “Conferma Presenza”. Style the inline per-person form as ivory stationery with rose edges, editorial names and sage/green accessible choices; preserve server persistence, dietary notes and child menus. No deployment requested.

- Wax correction (9 November 2026): the smooth CSS wax disk was rejected as artificial. Use the textured envelope artwork with its original irregular wax rim and a smaller Cherolina monogram impressed into the blank face; do not redraw the seal as CSS gradients.

- Wax monogram layout (9 November 2026): follow the original diagonal stamp composition, with V upper-left, a smaller central ampersand and R lower-right, rather than placing all three characters on one baseline. Preserve Cherolina and the textured wax artwork.
