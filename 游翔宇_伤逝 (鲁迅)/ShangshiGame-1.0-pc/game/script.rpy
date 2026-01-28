# ==========================================
# 0. 核心配置与视觉
# ==========================================

define me = Character("涓生", image="me", color="#a8dadc")
define z = Character("子君", image="zijun", color="#ffb7b2")
define l = Character("官太太", image="npc", color="#d4a373")

# --- 站位系统 (绝对分居两侧) ---
transform t_left_side:
    xalign 0.15 yalign 1.0 zoom 0.95
    on show:
        xalign -0.5
        linear 0.4 xalign 0.15
    on hide:
        linear 0.3 xalign -0.5

transform t_right_side:
    xalign 0.85 yalign 1.0 zoom 0.95
    on show:
        xalign 1.5
        linear 0.4 xalign 0.85
    on hide:
        linear 0.3 xalign 1.5

# --- 修复：补回单人居中站位 ---
transform t_center_solo:
    xalign 0.5 yalign 1.0 zoom 1.0
    on show:
        alpha 0.0
        linear 0.5 alpha 1.0
    on hide:
        linear 0.3 alpha 0.0

# --- 宠物常驻位置 ---
transform t_pet_dog:
    xalign 0.9 yalign 0.95 zoom 0.6
transform t_pet_chick:
    xalign 0.1 yalign 0.9 zoom 0.5

# --- 变量 ---
default money = 150     # 初始资金
default love = 100
default sanity = 100
default day = 1
default has_chick = False
default has_dog = False 

# ==========================================
# 1. 辅助功能
# ==========================================
label refresh_scene(bg_name="bg home_happy"):
    scene expression bg_name 
    if has_dog:
        show item dog at t_pet_dog
    if has_chick:
        show item chick at t_pet_chick
    return

screen hud():
    frame:
        xalign 0.02 yalign 0.02 background "#00000088" padding (15,10)
        hbox:
            spacing 20
            text "Day [day]" color "#fff" bold True
            text "💰 [money]" color "#ffec99"
            text "❤️ [love]" color "#ffb7b2"

# ==========================================
# 2. 序章：灰烬
# ==========================================
label start:
    scene bg room_old with fade
    "（独白）如果我能够，我要写下我的悔恨和悲哀。"
    "这间破屋里，如今只剩下我一个人，和窗外那棵半枯的槐树。"

    scene bg room_first with dissolve
    # 这里之前报错，因为 t_center_solo 没定义，现在修好了
    show zijun happy at t_center_solo 
    
    # 简单的回忆闪回
    z "涓生，我想好了！我是我自己的！"
    hide zijun with dissolve
    
    "那句话，曾是我听过最动听的宣言。"
    
    # 直接进入第一章准备
    jump chapter_1_setup

# ==========================================
# 3. 第一章：盲目的筑巢 (必发事件)
# ==========================================
label chapter_1_setup:
    call refresh_scene("bg home_happy") from _call_refresh_scene
    show screen hud
    
    show me normal at t_left_side with moveinleft
    show zijun happy at t_right_side with moveinright
    
    z "涓生，邻居在卖小油鸡和斑点狗，我们养一点什么吧？"
    z "我想给这个家添点生气。"
    
    menu:
        "为了爱，全部买下！(-15元)":
            $ money -= 15
            $ has_dog = True
            $ has_chick = True
            $ love += 20
            
            show item dog at t_pet_dog with dissolve
            show item chick at t_pet_chick with dissolve
            
            me "好，只要你开心。狗就叫阿随吧。"
            z "阿随...嗯，它会一直跟着我们的。"
            
        "只买小鸡 (错过小游戏)":
            $ money -= 5
            $ has_chick = True
            $ has_dog = False
            show item chick at t_pet_chick with dissolve
            me "狗太吵了，养只鸡还能生蛋。"

    "吉兆胡同的生活，就这样开始了。"
    jump chapter_1_loop

# ==========================================
# 4. 第一章循环：短暂的甜蜜
# ==========================================
label chapter_1_loop:
    $ loop_count = 0
    
    label loop_1:
        if loop_count >= 3:
            jump chapter_1_event_library # 新增剧情插曲

        call refresh_scene("bg home_happy") from _call_refresh_scene_1
        
        "【甜蜜期 - 第 [day] 天】"
        if has_dog:
            "阿随趴在脚边，无忧无虑地睡觉。"

        call screen daily_choice_sweet
        
        $ money -= 5
        $ day += 2
        $ loop_count += 1
        jump loop_1

# --- 新增剧情：图书馆的假象 ---
label chapter_1_event_library:
    hide screen hud
    scene bg library with fade
    
    "这天，我带子君去了图书馆。"
    "曾经我们在这里谈论雪莱，谈论易卜生。"
    
    show me normal at t_left_side
    show zijun happy at t_right_side
    
    me "子君，你看这本书..."
    z "涓生，我们回去吧。"
    
    me "怎么了？才刚来。"
    z "我想起来炉子上的汤还没关火...而且，这里的暖气太热了，我头晕。"
    
    "我愣住了。她以前是可以为了看书忘记吃饭的。"
    "我突然意识到，那个激进的新女性，正在逐渐变成一个家庭主妇。"
    
    $ sanity -= 5
    jump chapter_2_crisis

# ==========================================
# 5. 第二章：面子与裂痕
# ==========================================
label chapter_2_crisis:
    show screen hud
    call refresh_scene("bg home_sad") from _call_refresh_scene_2
    
    "天气转冷，钱袋渐空。"
    "生活的琐碎开始吞噬我们的耐心。"
    
    # 卖衣服事件
    show me normal at t_left_side
    show zijun work at t_right_side
    
    z "涓生，米缸空了。阿随昨天又偷吃了邻居的骨头，人家来骂了一顿。"
    me "（烦躁）别说了！我去想办法！"
    
    "我拿出了那件旧皮袍，走进了当铺。"
    $ money += 30
    "换来的钱，买回了暂时的安宁，也买回了我的羞耻。"
    
    jump chapter_2_loop

label chapter_2_loop:
    $ loop_count = 0
    label loop_2:
        if loop_count >= 3:
            jump chapter_2_event_dinner # 新增剧情插曲

        call refresh_scene("bg home_sad") from _call_refresh_scene_3
        "【贫困期 - 第 [day] 天】"
        
        call screen daily_choice_normal
        
        $ money -= 8
        $ day += 2
        $ loop_count += 1
        
        if money < 0:
            jump bad_end_starve
        jump loop_2

# --- 新增剧情：失败的晚餐 ---
label chapter_2_event_dinner:
    call refresh_scene("bg home_sad") from _call_refresh_scene_4
    
    "晚饭是白菜汤和硬馒头。"
    "屋子里满是煤烟味，熏得人流泪。"
    
    show me normal at t_left_side
    show zijun work at t_right_side
    
    z "你看，今天的火生得不好，馒头有点夹生..."
    me "......"
    z "你怎么不说话？"
    
    menu:
        "抱怨：能不能安静点？ (爱情-10)":
            $ love -= 10
            me "我在想稿子的事！你能不能别总说这些柴米油盐！"
            "子君愣住了，默默地低下了头。"
        "忍耐：没事 (理智-10)":
            $ sanity -= 10
            me "没事...我吃。"
            "馒头咽下去像石头一样，堵在胸口。"

    jump chapter_3_coldwar

# ==========================================
# 6. 第三章：冷战与噪音
# ==========================================
label chapter_3_coldwar:
    call refresh_scene("bg home_sad") from _call_refresh_scene_5
    
    "局里的辞退信终于来了。"
    "我们彻底失去了来源。为了活命，我必须疯狂翻译。"
    
    label loop_3:
        if day >= 25: # 时间推进到第25天触发结局前奏
            jump chapter_4_climax

        call refresh_scene("bg home_sad") from _call_refresh_scene_6
        
        # 强制噪音干扰
        if has_dog:
            show item dog at truecenter with vpunch
            "汪！汪！汪！"
            me "该死的！"
            show item dog at t_pet_dog with move
            $ sanity -= 5
        
        "【严冬期 - 第 [day] 天】"
        call screen daily_choice_hard
        
        $ money -= 10
        $ day += 2
        
        if money < 0:
            jump bad_end_starve
            
        jump loop_3

# ==========================================
# 7. 第四章：必须丢弃 (小游戏)
# ==========================================
label chapter_4_climax:
    hide screen hud
    scene bg home_sad
    
    "这一天终于来了。"
    "家里没有一粒米了。我和子君看着对方，就像看着仇人。"
    
    show me normal at t_left_side
    show zijun sad at t_right_side
    
    me "子君，我们养不活它了。"
    
    if has_dog:
        z "你是说阿随？"
        me "我去把它处理掉。为了我们能活下去。"
        z "......"
        "她没有反对。因为她也饿了。"
        
        jump mini_game_section
    else:
        me "这只鸡也不能留了。"
        "我们杀了那只鸡。吃肉的时候，我们都很沉默。"
        jump chapter_5_end

label mini_game_section:
    scene bg wasteland with fade
    "西郊荒原。风像刀子一样。"
    
    call screen throw_dog_game # 调用 minigame.rpy
    
    "阿随消失在了土坑里。我感觉有什么东西从我身体里被抽走了。"
    $ sanity = 0
    jump chapter_5_end

# ==========================================
# 8. 终章：最后的审判
# ==========================================
label chapter_5_end:
    scene bg room_old with fade
    
    show me normal at t_left_side
    show zijun sad at t_right_side
    
    "几天后的晚上。屋里死一样的寂静。"
    
    z "涓生..."
    z "你是嫌弃我了，对不对？"
    z "你说实话...你还爱我吗？"
    
    "这是最后的审判。"
    
    menu:
        "残酷地说实话 (Bad End)":
            me "是的。我不爱你了。"
            me "人必生活着，爱才有所附丽。"
            show zijun sad with vpunch
            "她的脸瞬间惨白，像是一座雕像碎裂了。"
            jump end_original
            
        "虚伪地撒谎 (Hollow End)":
            if money < 50:
                me "别乱想，我们只是太穷了..."
                z "骗子。"
                jump end_hollow
            else:
                jump end_check_survival

label end_check_survival:
    # 极难条件：必须很有钱(>80)且很有爱(>80)
    if money > 80 and love > 80:
        jump end_good
    else:
        z "你的眼神告诉我，你在撒谎。"
        jump end_original

# ==========================================
# 9. 结局库
# ==========================================
label end_original:
    scene bg street with fade
    "子君被父亲接走了。她走时没有回头。"
    "一年后，我听到了她去世的消息。"
    "{b}结局：伤逝 (True End){/b}"
    return

label end_hollow:
    "我们没有分手，但我们在贫穷中互相憎恨，互相折磨。"
    "{b}结局：枯萎 (Bad End){/b}"
    return

label end_good:
    me "子君，我们要活下去。"
    me "我们离开北京，去南方，做工，卖力气，重新开始。"
    z "真的吗？"
    me "真的。只要我们还在一起。"
    
    scene bg street with fade
    "我们变卖了一切，踏上了南下的列车。"
    "虽然前路未卜，但至少，我们还是活生生的人。"
    "{b}结局：微光 (Hidden Good End){/b}"
    return

label bad_end_starve:
    "我们在寒夜中冻死了。"
    "{b}结局：冻死{/b}"
    return

# ==========================================
# 10. 选择屏幕
# ==========================================
screen daily_choice_sweet():
    frame:
        xalign 0.5 yalign 0.5
        vbox:
            textbutton "🌹 陪伴 (-5钱, +10爱)" action [SetVariable("money", money-5), SetVariable("love", love+10), Return()]
            textbutton "📝 轻松翻译 (+10钱)" action [SetVariable("money", money+10), Return()]

screen daily_choice_normal():
    frame:
        xalign 0.5 yalign 0.5
        vbox:
            textbutton "📝 努力翻译 (+15钱, -5爱)" action [SetVariable("money", money+15), SetVariable("love", love-5), Return()]
            textbutton "🔥 帮做家务 (-5钱, +5爱)" action [SetVariable("money", money-5), SetVariable("love", love+5), Return()]

screen daily_choice_hard():
    frame:
        xalign 0.5 yalign 0.5 background "#330000"
        vbox:
            text "生存模式" color "#f00" xalign 0.5
            textbutton "✍️ 拼命翻译 (+20钱, -10爱, -10智)" action [SetVariable("money", money+20), SetVariable("love", love-10), SetVariable("sanity", sanity-10), Return()]
            textbutton "🏃 逃避现实 (-2钱, -15爱, +10智)" action [SetVariable("money", money-2), SetVariable("love", love-15), SetVariable("sanity", sanity+10), Return()]