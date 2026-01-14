## Building the executable

The application depends on `imgui`, `glfw`, and `OpenGL` (plus the GLX platform plugin) at runtime, so they must be explicitly bundled when freezing. Build the distributable with:

```
uv run cxfreeze --script main.py --target-dir dist --packages=imgui,glfw,OpenGL,OpenGL.platform,OpenGL.platform.glx
```
