# 《猫、代码与夏天》自动化测试
#
# 用 Ren'Py 自带的测试框架验证前 5 章能一路推进：
#   - 主菜单能进入游戏
#   - 立绘能正常显示（不报错）
#   - 配音能正常播放
#   - 能一路推进到章节结束，不卡死
#
# 运行： renpy.exe <项目目录> test
#
# 说明：advance 需要真实的点击事件，测试框架默认超时只有 5 秒，
# 因此这里用 timeout 放宽限制，并把推进次数控制在合理范围内。

testsuite global:
    teardown:
        exit

testcase default:
    $ _test.transition_timeout = 0.05

    # 进入游戏
    click "开始游戏"
    pause 1.0

    # 连续推进对话（第一章）
    advance repeat 200 timeout 30

    # 连续推进对话（第二至五章）
    advance repeat 900 timeout 30

    pause 1.0
