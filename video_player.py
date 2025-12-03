import sys
import cv2
import pandas as pd
import numpy as np
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import pyqtgraph as pg

class SyncViewer(QWidget):
    def __init__(self, video_path, log_path):
        super().__init__()

        # Load log file
        self.df = self.load_log(log_path)

        # Load video
        self.cap = cv2.VideoCapture(video_path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.next_frame)

        # UI
        self.video_label = QLabel()
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, self.frame_count-1)
        self.slider.valueChanged.connect(self.slider_moved)

        # Graph
        self.graph = pg.PlotWidget()
        self.cursor_line = self.graph.addLine(x=0, pen='r')

        t = np.arange(len(self.df))
        self.graph.plot(t, self.df["heading"], pen='w')

        layout = QVBoxLayout()
        layout.addWidget(self.video_label)
        layout.addWidget(self.slider)
        layout.addWidget(self.graph)
        self.setLayout(layout)

        self.show()

        self.timer.start(int(1000 / self.fps))

    def load_log(self, path):
        rows = []
        with open(path,'r') as f:
            for line in f:
                if "=" in line:
                    parts = dict(p.split("=") for p in line.strip().split(","))
                    rows.append({k: float(v) for k,v in parts.items()})
        df = pd.DataFrame(rows)
        df["t"] = df.index / 10.0
        return df

    def next_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, _ = frame.shape
        img = QImage(frame.data, w, h, 3*w, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(img))

        frame_idx = int(self.cap.get(cv2.CAP_PROP_POS_FRAMES))
        self.slider.setValue(frame_idx)

        time_sec = frame_idx / self.fps
        closest_idx = (self.df["t"] - time_sec).abs().idxmin()
        self.cursor_line.setValue(closest_idx)

    def slider_moved(self, frame_idx):
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)

app = QApplication(sys.argv)
viewer = SyncViewer("video.mp4", "test.csv")
sys.exit(app.exec_())
