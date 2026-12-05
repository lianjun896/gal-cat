init -100 python in gui:

    # 设计基准 1280x720，实际运行 1920x1080，所有排版尺寸按 1.5 倍换算。
    UI_SCALE = 1.5

    def scale(n):
        return int(round(n * UI_SCALE))

init 100 python in gui:

    # gui7 只存在于 Ren'Py SDK 的 launcher 目录中，打包后的发行版里没有这个目录。
    # 所以必须先判断目录是否存在：只有开发环境才自动生成 GUI 图片，
    # 发行版直接跳过（GUI 图片打包时已生成并放进 game/gui）。
    if not renpy.mobile:
        from store import config

        import sys
        import os

        _gui7_root = os.path.join(config.renpy_base, "launcher", "game")

        if os.path.isdir(os.path.join(_gui7_root, "gui7")):
            sys.path.insert(0, _gui7_root)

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
