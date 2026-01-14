#!/usr/bin/env python
# -*- coding: utf-8 -*-

from __future__ import absolute_import
from typing import Tuple

import glfw
import imgui
import OpenGL.GL as GL
from imgui.integrations.glfw import GlfwRenderer


def main() -> None:
    size: Tuple[int, int] = (800, 600)

    if not glfw.init():
        raise SystemExit("Could not initialize GLFW")

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL.GL_TRUE)
    glfw.window_hint(glfw.RESIZABLE, GL.GL_TRUE)

    window = glfw.create_window(size[0], size[1], "pyimgui + GLFW", None, None)

    if not window:
        glfw.terminate()
        raise SystemExit("Could not create GLFW window")

    glfw.make_context_current(window)
    glfw.swap_interval(1)

    imgui.create_context()
    impl: GlfwRenderer = GlfwRenderer(window)

    io = imgui.get_io()
    framebuffer_width, framebuffer_height = glfw.get_framebuffer_size(window)
    io.display_size = framebuffer_width, framebuffer_height

    show_custom_window: bool = True

    try:
        while not glfw.window_should_close(window):
            glfw.poll_events()
            impl.process_inputs()

            framebuffer_width, framebuffer_height = glfw.get_framebuffer_size(window)
            io.display_size = framebuffer_width, framebuffer_height
            GL.glViewport(0, 0, framebuffer_width, framebuffer_height)

            imgui.new_frame()

            if imgui.begin_main_menu_bar():
                if imgui.begin_menu("File", True):
                    clicked_quit: bool
                    selected_quit: bool
                    clicked_quit, selected_quit = imgui.menu_item(
                        "Quit", "Cmd+Q", False, True
                    )

                    if clicked_quit:
                        glfw.set_window_should_close(window, True)

                    imgui.end_menu()
                imgui.end_main_menu_bar()

            imgui.show_test_window()

            if show_custom_window:
                is_expand: bool
                is_expand, show_custom_window = imgui.begin("Custom window", True)
                if is_expand:
                    imgui.text("Bar")
                    imgui.text_colored("Eggs", 0.2, 1.0, 0.0)
                imgui.end()

            # Clear the framebuffer before imgui draws
            GL.glClearColor(1, 1, 1, 1)
            GL.glClear(GL.GL_COLOR_BUFFER_BIT)
            imgui.render()
            impl.render(imgui.get_draw_data())

            glfw.swap_buffers(window)
    finally:
        impl.shutdown()
        glfw.terminate()


if __name__ == "__main__":
    main()
