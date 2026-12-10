# Las Vegas Strip Signs for Blender

Add resort marquees, roof lettering, neon tubes and animated displays to the sign-free **Las Vegas Strip | Public edition** Blender scene. The Full collection contains 647 objects from 48 sites. The Lite collection contains 469 objects from 38 sites within the central Strip. Both use the city's original coordinates.

[Download the sign pack v1.0.1 (ZIP, 48.77 MB)](https://github.com/jacky-fuji/las-vegas-strip-signs/releases/download/v1.0.1/Las-Vegas-Strip-Signs-v1.0.1.zip) · [日本語の手順](README-ja.md) · [Object inventory](inventory.csv)

The v1.0.1 update corrects signs at 16 facilities, including the ARIA crown. To upgrade an existing scene, start with a fresh copy of the sign-free city. [Changes and audit limits](CHANGES.md)

## Use the pack

1. Download and extract the release ZIP. It contains both the Blender 5.1 and 4.5 LTS libraries, their textures and the append helper. The Full or Lite city scene is supplied separately.
2. Open your **sign-free Full or Lite .blend**, switch to **Scripting**, open the extracted `append_signs.py` and choose **Run Script**.
3. Select `Las-Vegas-Strip-Signs.blend` in the file picker. The helper uses the matching city collection and automatically selects the 4.5 library when running in Blender 4.5. Save the combined scene under a new name.

The helper also reconnects nine Paris signs to the city's existing architectural floodlights. To append manually, use **File → Append → Collection** and choose **Sign Pack | Full** or **Sign Pack | Lite** from the matching library. Leave **Instance Collections** off. Running the helper afterwards restores the Paris lights without adding duplicate signs.

Public wayfinding and station names, the Welcome sign and the Sphere's animated face belong to the city. The Sphere's entrance lettering is included here.

## Terms and credits

This is an unofficial, free, non-commercial fan-made collection. No donation, purchase or supporter tier is required. Resort names and marks belong to their respective owners. The pack grants no trademark or endorsement rights. Upstream assets retain their individual terms. The original city project credited in the source notices is access-restricted. [Credits and data sources](CREDITS.md)

The ZIP has SHA-256 `6064b3ae0e347805721c0beabeb29e1be82a30e0d66facde4e9a34bf65a1f6f5`. A manifest in the ZIP lists the hashes for its contents.
