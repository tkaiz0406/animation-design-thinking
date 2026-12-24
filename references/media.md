# 拉片操作
用 Python 3.9+，先检查 ffmpeg、ffprobe。以下命令从技能根目录执行，实际使用项目的绝对路径，Windows 可用 py -3。缺工具时用可用播放器或视频理解工具，记录未验证项。不要在技能目录内输出作品。

    python scripts/media.py info /project/in.mp4
    python scripts/media.py frames /project/in.mp4 /project/stills 0 0.25 0.5
    python scripts/media.py page /project/in.mp4 /project/segments.csv /project/review-v1
    python scripts/media.py check /project/final.mp4

复制 templates/segments.csv 到项目，UTF-8，保留表头，按起点升序填不重叠区间，一行一个动作，秒用小数，逗号字段加双引号。不确定的参数写未知。例行如下，时间仅示意。

    0,0.8,交接,两手短暂重合,可能共享锚点因手柄位置连续,绑定方式未知,先握紧再松开,未听

page 需要新目录，会复制原片，仅限有权使用的素材，默认本地检查。交付给用户时保留 index.html 与 clip 视频的相对位置。优先浏览器支持的 MP4。打开后抽查首中末段，检查循环及前后帧，波形为首音轨峰值概览，不能据此断言音效内容。按钮按实际视频帧时间戳寻址，浏览器寻址可能近似，精确接触检查用 frames 抽取对应时间戳及相邻帧。特殊起始偏移先核对声画。长片扫描会解码全片，资源不足时分段并记录时间偏移。check 检查解码错误，对照 info 与约定规格，不能替代观看。
