#!/usr/bin/python

import matplotlib.pyplot as plt
import time
from PIL import Image, ImageDraw, ImageFont

font35 = ImageFont.truetype('static/Cairo-Bold.ttf', 250)


class LiveImageDisplay:
    def __init__(self):
        plt.ion()
        self.fig, self.ax = plt.subplots()
        self.im = None
        self.ax.set_xticks([])
        self.ax.set_yticks([])

    def show(self, pil_image):
        if self.im is None:
            self.im = self.ax.imshow(pil_image)
        else:
            self.im.set_data(pil_image)

        self.fig.canvas.draw_idle()
        plt.pause(0.001)


display = LiveImageDisplay()
image = Image.new('1', (800, 480), 255)
draw = ImageDraw.Draw(image)
while (True):
    position = (400, 200)
    text = time.strftime('%M:%S')
    bbox = draw.textbbox(position, text, font=font35, anchor="mm")
    draw.rectangle(bbox, fill="red")
    draw.text(position, text, font=font35, fill="black", anchor="mm")

    display.show(image)
    # epd.display_Partial(epd.getbuffer(Himage))
    time.sleep(1)
