# Editable Blender figure

`figure-from-public-glb.blend` is a **new import of the author's public browser GLB**, `../public/models/figure.v2.glb`. It is not the author's original Blender or scene-production file. Open it in Blender and select the figure in the Outliner to edit its mesh, rig, and materials. The exported GLB does not contain animation clips; the movement you see online is driven by JavaScript. The companion media folder also includes a decompressed GLB for older Blender versions and an import script.

The browser's environment, camera paths, particle systems, responsive behavior and shaders are assembled in Three.js. They are not present in this Blender figure. Edit those parts in `../public/assets/main-CstO9r5j.js`, or use `../public/custom/site-config.js` for the main controls. If re-exporting an edited figure, use GLB and keep the original rig and relevant node names so the browser's procedural motion can still find them.
