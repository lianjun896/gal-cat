################################################################################
## 界面补丁：历史记录 / 存档槽 / 设置
## 这些 style 在 screens.rpy 之后生效（init offset = 2）。
################################################################################

init offset = 2

## 历史记录 ####################################################################

style history_entry:
    xsize gui.scale(980)
    spacing gui.scale(4)
    padding (gui.scale(4), gui.scale(6), gui.scale(4), gui.scale(12))

style history_who:
    size gui.scale(17)
    color th.hair
    kerning 2.0

style history_what:
    size gui.scale(21)
    color th.cream
    line_spacing 6
    xsize gui.scale(900)

style history_window:
    xfill True
    ysize None
    background None

## 存档卡片 ####################################################################

style slot_button:
    background Frame(Solid("#101319b8"), 0, 0)
    hover_background Frame(Solid("#1a1f28f0"), 0, 0)
    padding (gui.scale(10), gui.scale(10), gui.scale(10), gui.scale(12))
    xsize gui.scale(282)
    ysize gui.scale(252)

style slot_shot_frame:
    background Frame(Solid("#05070bd9"), 0, 0)
    padding (2, 2, 2, 2)
    xalign 0.5

style slot_meta:
    spacing gui.scale(2)
    xfill True

style slot_time_text:
    size gui.scale(16)
    color th.hair
    xalign 0.0

style slot_name_text:
    size gui.scale(14)
    color "#9a938a"
    xalign 0.0

style page_button_text:
    size gui.scale(18)
    color "#8f8880"
    hover_color th.hair
    selected_color th.hair

style page_label_text:
    size gui.scale(20)
    color th.cream

## 设置界面 ####################################################################

style pref_label_text:
    size gui.scale(19)
    color th.hair
    kerning 3.0

style radio_button:
    padding (gui.scale(4), gui.scale(5), gui.scale(4), gui.scale(5))
    background None
    hover_background Frame(Solid("#e0a25e1a"), 0, 0)

style radio_button_text:
    size gui.scale(19)
    color "#b3aca2"
    hover_color th.cream
    selected_color th.hair

style check_button:
    padding (gui.scale(4), gui.scale(5), gui.scale(4), gui.scale(5))
    background None
    hover_background Frame(Solid("#e0a25e1a"), 0, 0)

style check_button_text:
    size gui.scale(19)
    color "#b3aca2"
    hover_color th.cream
    selected_color th.hair

style slider_slider:
    xsize gui.scale(330)

style slider_button_text:
    size gui.scale(16)
    color "#8f8880"
    hover_color th.hair

style mute_all_button_text:
    size gui.scale(17)
    color "#8f8880"
    hover_color th.hair

## 通用小件 ####################################################################

style gui_text:
    color th.cream

style label_text:
    color th.hair
    size gui.scale(20)
