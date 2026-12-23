---
map_height_y: 995
map_width_x: 1920
scale_pixels: 40
scale_pixels_range: 80
---

```leaflet
id: WorldMap ### Must be unique with no spaces
image: [[WorldMap.png]] ### Link to the map image file
bounds: [[0,0], [995, 1920]] ### Size of the map in px Height_y, Width_x
height: 95% ### Size of the leaflet embed in px on your screen
width: 100% ### Size of the leaflet embed in your note
lat: 497.5 ### To center the map, make this half of the map width. 
long: 960 ### To center the map, make this half of the map height. 
minZoom: -1 ### Controls how far away from the map you can zoom out. Hover over the target icon to see the current level. 
maxZoom: 0.6 ### Controls how far towards the map you can zoom in.  Hover over the target icon to see the current level. 
defaultZoom: -0.2 ### Sets the default zoom level when the map loads.  Hover over the target icon to see the current level. 
zoomDelta: 0.2 ### Adjust how much the zoom changes when you zoom in or out. 
unit: mi ### The value displayed when measuring so you know what type of unit is being measure.
scale: 2 ### Real units/px (resolution) of your map
recenter: false
darkmode: false ### marker
```

> [!NOTE]- Quick Calculator
> Map Height in Pixels: `INPUT[number:map_height_y]`
Map Width in Pixels: `INPUT[number:map_width_x]`
lat: `VIEW[{map_height_y} / 2][math]` 
long: `VIEW[{map_width_x} / 2][math]` 
How Many Pixels In Scale: `INPUT[number:scale_pixels]`
How Many Units in Scale: `INPUT[number:scale_pixels_range]`
scale: `VIEW[{scale_pixels_range}/{scale_pixels}][math]`