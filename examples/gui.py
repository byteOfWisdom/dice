import tomllib as toml
from matplotlib import pyplot as plt
from matplotlib import widgets
import proto_control
from sys import argv
from time import sleep
import signal


class widget_handler:
    active = False
    on_run_func = lambda _: print("none existant on run func was called")

    def __init__(self, axis, widget, command=None):
        self.axis = axis
        self.widget = widget
        self.command = command
        self.data = None

    def assign_on_click(self):
        self.widget.on_clicked(lambda _: print(self.command))

    def on_run(self):
        if self.active:
            self.on_run_func(self)
        

def counter(w):
    w.data = 1 if not w.data else w.data + 1
    w.widget.set_val(w.data)


class ppl_gui:
    default_width = 0.2
    default_height = 0.1
    default_padding = 0.01
    default_elem_per_line = 4

    def __init__(self, config):
        plt.ion()
        self.cursor, self.line = 0, 0
        self.widgets = []
        self.fig, self.ax = plt.subplots()
        self.ax.cla()
        self.fig.clf()
        self.running = True
        for elem in config["gui"]["elements"]:
            if elem == "//":
                self.cursor = 0
                self.line += 1

            elif config[elem]["type"] == "button":
                conf = config[elem]
                rect = self.current_rect()
                widget_axis = self.fig.add_axes(rect)
                widget = plt.Button(widget_axis, conf["name"])
                self.widgets += [widget_handler(widget_axis, widget, conf["command"])]
                self.widgets[-1].assign_on_click()

            elif config[elem]["type"] == "display":
                conf = config[elem]
                rect = self.current_rect()
                widget_axis = self.fig.add_axes(rect)
                widget = widgets.TextBox(widget_axis, "display:")
                widget.set_val("no value yet")
                widget.set_active(False)
                self.widgets += [widget_handler(widget_axis, widget)]
                self.widgets[-1].active = True
                self.widgets[-1].on_run_func = counter


    def run(self):
        plt.pause(0.001)
        while self.running:
            self.fig.canvas.flush_events()
            for i in range(len(self.widgets)):
                self.widgets[i].on_run()
            self.fig.canvas.draw_idle()
            sleep(0.01)

                
    def current_rect(self):
        left_origin = self.default_padding + self.cursor * (self.default_width + self.default_padding)
        vertical_origin = self.default_padding + self.line * (self.default_height + self.default_padding)
        self.cursor += 1
        if self.cursor > self.default_elem_per_line:
            self.cursor = 0
            self.line += 1

        top = 1 - self.default_height - self.default_padding
        return (left_origin, top - vertical_origin, self.default_width, self.default_height)
        

    def current_rect_wide(self):
        if self.cursor + 3 > self.default_elem_per_line:
            self.cursor = 0
            self.line += 1

        left_origin = self.default_padding + self.cursor * (self.default_width + self.default_padding)
        vertical_origin = self.default_padding + self.line * (self.default_height + self.default_padding)
        self.cursor += 3

        top = 1 - self.default_height - self.default_padding
        return (left_origin, top - vertical_origin, self.default_width * 3  + 2 * self.default_padding, self.default_height)

    def stop(self, _, __):
        self.running = False
            
                

if __name__ == "__main__":
    file = open(argv[1], "rb")
    config = toml.load(file)
    file.close()

    ui = ppl_gui(config)
    signal.signal(signal.SIGINT, ui.stop)
    ui.run()
