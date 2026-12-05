init -100 python in gui:

    # 设计基准 1280x720，实际运行 1920x1080，所有排版尺寸按 1.5 倍换算。
    UI_SCALE = 1.5

    def scale(n):
        return int(round(n * UI_SCALE))

init 100 python in gui:

    if not renpy.mobile:
        from store import config

        import sys
        import os
        sys.path.insert(0, os.path.join(config.renpy_base, "launcher", "game"))

        from gui7.parameters import GuiParameters
        from gui7.images import ImageGenerator
        from gui7 import generate_gui

        p = GuiParameters(
            config.gamedir, config.gamedir,
            config.screen_width, config.screen_height,
            accent_color, "#000000", False, None,
            True, False, False, "gui")

        p.skip_backup = True

        generate_gui(p)

        _skip_backup = True
        _gui_images()
