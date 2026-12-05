################################################################################
## 《猫、代码与夏天》界面主题
## 暖色 / 纸感 / 低对比，对话区做成深色卡片，导航用细线，不抢画面。
################################################################################

init offset = 1

## 调色板 ######################################################################

define th.ink = "#0a0c11"
define th.panel = "#0b0e14e6"
define th.panel_solid = "#0b0e14"
define th.hair = "#e0a25e"
define th.hair_soft = "#e0a25e66"
define th.cream = "#f4efe7"
define th.dim = "#8f8880"
define th.tag_text = "#1a1208"
define th.shadow = "#00000099"

## 字体 ########################################################################

## 名字用稍粗的字重，正文用常规。

init python:

    def _th_panel(alpha=None):
        """对话卡片的底：一块半透明深色，上缘一条暖色细线。"""
        col = th_panel if alpha is None else alpha
        return Frame(Solid(col), 0, 0)

    def _th_roundfill(color, pad=0):
        return Frame(Solid(color), pad, 0)


## 主菜单背景 ##################################################################
## 用专门的一张图，不走 gui7 自动生成的那张渐变（那张每次启动都会被重写）。
## 换成成品：把 1920x1080 的图覆盖到 game/images/bg/main_menu_art.png 即可。

init 2 python:
    gui.main_menu_background = "images/bg/main_menu_art.png"

## 对话窗口 ####################################################################

style window:
    background Frame(Solid(th.panel), 0, 0)
    ysize gui.textbox_height
    xfill True
    yalign 1.0

style namebox:
    background Frame(Solid(th.hair), 0, 0)
    padding (18, 5, 18, 5)
    xpos gui.name_xpos
    ypos gui.name_ypos
    xanchor 0.0

style say_label:
    color th.tag_text
    outlines []
    size gui.name_text_size
    kerning 1.0

style say_dialogue:
    color th.cream
    size gui.text_size
    line_spacing 6
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    outlines [(1, th.shadow, 0, 0)]

## 选项按钮 ####################################################################

style choice_button:
    background Frame(Solid("#12151cd9"), 0, 0)
    hover_background Frame(Solid("#1b2029f2"), 0, 0)
    padding (28, 14, 28, 14)
    xsize gui.choice_button_width

style choice_button_text:
    color "#cfc7bb"
    hover_color th.hair
    size gui.text_size
    xalign 0.5
    text_align 0.5

style choice_vbox:
    spacing gui.scale(18)
    xalign 0.5
    ypos gui.scale(300)
    yanchor 0.5

## 快捷菜单 ####################################################################

style quick_menu:
    background Frame(Solid("#080a0ea8"), 0, 0)
    padding (16, 6, 16, 6)
    spacing 2
    xalign 0.5
    yalign 1.0
    yoffset -2

style quick_button:
    background None
    padding (12, 2, 12, 2)

style quick_button_text:
    size gui.scale(15)
    color "#8e877e"
    hover_color th.hair
    selected_color th.hair
    insensitive_color "#4a4640"

## 主菜单 ######################################################################

style main_menu_vbox:
    xalign 0.0
    xoffset gui.scale(96)
    yalign 0.0
    yoffset gui.scale(104)
    xmaximum gui.scale(360)
    spacing 4

style main_menu_title:
    size gui.title_text_size
    color th.cream
    kerning 4.0
    outlines [(2, th.shadow, 0, 0)]

style main_menu_version:
    size gui.scale(15)
    color th.dim
    kerning 2.0

style main_menu_frame:
    xsize gui.scale(430)
    yfill True
    background Frame(Solid("#07091099"), 0, 0)

## 导航 ########################################################################

style navigation_button:
    padding (22, 7, 22, 7)
    xsize gui.scale(300)
    background None
    hover_background Frame(Solid("#e0a25e1f"), 0, 0)

style navigation_button_text:
    size gui.scale(23)
    color th.dim
    hover_color th.hair
    selected_color th.hair
    kerning 2.0
    xalign 0.0

## 游戏菜单侧栏 ################################################################

style game_menu_navigation_frame:
    background Frame(Solid("#080a0fd9"), 0, 0)

style game_menu_label_text:
    color th.hair
    size gui.scale(30)
    kerning 3.0

style return_button:
    padding (22, 7, 22, 7)
    background None
    hover_background Frame(Solid("#e0a25e1f"), 0, 0)

## 存档槽 ######################################################################

style slot_button:
    background Frame(Solid("#101319b3"), 0, 0)
    hover_background Frame(Solid("#1b2029f0"), 0, 0)

style slot_button_text:
    color "#b3aca2"
    hover_color th.hair
    selected_color th.cream

## 文本输入 ####################################################################

style input_prompt:
    color th.hair
    size gui.text_size

## 章节卡片 ####################################################################

transform th_card_in:
    alpha 0.0
    yoffset 14
    ease 0.5 alpha 1.0 yoffset 0

transform th_card_out:
    ease 0.6 alpha 0.0

screen chapter_card(title):
    zorder 90
    style_prefix "th_card"

    frame at th_card_in:
        style "th_card_frame"
        xalign 0.5
        yalign 0.42
        text title style "th_card_text"

    timer 2.8 action Hide("chapter_card")

style th_card_frame:
    background Frame(Solid("#0a0c11c4"), 0, 0)
    padding (44, 20, 44, 20)

style th_card_text:
    color th.cream
    size gui.scale(34)
    kerning 6.0
    xalign 0.5

init python:

    if persistent.seen_chapters is None:
        persistent.seen_chapters = set()

    def chapter_card(num, title):
        try:
            persistent.seen_chapters.add(int(num))
        except Exception:
            pass
        renpy.show_screen("chapter_card", title=title)
