# Sandeep — Design Engineer

Sandeep’s interactive portfolio brings design, motion and code together in a scroll-driven WebGL experience. React mounts the page, Three.js runs the 3D scenes and Vite handles local development and production builds.

## Run locally

1. Open the **Sandeep_Portfolio_Dec** folder in VS Code. The app and gallery media are self-contained in this project.
2. Run `npm install`, then `npm run dev`. Use Node.js 20.19+.
3. Open **http://127.0.0.1:4173/** in a browser with WebGL 2 and hardware acceleration. Wait for the opening scene to compile, then choose **Enter muted** or **Enter with sound**.
4. For a slower device, try **http://127.0.0.1:4173/?q=low**. The original quality controls also support `?q=high`. Do not open the HTML with a `file://` URL.

There is also a **Run local website** task in VS Code.

`src/main.jsx` parses and mounts the page as React elements, then loads the scene runtime once the shell is committed. Avoid wrapping the canvas or runtime-managed controls in frequently changing React state; the existing runtime updates them directly for its animation and interaction logic. `npm run build` creates a production bundle in `dist/`.

## Customize it

| Change | File |
| --- | --- |
| Chapter titles, descriptions and stats | `public/custom/site-config.js` → `CHAPTERS` |
| Work card names, covers, colors and gallery media | `public/custom/site-config.js` → `PROJECTS` |
| Model URL and scale, music, scroll response and effects | `public/custom/site-config.js` |
| Site identity, hero/footer copy and links | `src/experience-shell.html` |
| DOM typography, palette and layout | `public/custom/overrides.css`, loaded after the published stylesheet |
| 3D figure | `public/models/Sandeep_RedGold.glb` is the default avatar. The original is preserved in `public/models/figure.v2.glb`. |
| Source media | `public/media/`; replace files in place or update their paths in the settings |
| Deeper motion, camera work and shaders | `public/assets/main-CstO9r5j.js` |

Keep chapter order and IDs unchanged for copy-only edits. The six scene groups and the story camera path use matching indices. If swapping the figure, retain the original rig and node structure where practical; a different rig can require changes to the figure animation code. If adapting the gallery layout, review the world-space frames before changing the number of cards.

### Find the motion code in VS Code

- Search for `function _v(` for scene assembly and `function wv(` for story sampling. `function bv(` handles shot and camera logic.
- Search `function d_(` for the thread geometry, `class Vg` or `storyMax` for pointer and scroll input, and `function bx(` for the frame update.
- Search `Fg = class`, `uBloom` or `uVignette` for post-processing and shader controls. The light, thread, particles and several textures are built in code, not imported scene files.
- Search `function Fy(` for the GLB character loader, and `function Yy(` for sound and toggle logic.
- Search `function lb(` for the low/normal/high rendering quality profiles.

The HTML, CSS and JavaScript were formatted for editing, and frequently changed values were moved into `site-config.js`. The large JS file is still a **compiled browser bundle**, so many variable names remain shortened. This is not the author's uncompiled source repository or the original Blender/scene-authoring files. No public JavaScript source map was available at the checked URL.

## Asset notes

The asset manifest lists the original URLs for the collected files. The bundled GLB is the same browser asset, not a converted mesh; the MP3, MP4, WebM and image assets were also kept in their published formats. Assets, music, branding and code keep their original owners' rights. Check permission before republishing or reusing them in another project. Nothing has been deployed.

## Authoring and reference files in this delivery

- `authoring/figure-from-public-glb.blend` is an editable Blender conversion of the public figure, not the author's native production file. See the authoring README for what transfers and what remains in code.
- `reference/published/` contains the reference page with Sandeep’s branding alongside the original published CSS and compiled JavaScript.
