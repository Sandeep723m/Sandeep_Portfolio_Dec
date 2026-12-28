# Sandeep avatar review

Run `npm run dev` from the project root and open [the Sandeep preview](http://127.0.0.1:4173/?avatar=sandeep&q=low). Enter muted and scroll through the chapters. Remove the avatar parameter to compare the previous character. The switch lives in `public/custom/site-config.js`. The original GLB remains in place and a backup is stored as `original.glb`.

## Files

- Open Sandeep_Avatar_Master.blend in Blender 5.3. The metric placement object offsets the shoes to the floor. Materials, normal and roughness maps, and the reference are packed. Use the camera named Portrait or Cinema for alternate views. The two hair curve objects follow the head bone.
- Sandeep_Avatar_Rigged.fbx contains the 20 original deform bones and embedded textures. It uses mesh hair. The FBX and GLB retain a centered origin.
- Sandeep_Avatar_Web.glb uses the portfolio's original coordinate system and one skinned Figure mesh. It has 64,392 triangles and a JPEG color atlas. The runtime controls shading, lighting, eye effects and pose. Keep the existing node names, scale and centered origin when updating the web copy in public/models.
- The turnaround and portrait sheets show the Blender version. WebPreview.png and WebPose.png show the GLB after reimport. The video loops over four seconds at 24 fps. The rig image shows projected bone positions for inspection.

## Validation and limitations

Blender reopened the master, FBX and GLB and found 20 bones on each rig. Tested head and arm rotations in the imported GLB. The original file contains no animation clips. The browser code drives movement. The npm production build passed.

This is a likeness study using the existing triangulated figure, adjusted proportions, mapped front and profile details, shaped hair curves, eye surfaces and added lace geometry. The master height is approximate. Facial detail depends heavily on texture and includes some source lighting. The eyes are surface patches. The blink sliders retract these patches and do not animate eyelids. No independent mouth, teeth, speech shapes, finger bones, IK or full expression rig are supplied. Hands, shoe panels, denim stitching and garment edges need further modeling. Clothing and body share the source mesh. The web version omits fine strands, separate roughness and normal maps, and blink controls. Existing web effects remain in JavaScript. No new energy masks were authored.

For a closer match, use neutral front, both profiles and three-quarter photos at eye level, evenly lit with the hairline clear. A manual facial sculpt, new deformation topology, eyelids and mouth, groom refinement, hand and garment work, and motion testing are still required before close-up production use.

Chrome loaded the opt-in GLB with HTTP 200. Scroll testing showed the animated figure in chapters 4–6. BrowserPreview.png captures the rear view during the transition. Front-facing close-ups and the full motion list remain unverified in the browser.
