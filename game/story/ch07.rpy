# 第07章 第一个 bug

label chapter_07:

    scene bg_home_desk

    "学会 `for` 之后的第三天，她写了人生第一个 bug。"

    "而这个 bug，差点烧掉我的风扇。"

    scene bg_home_desk

    "事情的经过是这样的。"

    scene bg_home_desk

    "那天下午四点，我在写一个给客户的脚本。"

    "她在旁边学她的。"

    "她的作业是：写一个程序，从 1 打印到 10。"

    "这个作业我布置了三天。"

    "第一天她连 `print` 的括号都漏了。"

    "第二天她终于打对了，但 `10` 写成了 `1O`（数字一和字母欧），报错，她查了二十分钟才发现。"

    "第三天——也就是今天——她终于打出了一段完全正确的代码。"

    scene bg_home_desk

    "五行。"

    "我站在她身后，看着那五行字。"

    scene bg_home_desk

    "for i in range(1, 11):"

    "    print(i)"

    scene bg_home_desk

    "我看了很久。"

    "久到她开始不安地扭动。"

    voice "audio/voice/yui_193.wav"
    yui "我、我写错了吗喵？"

    scene bg_home_desk

    mc "没有。"

    "我说。"

    mc "这是对的。"

    scene bg_home_desk

    "她的尾巴「唰」地竖了起来。"

    voice "audio/voice/yui_194.wav"
    yui "真的喵？！"

    scene bg_home_desk

    mc "真的。运行一下。"

    scene bg_home_desk

    "她按了运行。"

    "终端里，1 到 10 一行一行地打印出来。"

    scene bg_home_desk

    "她盯着屏幕。"

    "从第一行看到最后一行。"

    "然后她转过头看我。"

    "那双眼睛亮得吓人。"

    voice "audio/voice/yui_195.wav"
    yui "喵！全部都出来了喵！"

    scene bg_home_desk

    "她从椅子上蹦起来。"

    "又立刻坐下，因为她说好了要「认真」地学。"

    "但她的腿在桌子底下晃得厉害。"

    scene bg_home_desk

    mc "嗯，看到了。"

    "我想了想。"

    mc "现在我给你一个新作业。"

    scene bg_home_desk

    "她的耳朵立刻转向我。"

    voice "audio/voice/yui_196.wav"
    yui "欸喵？新作业喵？"

    scene bg_home_desk

    mc "写一个程序，打印 1 到 100。"

    scene bg_home_desk

    "她愣了一下。"

    "然后她低头看代码。"

    "手指放在键盘上。"

    show yui normal at right

    scene bg_home_desk

    voice "audio/voice/yui_197.wav"
    yui "是……是这个 11 吗喵？"

    scene bg_home_desk

    "我差点笑出来。"

    mc "对。"

    "她「哦」了一声，开始改。"

    scene bg_home_desk

    "三十秒后，她按了运行。"

    "1 到 100 打印出来了。"

    scene bg_home_desk

    "她盯着屏幕看了两秒。"

    "然后她转过头，表情有点奇怪。"

    voice "audio/voice/yui_198.wav"
    yui "就、就这样喵？"

    scene bg_home_desk

    mc "就这样。"

    "她的耳朵慢慢耷拉下去。"

    voice "audio/voice/yui_199.wav"
    yui "欸……优以为要写很多很多喵"

    scene bg_home_desk

    "我看着她那副「被骗了」的表情。"

    "决定给她上一课。"

    scene bg_home_desk

    mc "优。"

    mc "你知道你刚才改的那两行，是这个程序里最重要的部分吗？"

    scene bg_home_desk

    "她愣愣地看着我。"

    voice "audio/voice/yui_200.wav"
    yui "……最重要的部分？"

    scene bg_home_desk

    mc "你改了 `range(1, 11)` 里的那个 11。"

    "我指了指屏幕。"

    mc "这个数字决定了循环跑几次。"

    mc "1 到 10，和 1 到 100，程序的其他部分一个字都没变。"

    scene bg_home_desk

    "她盯着那行代码，眼睛慢慢睁大。"

    voice "audio/voice/yui_201.wav"
    yui "一个数字……决定它跑几次喵？"

    scene bg_home_desk

    mc "对。"

    "我顿了一下。"

    mc "这就是为什么程序员不喜欢别人乱改他们的代码。"

    voice "audio/voice/yui_202.wav"
    yui "为什么喵？"

    scene bg_home_desk

    mc "没有。我说的不是坏话。"

    "我想了想怎么解释。"

    scene bg_home_desk

    mc "这行代码，前面几章你写了三天。它现在是对的。"

    "她点点头。"

    mc "如果你以后想让它跑 1000 次，你就知道该改哪里。"

    "她认真地看着我，眼睛一眨不眨。"

    voice "audio/voice/yui_203.wav"
    yui "优记住了喵。"

    scene bg_home_desk

    "然后她做了一件事。"

    "她在代码下面新建了一行，用自己的话写了一行注释。"

    scene bg_home_desk

    "# 这个数字是次数，改它就变了"

    scene bg_home_desk

    "我看着那行注释。"

    "字迹歪歪扭扭，错字也有两个。"

    "但意思是对的。"

    scene bg_home_desk

    mc "写得很好。"

    "她的耳朵抖了一下。"

    voice "audio/voice/yui_204.wav"
    yui "……真的吗喵？"

    scene bg_home_desk

    mc "真的。"

    scene bg_home_desk

    "接下来的一个小时，她沉浸在改数字的快乐里。"

    "1 到 20。"

    "1 到 1000。"

    "1 到 10000。"

    "第三次运行的时候，终端刷了整整一分钟。"

    scene bg_home_desk

    "第四次，她把 `print(i)` 改成了 `print(i * i)`。"

    "屏幕上全是平方数。"

    scene bg_home_desk

    "然后她把上限改成了 100000。"

    scene bg_home_desk

    "我正在写我的代码，没注意。"

    scene bg_home_desk

    "大概过了二十秒，我才听见那个声音。"

    scene bg_home_desk

    "「嗡——」"

    "不是机柜风扇那种低沉的嗡。"

    "是尖的、细的、往上拔的那种。"

    scene bg_home_desk

    "我的椅子「咯噔」一下往后滑了半寸。"

    "——因为我脚边的地板在震。"

    scene bg_home_desk

    "我立刻站起来。"

    scene bg_home_desk

    "屏幕上的数字还在滚。"

    "1、4、9、16、25……"

    "而且越滚越快。"

    scene bg_home_desk

    "终端的 CPU 占用那一栏，是红色的 100％。"

    scene bg_home_desk

    mc "优！"

    "她吓了一跳。"

    voice "audio/voice/yui_205.wav"
    yui "欸喵？"

    scene bg_home_desk

    mc "停掉！"

    scene bg_home_desk

    "她手忙脚乱地在键盘上找。"

    "找了两秒。"

    "然后她一咬牙，按下了 `Ctrl + C`。"

    scene bg_home_desk

    "终端停了。"

    "风扇的尖啸慢慢降下来。"

    scene bg_home_desk

    "整个过程不到三秒。"

    scene bg_home_desk

    "但这三秒里，我的心跳大概是平时的两倍。"

    scene bg_home_desk

    "因为机柜是斜放在桌子下面的。"

    "而 CPU 满载六秒钟，在密闭机柜里的温度，足够让散热器进入保护。"

    "再高一点，就会触发降频。"

    "再高一点——"

    scene bg_home_desk

    "我伸手摸了一下机柜顶部。"

    "烫。"

    scene bg_home_desk

    "我深吸了一口气。"

    "然后我转过身，看着她。"

    scene bg_home_desk

    "她僵在椅子上。"

    "脸色发白。"

    "两只手放在键盘上，不敢动。"

    "耳朵压得死平。"

    show yui scared at right

    scene bg_home_desk

    voice "audio/voice/yui_206.wav"
    yui "对、对不起喵……"

    scene bg_home_desk

    "她的声音在抖。"

    "不是那种「我想撒娇」的抖。"

    "是那种「我闯了祸」的抖。"

    scene bg_home_desk

    "我看了她两秒。"

    "然后我在她旁边蹲下来，和她平视。"

    scene bg_home_desk

    mc "你知道你刚才做了什么吗？"

    "她摇头。"

    voice "audio/voice/yui_207.wav"
    yui "我……我做了什么喵？"

    scene bg_home_desk

    mc "你让电脑一直算，算到它受不了。"

    "她的眼眶一下就红了。"

    scene bg_home_desk

    mc "如果再晚两秒，它就会自己停下来保护自己。"

    "她愣愣地看着我。"

    voice "audio/voice/yui_208.wav"
    yui "它……它知道喵？"

    scene bg_home_desk

    mc "对。电脑不傻。它知道什么时候该停。"

    "她看着我，眼泪在眼眶里打转，但没掉下来。"

    scene bg_home_desk

    mc "但这是最后一道保险。正常情况下，不该让它走到那一步。"

    scene bg_home_desk

    "她低下头，看着自己的手。"

    voice "audio/voice/yui_098.wav"
    yui "……对不起喵"

    scene bg_home_desk

    mc "我知道。"

    "我伸手，把她的手从键盘上拿开。"

    "她的手在抖。"

    scene bg_home_desk

    mc "想看它变多是对的。"

    "她抬起头。"

    mc "但以后改数字之前，先想一下这个数字会有多大。"

    scene bg_home_desk

    voice "audio/voice/yui_209.wav"
    yui "呜……优不知道会这么大喵"

    scene bg_home_desk

    "她说完，眼泪掉下来了。"

    "就一颗。"

    "她赶紧用手背抹掉。"

    scene bg_home_desk

    "我看着她那副样子。"

    "心里那点残余的火气，消得干干净净。"

    scene bg_home_desk

    mc "优。"

    mc "你刚才做对了一件事。"

    "她抬起头。"

    scene bg_home_desk

    mc "你在我喊停之前，自己按了 Ctrl + C。"

    scene bg_home_desk

    "她愣了一下。"

    "然后她的眼睛慢慢睁大了。"

    voice "audio/voice/yui_210.wav"
    yui "优按对了喵？！"

    scene bg_home_desk

    mc "对。"

    "我伸手，揉了一下她的头。"

    scene bg_home_desk

    mc "很多新手第一次遇到这种情况，会慌到手都抖，键盘都找不到。"

    "她低下头。"

    voice "audio/voice/yui_211.wav"
    yui "……抖是正常的喵？"

    scene bg_home_desk

    mc "抖是正常的。"

    mc "但你没慌到做错事。这很了不起。"

    scene bg_home_desk

    "她抬起头。"

    "眼泪还挂在睫毛上。"

    "但她的嘴角已经开始往上弯了。"

    show yui smile at right

    voice "audio/voice/yui_212.wav"
    yui "太好了喵……优没做错喵"

    scene bg_home_desk

    mc "真的。"

    scene bg_home_desk

    "她吸了吸鼻子。"

    "然后她做了一个决定。"

    "她转回屏幕，把那个 `100000` 改成了 `100`。"

    "又在下面加了一行注释。"

    scene bg_home_desk

    "# 改之前要想一想这个数字有多大"

    scene bg_home_desk

    "我看着那行字，没说话。"

    scene bg_home_desk

    "那天晚上，我做了一件从来没做过的事。"

    "我给她买了一个二手的旧显示器，让她用。"

    "很小的一块，15 寸，分辨率低得可怜。"

    "但那是给她一个人的。"

    scene bg_home_desk

    "我把它放在我的桌子旁边。"

    "她坐在旁边的小凳子上（不是椅子了，是我自己用的那个折叠凳）。"

    scene bg_home_desk

    "从那天起，我们两个人并排坐着，面对两台机器。"

    "我写我的，她写她的。"

    "屏幕的亮度不一样。"

    "风扇的声音也不一样。"

    "但那种「一起在夜里做一件事」的感觉，是一样的。"

    scene bg_home_desk

    "有一天晚上凌晨两点，她忽然开口。"

    voice "audio/voice/yui_213.wav"
    yui "……优有话想问喵"

    mc "嗯。"

    voice "audio/voice/yui_214.wav"
    yui "优想学的东西，比现在多很多喵。可以吗喵？"

    scene bg_home_desk

    "我没有立刻回答。"

    "我看着她。"

    "她盯着自己的屏幕，但眼神是散的。"

    "手指放在键盘上，一个键都没按。"

    scene bg_home_desk

    mc "你想学多久？"

    "她想了很久。"

    voice "audio/voice/yui_215.wav"
    yui "……优不知道喵"

    "她转过头看我。"

    voice "audio/voice/yui_216.wav"
    yui "……但是优想一直写下去喵"

    scene bg_home_desk

    "她的眼睛在暗下来的房间里很亮。"

    show yui normal at right

    "我看着她。"

    "我在想一件很荒唐的事。"

    scene bg_home_desk

    "我今年二十七岁，靠写代码活着。"

    "如果她真的能学下去，那三五年之后，她能写出什么东西？"

    scene bg_home_desk

    "我算不出来。"

    "但有一件事我能算出来。"

    scene bg_home_desk

    "在那个瞬间，在这个凌晨两点的房间里，她不是在「被施舍」。"

    "她在「选择」。"

    "对一个连「家」都不记得、连自己名字都不确定的人来说——"

    "「选择一直学下去」，这件事本身就已经很了不起。"

    scene bg_home_desk

    mc "可以。"

    "我说。"

    mc "想学多久都可以。"

    scene bg_home_desk

    "她的尾巴在椅子后面甩了一下。"

    "然后她转回屏幕，把手放回键盘。"

    "十秒后，她又开始敲了。"

    scene bg_home_desk

    "我看着她的背影。"

    "然后我也转回了我的屏幕。"

    scene black

    "又过了三个星期。"

    scene black

    "她写出了第一个真正属于自己的程序。"

    scene black

    "不是从书上抄的。"

    "不是照着我写的改的。"

    "是她自己想出来的。"

    scene black

    "一个记录猫粮消耗量的小程序。"

    scene black

    "她养的那只叫「小黑」的猫——"

    "关于这只猫的来历，我到现在也没完全搞清楚。"

    "只知道某天早上醒来，它就蹲在门口，看着我。"

    "当时它才巴掌大，眼睛都睁不开。"

    scene black

    "而那个程序，是她给小黑做的。"

    scene black

    "「你喂了多少，喂了什么，什么时候喂的。」"

    "一个只有她自己看得懂的表格。"

    scene black

    "她第一次运行它的时候，我就在旁边。"

    scene black

    "她填了一行数据，屏幕上多了一行记录。"

    scene black

    "她盯着那行记录看了很久。"

    scene black

    voice "audio/voice/yui_217.wav"
    yui "……优在照顾它了喵"

    scene black

    "她说这句话的时候，声音很轻。"

    "但不是给我听的。"

    "是给她自己听的。"

    return
