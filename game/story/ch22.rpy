# 第22章 变量的形状
label chapter_22:

    scene bg_home_desk

    "那天下午三点四十七分，我在改一个客户的脚本。"

    "脚本是三个月前写的，功能很简单：每天读一次库存表，把缺货的东西挑出来。"

    "现在它坏了。"

    "坏的原因不复杂——同一段代码里，我把一个名字用了两次。"

    "第一次它装的是仓库编号。"

    "第二次我让它装了商品编号。"

    "于是它先算了仓库，又把自己覆盖成商品，最后交出去的数字既不是仓库也不是商品。"

    "客户发来的邮件只有六个字：「数据不对，急。」"

    "后面跟了三个感叹号。"

    "我盯着那几行看了二十分钟。"

    "改起来只要三十秒。"

    "难的是承认这三十秒是我三个月前欠下的。"

    scene bg_home_desk

    "她在旁边的小凳子上坐着。"

    show yui normal at right

    "那张凳子比我的椅子矮十四厘米，所以她看屏幕的时候要稍微抬一点下巴。"

    "显示器是十五寸的，二手，分辨率低到字有毛边。"

    "但她从来不看我的屏幕。"

    "这是她自己定的规矩，叫「不许偷学」。"

    "虽然她平均每十分钟偷看一次。"

    scene bg_home_desk

    "我把那几行删了，重新敲了两个名字。"

    "一个叫 stock_id。"

    "一个叫 goods_id。"

    "敲完，运行，数据对了。"

    "我把这两个名字写在便签上，贴在显示器边框，用胶带压了两道。"

    scene bg_home_desk

    "「咔哒」一声，她的凳子往我这边挪了一点。"

    "又一声，再挪一点。"

    "挪到两个人的膝盖几乎碰上，她才停。"

    voice "audio/voice/yui_835.wav"
    yui "……你刚才为什么要把那个名字删掉喵"

    mc "因为它装了两样东西。"

    voice "audio/voice/yui_836.wav"
    yui "装东西喵？"

    "她的耳朵往前倾了一个很小的角度。"

    "那种角度我认识，是她准备认真听的时候。"

    scene bg_home_desk

    mc "你今天学什么？"

    voice "audio/voice/yui_837.wav"
    yui "……优还没有学喵"

    mc "那正好。今天讲变量。"

    voice "audio/voice/yui_838.wav"
    yui "变量喵？"

    mc "就是盒子。"

    "我把椅子转过来，从抽屉里抽出一张 A4 纸，对折，撕成两半。"

    "一半给她，一半留在我手里。"

    "笔是她那四支里的一支，红色，笔帽已经咬得有点变形。"

    scene bg_home_desk

    "我在纸上画了一个方框。"

    "方框里面写了一个数字：3。"

    "方框外面，我画了一条线，线上写了一个名字：cat_food。"

    mc "这是盒子。"

    mc "方框是盒子本身，里面装的东西叫值，外面这个标签叫名字。"

    "她盯着那张纸看。"

    voice "audio/voice/yui_839.wav"
    yui "……盒子有一个名字喵"

    mc "对。"

    mc "你在程序里写这个名字，程序就知道你说的是这个盒子。"

    scene bg_home_desk

    "她伸出手，指尖在纸上的方框边缘按了按。"

    "按得很轻，像在确认那张纸是不是只有一层。"

    voice "audio/voice/yui_840.wav"
    yui "这个盒子是什么做的喵"

    mc "电脑里面的地方。"

    voice "audio/voice/yui_841.wav"
    yui "……地方喵？"

    "这个问题有点超出我今天想讲的范围。"

    "我想了三秒，决定不骗她。"

    scene bg_home_desk

    mc "内存。一排格子，每个格子有编号。"

    mc "你给一个格子起名字，那个格子就变成你的盒子。"

    voice "audio/voice/yui_842.wav"
    yui "格子是空的喵？"

    mc "本来是空的。或者本来是别人的剩饭。"

    "她的耳朵抖了一下。"

    voice "audio/voice/yui_843.wav"
    yui "剩饭喵？！"

    mc "打个比方。里面的旧数据没被清掉，只是没人管它了。"

    mc "所以你新开的盒子，里面可能是零，也可能是上次谁留下的东西。"

    "她低头看自己的手。"

    voice "audio/voice/yui_844.wav"
    yui "……那优的盒子里有剩饭喵"

    mc "你还没有盒子。"

    mc "盒子是你自己开的，开的时候你才决定里面放什么。"

    scene bg_home_desk

    "她把那张纸拿起来，举到眼前，离鼻尖大概十厘米。"

    "看了很久。"

    show yui blank at right

    voice "audio/voice/yui_845.wav"
    yui "盒子会不会满喵"

    "这个问题我没想到。"

    mc "会。也不会。"

    voice "audio/voice/yui_846.wav"
    yui "……两个都是喵？"

    scene bg_home_desk

    mc "数字的盒子不会满。你放一个很大的数进去，它就自己变大。"

    mc "但有些盒子会满。比如只能装八位数的盒子，你塞第九位进去，它会从零重新开始。"

    voice "audio/voice/yui_847.wav"
    yui "重新开始喵？"

    mc "比如装到两千五百五十五，再加一，变成零。"

    "她的尾巴停住了。"

    voice "audio/voice/yui_848.wav"
    yui "那里面原来的东西呢喵"

    mc "被挤掉了。挤掉的时候不会有声音。"

    scene bg_home_desk

    "她沉默了一会儿。"

    show yui worried at right

    voice "audio/voice/yui_849.wav"
    yui "……那很可怕喵"

    mc "所以程序员会先算好上限定在哪里。"

    mc "算错了，就会在某个没人看着的凌晨，突然变成零。"

    voice "audio/voice/yui_850.wav"
    yui "你算错过吗喵"

    mc "算错过。"

    mc "那次赔了客户一千二百块。"

    scene bg_home_desk

    "她「哦」了一声，把那张纸放下，然后站起来。"

    "椅子腿在地板上刮出一声。"

    "她跑出去了。"

    scene bg_home_kitchen

    "厨房里传来碗柜打开又关上的声音，瓷器互相碰了一下。"

    "然后是拖鞋踩过走廊的啪嗒声。"

    scene bg_home_desk

    "她回来了。"

    "手里端着一只白碗。"

    "碗里没有东西，很干净，碗沿上还有一圈水没有擦干。"

    "她把碗放在我们两个人中间，放得很正，正对着我的键盘。"

    voice "audio/voice/yui_851.wav"
    yui "这个也是盒子喵"

    mc "是容器。"

    voice "audio/voice/yui_852.wav"
    yui "不一样喵？"

    scene bg_home_desk

    mc "碗是碗。它有形状，有重量，你能把它端起来。"

    mc "盒子是名字。你不能把名字端起来。"

    "她伸手把碗端起来，又放下。"

    "然后看着我，眼神很认真。"

    voice "audio/voice/yui_853.wav"
    yui "碗不知道自己装了什么喵"

    mc "对。盒子知道。"

    voice "audio/voice/yui_854.wav"
    yui "盒子会说话喵？！"

    mc "你叫它名字，它就把里面的东西给你看。"

    scene bg_home_desk

    "我把她的键盘拉过来，打开终端。"

    "然后我敲了两行。"

    "cat_food = 3"

    "print(cat_food)"

    mc "第一行是往盒子里放东西。第二行是看盒子里有什么。"

    "她把手放在键盘上，肩膀往前压了一点，眼睛离屏幕二十厘米。"

    "那个距离她学了一个月才稳定下来。"

    "以前她离屏幕八厘米，鼻子几乎贴上去。"

    scene bg_home_desk

    "她按了回车。"

    "屏幕上出来一个数字。"

    "3。"

    "她整个人往后靠了一点。"

    voice "audio/voice/yui_855.wav"
    yui "……它记住了喵"

    mc "它只是放在那儿。"

    mc "你放什么，它就一直是什么，直到你换掉它。"

    scene bg_home_desk

    "她想了想，又敲了一行。"

    "cat_food = 4"

    "print(cat_food)"

    "她按了回车。"

    "屏幕上出来一个 4。"

    "她盯着那个 4。"

    "这次没有声音。"

    "她的耳朵慢慢往后压了一点，压到一半又停住。"

    show yui blank at right

    voice "audio/voice/yui_856.wav"
    yui "……3 去哪里了喵"

    mc "被换掉了。"

    voice "audio/voice/yui_857.wav"
    yui "扔掉了喵"

    mc "换掉了。"

    voice "audio/voice/yui_858.wav"
    yui "这两个有区别喵"

    scene bg_home_desk

    "这个问题问得很好。"

    "好到我得停下来，认真想一下怎么答。"

    mc "有区别。"

    mc "扔掉，是那个盒子没有了。"

    mc "换掉，是盒子还在，标签还在，只是里面换了个东西。"

    voice "audio/voice/yui_859.wav"
    yui "那 3 呢喵"

    mc "如果没人把它放到别的地方，就没了。"

    "她低下头。"

    "手指在桌面上敲了两下，很轻。"

    show yui worried at right

    voice "audio/voice/yui_860.wav"
    yui "……优不想被换掉喵"

    scene bg_home_desk

    "她说这句话的时候声音很小。"

    "小到刚好能被键盘声盖过去。"

    "我没有马上接。"

    mc "那你就别让谁随便改你的名字。"

    voice "audio/voice/yui_861.wav"
    yui "……没有人会改优的名字喵"

    mc "我不会。"

    "她抬起头看了我一眼。"

    "看了一秒，又低下去，继续看屏幕。"

    "但她的尾巴在我椅子腿上扫了一下。"

    "就一下。"

    scene bg_home_desk

    mc "继续。"

    mc "盒子不光能装数字，还能装字。"

    voice "audio/voice/yui_862.wav"
    yui "装字喵？"

    mc "嗯。装字的时候要加引号，不然程序会以为你在说一个名字。"

    scene bg_home_desk

    "我在纸上写：name = '优'"

    "她照着敲。"

    "敲到那个单引号的时候，她按了两次，第一次按成了逗号。"

    "她自己发现了，退回去改掉。"

    "然后她运行。"

    "屏幕上出来一个字。"

    "优。"

    scene bg_home_desk

    "她盯着那个字看了很久。"

    "比刚才看那个 4 的时候久得多。"

    voice "audio/voice/yui_863.wav"
    yui "……盒子里有一个优喵"

    mc "盒子里有一个「优」字。"

    voice "audio/voice/yui_864.wav"
    yui "有什么不一样喵"

    scene bg_home_desk

    "我把椅子往后靠了一点。"

    mc "盒子里装的是那个字，不是你。"

    "她把手抬起来，放在自己胸口，很轻地按了一下。"

    voice "audio/voice/yui_865.wav"
    yui "……那优在哪里喵"

    scene bg_home_desk

    "屋子里安静了几秒。"

    "机柜的风扇在客厅那头转着，很稳。"

    "这个问题我没有答案，而且我很清楚，如果我随口给一个，她能记一年。"

    mc "不知道。"

    mc "这个不在今天的内容里。"

    "她看了我一会儿，点点头。"

    voice "audio/voice/yui_866.wav"
    yui "……那以后讲喵"

    mc "以后讲。"

    scene bg_home_desk

    "我又在纸上画了一个方框。"

    "里面写了 3。"

    "外面写了一个标签：food。"

    "然后我在旁边画了第二个标签，写的还是 food。"

    "两条线都连着同一个方框。"

    mc "盒子上可以贴两个标签。"

    voice "audio/voice/yui_867.wav"
    yui "……两个名字，一个盒子喵"

    mc "对。"

    mc "你改一个，另一个也跟着变。"

    "她盯着那张纸。"

    "眼睛在两个标签之间来回走了三趟。"

    voice "audio/voice/yui_868.wav"
    yui "……它们是一起的喵"

    mc "它们是同一个。"

    scene bg_home_desk

    voice "audio/voice/yui_869.wav"
    yui "那它会不会分不清哪个是真的喵"

    mc "没有真的假的。两个名字一样重。"

    voice "audio/voice/yui_870.wav"
    yui "……那如果一个名字不用了呢喵"

    mc "另一个还在。"

    mc "盒子也还在。"

    "她点点头，把这张纸也画进了本子。"

    "她画得很费劲，两个标签的线拉得很长，一直拉到纸的边上。"

    "画完，她想了想，又加了一条注释，写得很小：两个名字，一个盒子。"

    scene bg_home_desk

    "然后她打开编辑器，新建了一个文件。"

    "开始敲。"

    "a = 1"

    "a = 2"

    "a = 3"

    "一直敲到 a = 10。"

    "敲完，她把屏幕转过来给我看。"

    voice "audio/voice/yui_871.wav"
    yui "优开了十个盒子喵"

    "我看了两秒。"

    mc "一个。"

    "她的耳朵支起来，又塌下去。"

    voice "audio/voice/yui_872.wav"
    yui "……十个喵"

    mc "一个盒子，被放了十次。"

    scene bg_home_desk

    voice "audio/voice/yui_873.wav"
    yui "因为名字一样喵？"

    mc "因为名字一样。"

    "她低下头，重新看那段代码。"

    "手指在屏幕上从上往下划过去，划得很慢。"

    voice "audio/voice/yui_874.wav"
    yui "……那现在里面是几喵"

    mc "十。"

    voice "audio/voice/yui_875.wav"
    yui "前面的呢喵"

    mc "被换掉了。"

    mc "每一次都是同一次。"

    scene bg_home_desk

    "她坐了一会儿。"

    "尾巴垂在椅子腿旁边，一动都不动。"

    voice "audio/voice/yui_876.wav"
    yui "……优以为多开几个就安全了喵"

    mc "安全是另一回事。"

    mc "要留住旧的，得给它们不同的名字，或者把它们放到别的地方。"

    voice "audio/voice/yui_877.wav"
    yui "不同的名字喵"

    mc "a1、a2、a3。"

    scene bg_home_desk

    "她试了一遍。"

    "这次屏幕上十个数字都还在。"

    "她盯着看了一会儿，把那十个盒子画到本子上。"

    "画的时候很慢，每一个都换了不同的标签名。"

    "画到第七个，她停下来，回头看了一眼那段还留在屏幕上的代码。"

    voice "audio/voice/yui_878.wav"
    yui "……优改对了喵"

    mc "改对了。"

    "她把笔盖上，盖得很用力，发出一声「啪」。"

    scene bg_home_desk

    "我把那张画了方框的纸翻过来，在背面画了第二个东西。"

    "一个方框，外面写着一个问句的形状：如果。"

    mc "接下来是 if。"

    voice "audio/voice/yui_879.wav"
    yui "if 是如果喵"

    mc "你知道这个词。"

    voice "audio/voice/yui_880.wav"
    yui "……优在书上见过喵"

    mc "那你知道它干什么用吗。"

    "她想了一会儿，摇头。"

    scene bg_home_desk

    mc "if 是给程序装一个岔路口。"

    mc "前面有一件事，可能是真的，也可能是假的。"

    mc "真的就走一条路，假的就走另一条。"

    voice "audio/voice/yui_881.wav"
    yui "……像红绿灯喵"

    mc "像。"

    mc "只不过灯是你自己画的。"

    scene bg_home_desk

    "我在纸上写了三行。"

    "bowl = 'empty'"

    "if bowl == 'empty':"

    "    print('喵')"

    "她凑过来，鼻尖离纸十五厘米。"

    "手指在纸上从左到右划过去。"

    voice "audio/voice/yui_882.wav"
    yui "如果……碗……是空的……就……喵"

    "她抬起头。"

    voice "audio/voice/yui_883.wav"
    yui "这个优会喵！"

    mc "那就写。"

    scene bg_home_desk

    "她敲得很快。"

    "第一行没有问题。"

    "第二行她写成了 if bowl = 'empty':"

    "然后按了回车。"

    "终端红了一行。"

    scene bg_home_desk

    "SyntaxError。"

    "她愣住了。"

    voice "audio/voice/yui_884.wav"
    yui "……优写错了喵"

    mc "嗯。你知道错在哪吗。"

    "她盯着那行红色的字看了很久。"

    "然后摇头。"

    scene bg_home_desk

    mc "你少写了一个等号。"

    mc "一个等号是往里放。"

    mc "两个等号是问它是不是。"

    voice "audio/voice/yui_885.wav"
    yui "……问喵？"

    mc "对。一个是动作，一个是问题。"

    "她在纸上把两个写法并排写下来。"

    "写的时候嘴里念了一句什么，我没听清。"

    "然后她回去改，改成两个等号。"

    "回车。"

    scene bg_home_desk

    "终端里出来一个字。"

    "喵。"

    scene bg_home_desk

    "她「啊」了一声。"

    "很轻的一声，像被烫了一下。"

    "然后她转过头看我，眼睛亮得不太正常。"

    show yui smile at right

    voice "audio/voice/yui_886.wav"
    yui "它喵了喵！"

    mc "嗯。它喵了。"

    voice "audio/voice/yui_887.wav"
    yui "优写的程序，它喵了喵！"

    "她的尾巴在椅子后面甩了两下，扫到了我的小腿。"

    "她自己没发现。"

    scene bg_home_desk

    "然后她把那行改掉了。"

    "bowl = 'full'"

    "回车。"

    "终端什么都没有。"

    "她把头歪了一下，又坐正。"

    "又按了一次回车。"

    "还是没有。"

    scene bg_home_desk

    show yui sad at right

    voice "audio/voice/yui_888.wav"
    yui "……喵没了喵"

    mc "碗不是空的。"

    voice "audio/voice/yui_889.wav"
    yui "可是优想让它喵喵"

    mc "那你就把碗弄空。"

    "她愣了一下。"

    "然后她伸手，把桌上那只白碗端起来，看了看碗底。"

    "碗底是干的。"

    "她想了两秒，站起来跑了。"

    scene bg_home_kitchen

    "水龙头响了一下。"

    "然后是她跑回来的声音，脚步很急，水在碗里晃，泼出来一点，落在走廊的地板上。"

    scene bg_home_desk

    "她把碗放在桌上，碗里装了大半碗水。"

    "然后她按了回车。"

    "终端没有反应。"

    "她看着屏幕，又看看碗，眉毛皱起来。"

    scene bg_home_desk

    mc "程序不知道碗里有水。"

    voice "audio/voice/yui_890.wav"
    yui "……它看不见喵"

    mc "它只看见盒子里写的字。"

    mc "你写的是 full，它就认为碗是满的。"

    "她盯着那行 bowl = 'full'。"

    "然后她把碗端起来，走到窗边，把水倒了。"

    "倒得很干净，倒完还把碗甩了两下。"

    scene bg_home_desk

    "她把空碗放回桌上，回来，坐下。"

    "然后她把那行改成 'empty'。"

    "回车。"

    "喵。"

    scene bg_home_desk

    "她整个人瘫回椅子里。"

    "两只手垂在身侧，仰着头看天花板。"

    voice "audio/voice/yui_891.wav"
    yui "……原来是优自己让它满的喵"

    "我没有说话。"

    "这句话她自己说出来的，比我讲十分钟有用。"

    scene bg_home_desk

    "接下来的四十分钟，她在两种状态之间来回切。"

    "把盒子改成 empty，运行，喵。"

    "改成 full，运行，安静。"

    "改成 empty，运行，喵。"

    "我数到第十一次就不数了。"

    "她每按一次回车之前，都会先看一眼那只碗。"

    "碗是空的。"

    "但程序听的不是碗。"

    scene bg_home_desk

    "六点十分，她停下来。"

    "手从键盘上拿开，放在膝盖上。"

    voice "audio/voice/yui_892.wav"
    yui "……优有一个问题喵"

    mc "说。"

    voice "audio/voice/yui_893.wav"
    yui "如果优想让碗一直是空的，那优要一直改喵"

    scene bg_home_desk

    "这个问题让我笑了一下。"

    mc "不用。"

    mc "下一件事就是解决这个的。"

    voice "audio/voice/yui_894.wav"
    yui "……循环喵？"

    mc "循环。"

    mc "做很多次。"

    scene bg_home_desk

    "她的耳朵动了一下。"

    voice "audio/voice/yui_895.wav"
    yui "优学过循环喵"

    mc "学过。"

    mc "但今天讲循环里面那个盒子。"

    "我敲了四行。"

    "for i in range(1, 6):"

    "    print(i)"

    "她看了一眼，就把手放上去了。"

    "这次她一个字都没写错。"

    "回车。"

    scene bg_home_desk

    "屏幕上出来五个数字。"

    "1"

    "2"

    "3"

    "4"

    "5"

    "她盯着那个 5。"

    voice "audio/voice/yui_896.wav"
    yui "……没有 6 喵"

    mc "range 数到 6 之前就停了。"

    voice "audio/voice/yui_897.wav"
    yui "为什么喵"

    mc "它就是这么定的。"

    "她想了一会儿。"

    voice "audio/voice/yui_898.wav"
    yui "……像数碗喵。数到第五个就不数了喵"

    mc "对。"

    scene bg_home_desk

    mc "现在看 i。"

    mc "i 也是一个盒子。"

    voice "audio/voice/yui_899.wav"
    yui "……哪里喵"

    mc "循环每跑一次，就往 i 里放一个新数字。"

    "我把原来那四行加了一行。"

    "for i in range(1, 6):"

    "    print(i)"

    "    print(i * 10)"

    "回车。"

    scene bg_home_desk

    "屏幕上出来十行。"

    "1"

    "10"

    "2"

    "20"

    "3"

    "30"

    "4"

    "40"

    "5"

    "50"

    scene bg_home_desk

    "她盯着那十行看了半分钟。"

    "然后她伸手，用食指在屏幕上点了点那个 1，又点了点下面那个 10。"

    voice "audio/voice/yui_900.wav"
    yui "……盒子被换了很多次喵"

    mc "五次。"

    voice "audio/voice/yui_901.wav"
    yui "换了五次，每次都装一个新的喵"

    mc "对。"

    mc "所以循环里的盒子，每一轮都是临时的。"

    "她想了想。"

    voice "audio/voice/yui_902.wav"
    yui "……那它会累喵"

    scene bg_home_desk

    "我没听懂。"

    mc "什么？"

    voice "audio/voice/yui_903.wav"
    yui "被换那么多次，盒子会累喵"

    "我看了她三秒。"

    mc "不会。"

    mc "它连自己换过都不知道。"

    "她的耳朵慢慢垂下去。"

    voice "audio/voice/yui_904.wav"
    yui "……那还好喵"

    scene bg_home_desk

    "七点差十分，我给她看最后一样东西。"

    "我在纸上写了一行。"

    "total = 0"

    mc "这个是总账。现在是零。"

    "然后是三行。"

    "for i in range(1, 11):"

    "    total = total + i"

    "print(total)"

    "她看完，抬起头。"

    voice "audio/voice/yui_905.wav"
    yui "……盒子在给自己加东西喵"

    mc "对。"

    mc "每一轮，它把自己里面的东西拿出来，加上 i，再放回去。"

    scene bg_home_desk

    "她拿起笔，在纸上开始算。"

    "1 加 2 等于 3。"

    "3 加 3 等于 6。"

    "6 加 4 等于 10。"

    "她算得很慢，一笔一笔写在纸上，数字排成一列。"

    "算到第十个的时候，她停下来，把那一列从头又加了一遍。"

    "然后她抬起头。"

    voice "audio/voice/yui_906.wav"
    yui "……五十五喵"

    mc "按回车。"

    "她按了。"

    scene bg_home_desk

    "屏幕上出来一个数字。"

    "55"

    scene bg_home_desk

    "她把手举起来，停在半空，又放下。"

    "然后又举起来。"

    voice "audio/voice/yui_907.wav"
    yui "……它自己算出来了喵"

    mc "它没有自己算。"

    mc "是你写的。"

    "她愣在那儿。"

    "手还举着。"

    voice "audio/voice/yui_908.wav"
    yui "……优写的喵"

    mc "你写的。"

    scene bg_home_desk

    "她把那个 11 改成了 101。"

    "回车。"

    "屏幕上出来一个数字。"

    "5050"

    "她盯着看了一会儿，然后小声说了一句什么。"

    voice "audio/voice/yui_909.wav"
    yui "……一百次加法喵"

    mc "一秒不到。"

    voice "audio/voice/yui_910.wav"
    yui "……优拿笔要算很久喵"

    mc "所以这种东西交给它。"

    mc "你负责想清楚要它算什么。"

    scene bg_home_desk

    "七点十分，桌角上来了一样东西。"

    "小黑。"

    "它从地上跳上来的时候踩到了我的脚背，然后一路踩着键盘走到桌子中间。"

    "它现在有十五厘米高，走路还不稳，尾巴翘得像一个竖着的问号。"

    "它停在白碗前面，低头闻了闻。"

    "然后把一只前爪伸进碗里，摸了摸碗底。"

    "碗是空的。"

    "它抬起头，冲着我叫了一声，很短。"

    voice "audio/voice/yui_911.wav"
    yui "……它饿了喵"

    mc "碗是空的。"

    "她看着那只碗，又看着屏幕。"

    "然后她把手放回键盘上。"

    scene bg_home_desk

    "她敲了四行。"

    "bowl = 'empty'"

    "if bowl == 'empty':"

    "    print('该喂了')"

    "回车。"

    scene bg_home_desk

    "终端里出来三个字。"

    "该喂了"

    "她盯着那三个字，尾巴一动不动。"

    voice "audio/voice/yui_912.wav"
    yui "……它说的是优想说的话喵"

    mc "是你让它说的。"

    scene bg_home_desk

    "她站起来，跑去厨房。"

    "回来的时候手里捏着一小袋猫粮，倒进碗里，倒了大概三十粒。"

    "小黑立刻把头埋进去。"

    "她蹲在桌边看着它吃，两只手撑在膝盖上，下巴往前伸。"

    "看了一会儿，她回头。"

    voice "audio/voice/yui_913.wav"
    yui "现在碗不是空的了喵"

    mc "那程序怎么办？"

    scene bg_home_desk

    "她想了两秒，坐回去，把那行改成 'full'。"

    "回车。"

    "终端什么都没有。"

    "她点点头。"

    voice "audio/voice/yui_914.wav"
    yui "……这样对喵"

    mc "为什么？"

    show yui smile at right

    voice "audio/voice/yui_915.wav"
    yui "碗里有东西的时候，不用说话喵"

    scene bg_home_desk

    "我看了她一会儿。"

    "这句话她不是从书上学的。"

    "她是从自己身上学的。"

    scene bg_home_living

    "七点半，我去煮面。"

    "她在桌边没有动。"

    "我从厨房探头出来看了一次，她还在敲。"

    "锅开的时候我再看一次，她还在敲。"

    "面捞出来，我端着两碗出来的时候，她终于抬头了。"

    scene bg_home_kitchen

    "面条有点糊。"

    "我承认是我的问题，水放少了。"

    "她吃得很认真，一口一口，尾巴在椅子下面慢慢地扫。"

    show yui normal at right

    voice "audio/voice/yui_916.wav"
    yui "变量是盒子喵"

    mc "嗯。"

    voice "audio/voice/yui_917.wav"
    yui "盒子有名字，里面装东西喵"

    mc "嗯。"

    voice "audio/voice/yui_879.wav"
    yui "if 是如果喵"

    mc "对。"

    "她停下筷子。"

    voice "audio/voice/yui_918.wav"
    yui "……优刚才说的对不对喵"

    mc "对。"

    "她低下头继续吃，耳朵尖有一点点红。"

    "但那不是害羞的红，是高兴。"

    scene bg_home_kitchen

    "吃完面，我把碗收走。"

    "她坐在那儿，两手放在桌上，眼睛看着桌面。"

    "过了一会儿，她开口。"

    voice "audio/voice/yui_919.wav"
    yui "……变量是什么喵"

    "我把水龙头关了。"

    mc "你刚才不是还说了一遍。"

    voice "audio/voice/yui_920.wav"
    yui "优知道喵"

    mc "那你说。"

    voice "audio/voice/yui_921.wav"
    yui "……是盒子喵"

    mc "对。"

    voice "audio/voice/yui_922.wav"
    yui "……是什么盒子喵"

    "她说完，自己先笑了一下。"

    "笑到一半停住，耳朵垮下来。"

    voice "audio/voice/yui_923.wav"
    yui "优记不住喵"

    scene bg_home_kitchen

    "她说这句话的时候声音很低。"

    "不是在撒娇。"

    "是那种「我又搞砸了」的低。"

    "我把最后一个碗放进沥水架，擦干手，转过来。"

    mc "你学得快。"

    mc "问题是记不住。"

    voice "audio/voice/yui_924.wav"
    yui "……这个是夸优喵"

    mc "是陈述。"

    scene bg_home_kitchen

    mc "学得快，是理解的时候快。"

    mc "记不住，是东西没有地方挂。"

    mc "你脑子里现在是散的，一个词一个词飘着，谁也没跟谁连着。"

    voice "audio/voice/yui_925.wav"
    yui "……那怎么办喵"

    mc "画。"

    voice "audio/voice/yui_926.wav"
    yui "画喵？"

    "我从抽屉里翻出一本没用过的本子，A5，格子纸。"

    "还有一个塑料笔袋，里面是她的四支笔。"

    "我把本子放在她面前。"

    scene bg_home_kitchen

    mc "一个变量，画一个盒子。"

    mc "名字写在盒子外头，值写在里头。"

    mc "画完你就看见了它长什么样。"

    "她翻开本子。"

    "第一页，她画了一个方框。"

    "方框外面写了 cat_food。"

    "方框里面写了 4。"

    "方框的四条边没有一条是直的。"

    "上面那条边歪得最厉害，右边翘起来。"

    scene bg_home_kitchen

    "她看了看，把那一页撕了。"

    mc "不用撕。"

    voice "audio/voice/yui_927.wav"
    yui "歪了喵"

    mc "歪的也是盒子。"

    "她犹豫了一下，把那页纸捡回来，摊平，用掌心抹了两下。"

    scene bg_home_kitchen

    "然后她又画了一个。"

    "第二个比第一个直一点。"

    "她把碗画在第三个盒子里，盒子很大，占了半页。"

    "碗里画了一圈水。"

    "盒子外面的标签写着 bowl。"

    "然后她在碗旁边画了一个小小的箭头，箭头的末端写着 empty。"

    "她画完，抬头看我。"

    voice "audio/voice/yui_928.wav"
    yui "这样对不对喵"

    mc "对。"

    mc "而且比我讲得清楚。"

    "她的尾巴在椅子腿上拍了一下。"

    scene bg_home_living

    "九点，她坐在沙发上，本子摊在膝盖上。"

    "电视开着，声音很小，谁也没在看。"

    "我在旁边改那个客户剩下的几个小问题。"

    "中间我听见笔尖划纸的声音，一下一下，很有节奏。"

    "那种声音很轻，但比电视的声音更像有人在。"

    scene bg_home_living

    "九点四十，我合上电脑。"

    "她还在画。"

    "本子已经用到第九页。"

    "我探头看了一眼。"

    "九页，全是方块。"

    "大大小小，有的大到占满整页，有的小到只有指甲盖那么大。"

    "每一个外面都有名字，每一个里面都有东西。"

    scene bg_home_living

    "第八页上有一个盒子，标签写着 i。"

    "里面写着 1。"

    "旁边又画了一个同样的盒子，里面写着 2。"

    "再旁边一个，写着 3。"

    "一共五个，排成一排。"

    "每个盒子上面她都画了一条小小的弧线，从上一个盒子的角连到下一个。"

    "像一串连起来的脚印。"

    scene bg_home_living

    "我指着那条弧线。"

    mc "这是什么？"

    voice "audio/voice/yui_929.wav"
    yui "换的时候喵"

    mc "换的时候还画线？"

    voice "audio/voice/yui_930.wav"
    yui "……不然看不出来它是同一个盒子喵"

    "我没有说话。"

    "这是对的，而且比我刚才讲的那句「临时的盒子」准确。"

    scene bg_home_living

    "十点整，我从屏幕后面抬起头，问了她一个问题。"

    mc "我出一个题。"

    voice "audio/voice/yui_931.wav"
    yui "考题喵？！"

    "她把本子抱到胸口，像是要挡。"

    mc "不算考试。写一行就行。"

    mc "把 5 放进一个盒子里。盒子叫 a。"

    scene bg_home_living

    "她愣了一下，把本子放下，翻开新的一页。"

    "笔悬在纸上。"

    "悬了很久。"

    "久到我以为她没听懂，回头看自己的屏幕。"

    "大概过了四十秒，她小声说了一句。"

    voice "audio/voice/yui_932.wav"
    yui "……优写好了喵"

    "我起身过去看。"

    "纸上写着：a 5 ="

    scene bg_home_living

    "我没有说话。"

    "她自己看了一会儿。"

    "然后把那张纸揉了。"

    show yui sad at right

    voice "audio/voice/yui_933.wav"
    yui "优会背喵"

    mc "嗯。"

    show yui sad at right

    voice "audio/voice/yui_934.wav"
    yui "但是用不出来喵"

    "她说这句话的时候没有抬头。"

    "笔还捏在手里，捏得很紧。"

    scene bg_home_living

    mc "这不是你笨。"

    mc "认识一件事，和用一件事，是两件事。"

    mc "认识你用了半天。用要用很久。"

    voice "audio/voice/yui_935.wav"
    yui "……多久喵"

    mc "不知道。看人。"

    "她低着头。"

    voice "audio/voice/yui_936.wav"
    yui "那优每天画盒子，会快一点喵"

    mc "会。"

    scene bg_home_living

    "她把那张揉掉的纸展开，用手掌抹平，在背面重新写了一遍。"

    "a = 5"

    "写完，她盯着那行看了三秒。"

    "然后在这行下面画了一个方框。"

    "方框外面写 a，里面写 5。"

    "画完她抬起头。"

    voice "audio/voice/yui_937.wav"
    yui "……这样就是盒子了喵"

    mc "这样就是盒子了。"

    scene bg_home_living

    "接下来二十分钟，她做了一件我没教过的事。"

    "她把本子摊开，用手掌盖住一个盒子的标签。"

    "低着头，盯着里面的值看。"

    "看两秒，把手拿开，自己念出那个名字。"

    "念对就翻过去。"

    "念错就停在那页，重新看三遍，再用手指盖一次。"

    "第一个她念错了。"

    "她把那一页折了一个角。"

    "第三个她念对了。"

    "她「嗯」了一声，很轻，像在给自己打分。"

    scene bg_home_living

    mc "这谁教你的。"

    show yui blank at right

    voice "audio/voice/yui_938.wav"
    yui "……没有人教喵"

    mc "你自己想的？"

    voice "audio/voice/yui_939.wav"
    yui "优觉得，看不见的话，脑子会自己去找喵"

    "我没有接。"

    "这句话比今天讲的所有东西都对。"

    "而且她说完就低下头继续了，没有等我说好。"

    scene bg_home_living

    "十点二十，她打了一个哈欠。"

    "第二个哈欠的时候，笔从手里滑出去，掉在沙发缝里。"

    "她伸手摸了半天，没摸到，就放弃了。"

    voice "audio/voice/yui_940.wav"
    yui "……优再画一个就睡喵"

    mc "嗯。"

    scene bg_home_living_night

    "十点五十，电视自己进了待机。"

    "客厅只剩下落地灯和机柜的指示灯。"

    "她歪在沙发扶手上，本子还摊在膝盖上，笔找到了，握在手里，笔尖停在纸的中间。"

    "人已经睡着了。"

    show yui sleep at right

    "呼吸很轻，一呼，一吸。"

    "耳朵朝着机柜的方向，一只，另一只压在扶手上，压得变了形。"

    scene bg_home_living_night

    "我把电视的插头拔了。"

    "然后我坐在沙发的另一头，把本子从她膝盖上拿起来。"

    "拿的时候她把手指收了一下，没有醒。"

    scene bg_home_living_night

    "我从第一页翻到最后一页。"

    "第一页那个歪盒子还留着，纸被抹平过，但撕开的痕迹在。"

    "第三页画了碗。"

    "第四页画了那个一直喵的 if，盒子旁边写了一行小字：如果空就喵。"

    "第五页画了一个箭头指向另一个盒子，旁边写：换掉的时候 3 就没了。"

    "第六页只有两个盒子，一个是 =，一个是 ==。"

    "她在 = 的盒子里画了一只手，在 == 的盒子里画了一个问号。"

    scene bg_home_living_night

    "最后一页，只有一个盒子。"

    "只有一个盒子。"

    "画得很大，占了整页，四边都很直，直得像用尺子量过。"

    "盒子外面的标签上写着两个字：我。"

    "盒子里没有数字，也没有字。"

    "里面画着另一个盒子。"

    "小一号，标签是「优」。"

    "那个盒子里还有一个盒子，更小，标签空着。"

    scene bg_home_living_night

    "我看了很久。"

    "纸的右下角有一行字，很小，铅笔写的，笔画有点飘，像是半睡半醒时写的。"

    "「盒子里面可以装盒子喵」"

    scene bg_home_living_night

    "我把本子合上，放回她的膝盖上。"

    "放回去的时候，她的手指自己动了一下，抓住了本子的边。"

    "然后又松开。"

    scene bg_home_living_night

    "她翻了个身，脸埋进靠垫，嘴里含含糊糊说了一句什么。"

    "只有最后一个音是清楚的。"

    "「喵。」"

    scene bg_home_living_night

    "我坐在那儿。"

    "客厅很暗，机柜的灯一排一排地亮，绿色，很规律。"

    "六台服务器，二十四颗风扇，一分钟三千转。"

    "这个声音我听了三年，闭着眼睛都知道哪一台的风扇该换了。"

    scene bg_home_living_night

    "我想起下午那张 A4 纸。"

    "我在上面画了第一个方框，里面写了一个 3。"

    "七个多小时之后，这件事变成了一本画满盒子的本子。"

    "而最后一页上，盒子里面装着盒子，盒子里面还有一个盒子。"

    scene bg_home_living_night

    "那个最里面的盒子是空的。"

    "她没有写内容。"

    "我不知道她是画到一半睡着了，还是本来就没打算写。"

    "我倾向于后者。"

    scene bg_home_living_night

    "我把落地灯关了。"

    "屋里彻底黑下来，只剩机柜的指示灯。"

    "黑暗里，沙发那头的呼吸很清楚。"

    "一呼，一吸。"

    "中间有时候会停一下。"

    "我等着。"

    "等到她重新呼吸，我才起身，去把走廊的夜灯调暗一格。"

    return
