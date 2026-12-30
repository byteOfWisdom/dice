import tomllib as toml
from matplotlib import pyplot as plt
import proto_control
from sys import argv
from copy import copy


class widget_handler:
    def __init__(self, axis, widget, command):
        self.axis = axis
        self.widget = widget
        self.command = command

    def assign_on_click(self):
        self.widget.on_clicked(lambda _: print(self.command))


class ppl_gui:
    default_width = 0.2
    default_height = 0.1
    default_padding = 0.01
    default_elem_per_line = 4

    def __init__(self, config):
        # plt.ion()
        self.cursor, self.line = 0, 0
        self.widgets = []
        self.fig, self.ax = plt.subplots()
        for elem in config["gui"]["elements"]:
            if elem == "//":
                self.cursor = 0
                self.line += 1
            elif config[elem]["type"] == "button":
                conf = copy(config[elem])
                rect = self.current_rect()
                widget_axis = self.fig.add_axes(rect)
                widget = plt.Button(widget_axis, conf["name"])
                self.widgets += [widget_handler(widget_axis, widget, conf["command"])]
                self.widgets[-1].assign_on_click()


    def current_rect(self):
        left_origin = self.default_padding + self.cursor * (self.default_width + self.default_padding)
        vertical_origin = self.default_padding + self.line * (self.default_height + self.default_padding)
        self.cursor += 1
        if self.cursor > self.default_elem_per_line:
            self.cursor = 0
            self.line += 1

        top = 1 - self.default_height - self.default_padding
        return (left_origin, top - vertical_origin, self.default_width, self.default_height)
        
                


if __name__ == "__main__":
    file = open(argv[1], "rb")
    config = toml.load(file)
    file.close()

    ui = ppl_gui(config)
    plt.show()
