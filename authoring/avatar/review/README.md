# Sandeep · neutral review

Open Studio_Review.html locally for the approved sheet, previous portraits, updated neutral views and reimported GLB tests. Sandeep_Review.blend is an editable revision of the prior master. The backup folder contains verified copies of the previous master and GLB. The portfolio loads a copy of Sandeep_Review.glb at `public/models/Sandeep_RedGold.glb` by default.

## Inspection

Cameras 01 through 08 correspond to the numbered PNGs. The four body angles use 640 × 1200. The two face cameras use 640 × 640. Hair uses 720 × 540 and shoes use 820 × 516. Set the corresponding resolution when changing cameras manually. All use orthographic projection, white studio lighting and a grey world. No website effects are present.

The revised head has a slimmer lower jaw, reduced chin projection and adjusted nose and lips. Surface color uses both supplied turnaround sheets. The shape and the source lighting still influence the likeness, especially around the eyes and temples. Short facial hairs and groom curves are visible in the Blender master. The GLB uses opaque tapered cards and baked facial color. Hair looks coarser and more angular at close range. Eye geometry remains a surface approximation.

The metric parent scales the crown of the source head mesh to 1.778 m above an inferred footbed 40 model millimeters above the sole. The source has no bare soles or exposed scalp. This value is a calibration estimate. The GLB keeps the original centered portfolio frame and scale.

The source hands have a continuous skin surface and no digit bones. The master offers grouped Finger flex.L and Finger flex.R corrective shapes. The GLB bakes the relaxed shape. Independent knuckle articulation and a full hand retopology remain open. Garment trim and pockets are fitted over the existing combined surface. Some seam contact and cuff edges need closer work. The sneakers are separate modeled sections with stylized tread and overlays.

## Compatibility check

The reimported GLB has one skinned mesh with 64,600 triangles and the same 20 joints, parent relationships and rest transforms as the previous web GLB. Blender kept the four strongest weights on vertices with additional influences. The source contains no animation clips. The validation script reads the three base rotation tables in the existing JavaScript and applies the corresponding rest-relative rotations in Blender. Fold.png, Open.png and Flight.png show the results. This checks static pose compatibility. Continuous scroll interpolation, interaction and final lighting remain outside this approval pass.
