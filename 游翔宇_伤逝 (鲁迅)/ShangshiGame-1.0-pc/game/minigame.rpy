# 定义拖拽判定变量
default dog_thrown = False

# 定义小游戏屏幕
screen throw_dog_game():
    # 使用荒原背景
    add "bg wasteland"

    # 提示文字
    text "按住鼠标，将阿随拖入右侧深坑":
        xalign 0.5 ypos 50 color "#fff" size 40 outlines [(2, "#000", 0, 0)]

    # 拖拽组
    draggroup:
        # 1. 坑 (目标区域)
        drag:
            drag_name "pit"
            child Null(width=300, height=300) # 一个透明的区域
            draggable False
            xpos 1400 ypos 600
            
            # 为了让你看见坑在哪，我们可以临时叠加一个半透明黑框 (调试用)
            # 实际游戏里你应该P在背景图上，这里我们用代码画一个简易的
            add Solid("#000000", xsize=300, ysize=300, alpha=0.5) xpos 1400 ypos 600

        # 2. 阿随 (可拖拽物体)
        drag:
            drag_name "dog"
            child "item dog.png" # 你的阿随图片
            droppable False
            dragged dog_dragged_func # 绑定回调函数
            xpos 200 ypos 600 # 初始位置在左边

# Python 回调函数处理拖拽逻辑
init python:
    def dog_dragged_func(drags, drop):
        if not drop:
            return

        # 如果拖到了名为 "pit" 的区域
        if drop.drag_name == "pit":
            # 将阿随固定在坑里
            drags[0].snap(1500, 700, delay=0.2)
            store.dog_thrown = True
            return True # 返回 True 会关闭这个 screen，继续后面的剧情

        return