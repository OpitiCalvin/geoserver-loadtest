import random
from app.spatial.models import ViewPort


class ViewportNavigator:
    def __init__(self, viewport, pan_distance=500):
        self.viewport = viewport
        self.pan_distance = pan_distance

    def pan(self):
        dx = random.choice([-1, 0, 1]) * self.pan_distance
        dy = random.choice([-1, 0, 1]) * self.pan_distance

        self.viewport.center_x += dx
        self.viewport.center_y += dy

        return self.viewport

    def zoom_in(self):
        self.viewport.zoom += 1
        return self.viewport

    def zoom_out(self):
        if self.viewport.zoom > 0:
            self.viewport.zoom -= 1
        return self.viewport