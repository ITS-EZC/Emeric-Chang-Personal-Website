# Transit map build

`transit.html` (repo root) is generated from these files. Station text, links and line
order live in `content.js`; layout and styling in `transit.src.html`; station coordinates and routes in `build.py`.

To rebuild after editing, run from this folder:

1. Download the coastlines (not committed, ~3.5 MB):
   - `curl -L -o boro.json "https://data.cityofnewyork.us/resource/gthc-hcne.geojson"` (NYC Borough Boundaries, NYC Open Data)
   - `curl -L -o nj.json "https://services2.arcgis.com/XVOqAjTOJ5P6ngMu/arcgis/rest/services/NJ_Counties_3424/FeatureServer/0/query?where=COUNTY%20IN%20('HUDSON','BERGEN')&outFields=COUNTY&outSR=4326&f=geojson"` (NJ counties, NJGIN)
2. `python3 geo.py` projects, rotates 29° to align with the street grid, clips and simplifies them into `land.json`.
3. `python3 build.py` builds the stations and routes and writes `../../transit.html`.

If you only change `content.js` or `transit.src.html`, step 3 is enough once `land.json` exists.
