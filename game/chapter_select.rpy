################################################################################
## 章节选择（回想）与界面补丁
################################################################################

## 章节选择 ####################################################################

screen chapter_select():

    tag menu

    use game_menu(_("Chapters"), scroll="viewport"):

        vbox:
            spacing gui.scale(6)

            text "已读过的章节可以直接跳回去。跳到较早的章节会重新开始这一段。":
                style "chapter_hint"

            null height gui.scale(10)

            for num, title in CHAPTERS:

                if num in persistent.seen_chapters:

                    button:
                        style "chapter_row"
                        action Start("chapter_%02d" % num)

                        hbox:
                            spacing gui.scale(14)
                            text ("%02d" % num) style "chapter_num_on"
                            text title style "chapter_row_text"

                else:

                    button:
                        style "chapter_row"
                        action NullAction()
                        sensitive False

                        hbox:
                            spacing gui.scale(14)
                            text ("%02d" % num) style "chapter_num_off"
                            text title style "chapter_row_text"

style chapter_hint is gui_text
style chapter_row is gui_button
style chapter_row_text is gui_button_text

style chapter_hint:
    size gui.scale(16)
    color "#8f8880"

style chapter_row:
    background None
    hover_background Frame(Solid("#e0a25e1f"), 0, 0)
    padding (12, 6, 12, 6)
    xfill True

style chapter_row_text:
    size gui.scale(19)
    color "#cfc7bb"
    hover_color th.cream

style chapter_num_on:
    size gui.scale(19)
    color th.hair
    min_width gui.scale(34)

style chapter_num_off:
    size gui.scale(19)
    color "#5f5850"
    min_width gui.scale(34)
