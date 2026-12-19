#  Map Pointer

A modern, interactive desktop Map Pointer built with **Python and PyQt5**. The application provides an intuitive interface for viewing maps, navigating through images, zooming, panning, and adding customizable markers.

Designed with a modern dark theme and a convenient control panel, it offers a lightweight foundation for building more advanced GIS and mapping applications.

##  Features

###  Map Navigation

- Display map images directly inside the application.
- Automatically fit the entire map to the available screen area at startup.
- Smooth zooming using the mouse wheel.
- Extended zoom range for detailed map inspection.
- Pan across the map using mouse dragging.
- Reset and fit map to the viewing area.

###  Marker Management

- Add markers to specific locations on the map.
- Customize marker colors using the color picker.
- Adjust marker sizes.
- Display the total number of markers.
- Clear all markers with one click.

###  Modern User Interface

- Modern dark-themed interface.
- Professional toolbar with navigation controls.
- Collapsible left-side control panel.
- Reopen the control panel at any time.
- Responsive application layout.
- Status bar displaying the current zoom level and application messages.

##  Technologies Used

|Technology|Purpose|
|---|---|
|Python 3|Main programming language|
|PyQt5|Desktop graphical interface|
|Qt Graphics View|Map rendering and marker management|
|QGraphicsScene|Map and marker visualization|
|QGraphicsView|Zooming and panning|
|QColorDialog|Marker color selection|

##  Requirements

- Python 3.8 or newer
- PyQt5
- A map image in JPG or PNG format

##  Installation

```bash
git clone https://github.com/AbdoWldFiad/WorldPointer.git
cd WorldPointer
pip install -r requirements.txt
python WorldPointer.py
```

### Add your map image

Place your map image inside the project directory and name it:

```
map.jpg
```

Make sure the image is located in the same directory as the Python script.

##  How to Use

### Map Navigation

|Action|Operation|
|---|---|
|Zoom In|Scroll mouse wheel up|
|Zoom Out|Scroll mouse wheel down|
|Pan Map|Click and drag|
|Fit Map|Click the Fit Map toolbar button|
|Reset View|Click the Reset toolbar button|

### Marker Management

1. Click **Add Marker** in the toolbar or control panel.
2. Click the desired location on the map.
3. Open the control panel to customize the marker color and size.
4. Use **Clear All Markers** to remove all markers.

## Project Structure

```
WorldPointer/
│
├── WorldPointer.py
├── map.jpg
├── README.md
│
└── requirements.txt
```

##  Future Improvements

Potential features planned for future versions:

- [ ] Multiple map layers.
- [ ] Save and load marker positions.
- [ ] Marker names and descriptions.
- [ ] Marker selection and deletion.
- [ ] Export maps to PNG and PDF.
- [ ] Distance and area measurement tools.
- [ ] Coordinate display.
- [ ] Support for multiple map formats.
- [ ] Undo and redo operations.
- [ ] Import and export marker data using JSON or CSV.

## Acknowledgment

This project was developed as a learning exercise in Python systems programming.  
AI assistance (ChatGPT) was used to explore architectural improvements, optimization strategies, and design refinements. All implementation decisions and final structure were reviewed and integrated manually.
