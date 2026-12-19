import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout,
    QWidget, QGraphicsScene, QGraphicsView,
    QGraphicsPixmapItem, QGraphicsEllipseItem,
    QPushButton, QColorDialog, QDockWidget,
    QLabel, QToolBar, QAction, QStatusBar,
    QFrame, QSlider, QMenu
)
from PyQt5.QtGui import (
    QPixmap, QColor, QPainter, QBrush, QPen
)
from PyQt5.QtCore import Qt, QRectF, QTimer


class MapView(QGraphicsView):

    def __init__(self, scene, parent=None):
        super().__init__(scene, parent)

        self.setRenderHint(QPainter.Antialiasing)
        self.setRenderHint(QPainter.SmoothPixmapTransform)

        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(
            QGraphicsView.AnchorUnderMouse
        )

        self.setBackgroundBrush(QColor("#171b26"))
        self.setFrameShape(QFrame.NoFrame)

        self.zoom_factor = 1.0
        self.min_zoom = 0.02
        self.max_zoom = 30.0

        self.main_window = None

    def wheelEvent(self, event):

        factor = 1.25 if event.angleDelta().y() > 0 else 1 / 1.25

        new_zoom = self.zoom_factor * factor

        if self.min_zoom <= new_zoom <= self.max_zoom:

            self.scale(factor, factor)
            self.zoom_factor = new_zoom

        if self.main_window:
            self.main_window.update_zoom_label()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.main_window and self.main_window.add_mode:
                pos = self.mapToScene(event.pos())
                self.main_window.add_marker(pos)
                return

        super().mousePressEvent(event)

    def toggle_sidebar(self):
        self.dock.setVisible(not self.dock.isVisible())

class MapViewer(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Professional Map Viewer")
        self.resize(1400, 900)

        self.marker_color = QColor("#ff5252")
        self.marker_size = 12
        self.add_mode = False
        self.markers = []

        self.setup_ui()
        self.setup_toolbar()
        self.setup_sidebar()
        self.setup_statusbar()
        self.setup_scene()
        self.apply_theme()

        QTimer.singleShot(100, self.fit_map)

    # ---------------- MAP ----------------

    def setup_scene(self):

        self.scene = QGraphicsScene(self)

        self.pixmap = QPixmap("map.jpg")

        if not self.pixmap.isNull():
            self.pixmap_item = QGraphicsPixmapItem(self.pixmap)
            self.pixmap_item.setZValue(0)
            self.scene.addItem(self.pixmap_item)
            self.scene.setSceneRect(
                QRectF(self.pixmap.rect())
            )
        else:
            self.pixmap_item = None
            self.scene.setSceneRect(0, 0, 1200, 800)

        self.view = MapView(self.scene)
        self.view.main_window = self

        self.setCentralWidget(self.view)

        self.fit_map()

    # ---------------- UI ----------------

    def setup_ui(self):

        self.setDockNestingEnabled(True)

    def setup_toolbar(self):

        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        toolbar.setIconSize(toolbar.iconSize())
        self.addToolBar(Qt.TopToolBarArea, toolbar)

        add_action = QAction("Add Marker", self)
        add_action.triggered.connect(self.toggle_add_mode)
        toolbar.addAction(add_action)

        toolbar.addSeparator()

        zoom_in = QAction("Zoom +", self)
        zoom_in.triggered.connect(lambda: self.zoom(1.2))
        toolbar.addAction(zoom_in)

        zoom_out = QAction("Zoom -", self)
        zoom_out.triggered.connect(lambda: self.zoom(1 / 1.2))
        toolbar.addAction(zoom_out)

        fit_action = QAction("Fit Map", self)
        fit_action.triggered.connect(self.fit_map)
        toolbar.addAction(fit_action)

        reset_action = QAction("Reset", self)
        reset_action.triggered.connect(self.reset_zoom)
        toolbar.addAction(reset_action)

        # Sidebar toggle
        sidebar_action = QAction("☰ Controls", self)
        sidebar_action.triggered.connect(self.toggle_sidebar)
        toolbar.addAction(sidebar_action)

    # ---------------- SIDEBAR ----------------

    def setup_sidebar(self):

        self.dock = QDockWidget("Map Controls", self)
        self.dock.setAllowedAreas(Qt.LeftDockWidgetArea |
                                  Qt.RightDockWidgetArea)

        sidebar = QWidget()
        layout = QVBoxLayout(sidebar)

        title = QLabel("MAP SETTINGS")
        title.setStyleSheet("""
            font-size: 15px;
            font-weight: bold;
            color: #58a6ff;
            padding: 10px;
        """)

        layout.addWidget(title)

        # Marker section

        layout.addWidget(QLabel("Marker Settings"))

        self.color_button = QPushButton("Choose Marker Color")
        self.color_button.clicked.connect(self.choose_color)
        layout.addWidget(self.color_button)

        self.size_label = QLabel("Marker Size: 12")
        layout.addWidget(self.size_label)

        self.size_slider = QSlider(Qt.Horizontal)
        self.size_slider.setRange(5, 30)
        self.size_slider.setValue(12)
        self.size_slider.valueChanged.connect(self.change_size)
        layout.addWidget(self.size_slider)

        # Marker tools

        self.add_button = QPushButton("Add Marker")
        self.add_button.setCheckable(True)
        self.add_button.clicked.connect(self.toggle_add_mode)
        layout.addWidget(self.add_button)

        delete_button = QPushButton("Clear All Markers")
        delete_button.clicked.connect(self.clear_markers)
        layout.addWidget(delete_button)

        layout.addStretch()

        self.marker_count = QLabel("Markers: 0")
        layout.addWidget(self.marker_count)

        self.dock.setWidget(sidebar)

        self.addDockWidget(Qt.LeftDockWidgetArea, self.dock)

    # ---------------- STATUS BAR ----------------

    def setup_statusbar(self):

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.zoom_label = QLabel("Zoom: 100%")
        self.status.addPermanentWidget(self.zoom_label)

        self.status.showMessage("Ready")

    # ---------------- MARKERS ----------------

    def add_marker(self, pos):

        size = self.marker_size

        marker = QGraphicsEllipseItem(
            QRectF(
                pos.x() - size / 2,
                pos.y() - size / 2,
                size,
                size
            )
        )

        marker.setBrush(QBrush(self.marker_color))
        marker.setPen(QPen(Qt.white, 1.5))
        marker.setZValue(10)

        marker.setFlag(
            QGraphicsEllipseItem.ItemIsSelectable
        )

        self.scene.addItem(marker)
        self.markers.append(marker)

        self.update_marker_count()

    def choose_color(self):

        color = QColorDialog.getColor(self.marker_color, self)

        if color.isValid():
            self.marker_color = color

            self.color_button.setStyleSheet(
                f"background-color: {color.name()};"
                "color: white; padding: 8px;"
            )

    def change_size(self, value):

        self.marker_size = value
        self.size_label.setText(f"Marker Size: {value}")

    def clear_markers(self):

        for marker in self.markers:
            self.scene.removeItem(marker)

        self.markers.clear()
        self.update_marker_count()

    def update_marker_count(self):

        self.marker_count.setText(
            f"Markers: {len(self.markers)}"
        )

    def toggle_add_mode(self):

        self.add_mode = not self.add_mode
        self.add_button.setChecked(self.add_mode)

        if self.add_mode:
            self.status.showMessage(
                "Add Marker Mode: Click on the map"
            )
            self.view.setDragMode(QGraphicsView.NoDrag)
        else:
            self.status.showMessage("Navigation Mode")
            self.view.setDragMode(
                QGraphicsView.ScrollHandDrag
            )

    # ---------------- ZOOM ----------------

    def zoom(self, factor):

        new_zoom = self.view.zoom_factor * factor

        if 0.1 <= new_zoom <= 10:
            self.view.scale(factor, factor)
            self.view.zoom_factor = new_zoom

        self.update_zoom_label()

    def fit_map(self):

        if self.pixmap_item:

            self.view.resetTransform()

            self.view.fitInView(
                self.pixmap_item,
                Qt.KeepAspectRatio
            )

            # Save the actual fitted zoom level
            self.view.zoom_factor = self.view.transform().m11()

            self.update_zoom_label()

    def reset_zoom(self):

        self.view.resetTransform()
        self.view.zoom_factor = 1.0
        self.fit_map()

    def update_zoom_label(self):

        if not hasattr(self, "zoom_label"):
            return

        value = self.view.zoom_factor * 100

        self.zoom_label.setText(
            f"Zoom: {value:.0f}%"
        )


    def toggle_sidebar(self):
        if self.dock.isVisible():
            self.dock.hide()
        else:
            self.dock.show()
    # ---------------- THEME ----------------

    def apply_theme(self):

        self.setStyleSheet("""
            QMainWindow {
                background-color: #171b26;
            }

            QWidget {
                background-color: #202635;
                color: #e6edf3;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QDockWidget {
                color: white;
                font-weight: bold;
            }

            QDockWidget::title {
                background: #252f40;
                padding: 10px;
            }

            QPushButton {
                background-color: #303d52;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #3b82f6;
            }

            QPushButton:checked {
                background-color: #2563eb;
            }

            QToolBar {
                background-color: #202635;
                border: none;
                spacing: 8px;
                padding: 8px;
            }

            QToolBar QToolButton {
                background-color: #303d52;
                color: white;
                padding: 8px;
                border-radius: 5px;
            }

            QToolBar QToolButton:hover {
                background-color: #3b82f6;
            }

            QStatusBar {
                background-color: #202635;
                color: #aab5c5;
            }

            QSlider::groove:horizontal {
                background: #3b475c;
                height: 5px;
            }

            QSlider::handle:horizontal {
                background: #3b82f6;
                width: 14px;
                margin: -5px 0;
                border-radius: 7px;
            }
        """)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setStyle("Fusion")

    viewer = MapViewer()
    viewer.show()

    sys.exit(app.exec_())
