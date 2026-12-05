# 立绘（角色 sprite）定义
#
# 立绘文件位于 game/images/sprite/<角色>/<表情>.png
# Ren'Py 默认只扫描 images/ 根目录下的文件，故在此显式声明。
#
# 尺寸口径：
#   屏幕 1920x1080（见 game/gui.rpy 的 gui.init、game/guisupport.rpy 的 UI_SCALE）
#   立绘素材 1350x2100（透明 PNG），但这里不写死，按文件实际高度换算，
#   所以 900x1400 的占位图和 1350x2100 的成品都能摆对位置。
#
# 统一做两件事：
#   1. zoom 按「视觉高度 = 屏幕高度 92%」反算，换图不会变大变小；
#   2. yanchor / ypos 钉在画面底部，脚踩地、头顶留空。
# 横向位置由剧本里的 at right / left / center 决定，这里不碰 x。

init -5 python:

    SPRITE_EXPRS = [
        "normal", "smile", "shy", "sad", "surprise", "sleep",
        "angry", "blank", "cry", "worried", "scared",
    ]

    # 立绘视觉高度占屏幕高度的比例
    SPRITE_HEIGHT_RATIO = 0.88


init -4 python:

    for _e in SPRITE_EXPRS:

        _path = "images/sprite/yui/%s.png" % _e

        try:
            _w, _h = renpy.image_size(_path)
            _zoom = (config.screen_height * SPRITE_HEIGHT_RATIO) / float(_h)
        except Exception:
            _zoom = 1.0

        renpy.image(("yui", _e), Transform(_path, zoom=_zoom, yanchor=1.0, ypos=0.965))
