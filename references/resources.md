## 主动找资源，自己做选择

新作或大改时先看用户提供的参考、项目资产、已有组件和工具。默认主动联网找优秀案例、可用素材和动效组件。围绕最难的画面搜，缺什么找什么。无需用户提供关键词、选库或逐项批准。小修沿用现有风格和资源。遵守用户的离线、纯代码、指定技术及授权边界。

- 案例看动作和剪辑。先搜创作者作品、幕后拆解、演示视频。抓住一个可迁移的做法，例如视线怎样从字幕移到主体。区分亲眼看到、作者披露和推测。只有标题就别推断制作方式。原创构思足够时不必硬套参考。
- 素材找可用文件。按需要找分层插画、透明纹理、字体、角色绑定、动作、音效、模型、环境光贴图。先看预览，再检查分辨率、图层、风格、格式和使用许可。禁止为绕过展示限制下载媒体。
- 组件找能运行的例子。搜具体动作和技术栈，打开演示或源码核对输入、时间控制、依赖、授权和导出兼容性。效果好但无法复用的案例只借鉴原理。
- 优先复用合适资产和已有实现，再调参数、改材质、重排时间线或做小范围封装。缺少人物、绘景或复杂动作时考虑原创绘制、生成素材、骨骼或逐帧动画。简单动作自己写更清楚时就自己写。避免为省几行代码装一整套引擎。
- 找到能满足目标的方案就做预览。若搜不到或无法联网，明确限制，继续用已有资源推进。不要虚构看过的案例、授权或测试。保留实际使用的第三方来源和署名要求，许可不清的资产不并入交付物。

### 检索入口，随任务选用

| 需要 | 从哪里找 | 可替换的检索词示例 |
|---|---|---|
| 镜头和风格 | [Motionographer](https://motionographer.com/)、[Behance](https://www.behance.net/)、[Codrops](https://tympanus.net/codrops/) | editorial motion design breakdown、科普动画 分镜 幕后 |
| 文字、路径、转场 | [GSAP](https://gsap.com/)、[CodePen](https://codepen.io/)、[Motion](https://motion.dev/) | kinetic typography stagger、SVG stroke reveal |
| 角色与循环动作 | [Rive](https://rive.app/)、[LottieFiles](https://lottiefiles.com/)、[Mixamo](https://www.mixamo.com/) | robot arm rig、walk cycle side view |
| 图解和数学 | [Observable](https://observablehq.com/)、[Manim](https://www.manim.community/)、[Motion Canvas](https://motioncanvas.io/) | animated change of scale、坐标系连续变换 |
| 纹理、模型与光效 | [Poly Haven](https://polyhaven.com/)、[Three.js 示例](https://threejs.org/examples/)、[Shadertoy](https://www.shadertoy.com/) | ink diffusion mask、painterly terrain shader |
| 图像与声音 | [Wikimedia Commons](https://commons.wikimedia.org/)、[Freesound](https://freesound.org/) | engraving portrait、cloth movement foley |

### 动效库选用与接入

按镜头查找可用模块。下表是候选映射，不代表本地已安装。先检查项目依赖、版本和现有素材，再打开对应示例验证。相同职责优先选一个库。

| 镜头需求 | 优先试用 | 预览中检查 |
|---|---|---|
| 字幕逐字、路径描边、转场编排 | GSAP Timeline、Motion、[Anime.js](https://animejs.com/) | 中文断行、遮罩边缘、暂停定位 |
| 角色表情、机械关节、循环插画 | Rive、[lottie-web](https://github.com/airbnb/lottie-web) | 关节衔接、循环接缝、透明背景 |
| 数据变化与科普推演 | [D3](https://d3js.org/)、Motion Canvas、Manim | 数值与图形同步、对象连续 |
| 镜头穿越、辉光、粒子 | Three.js 示例、[PixiJS](https://pixijs.com/) | 遮挡、曝光、重复渲染一致性 |
| 旁白、字幕、多镜头输出 | 项目现有时间线、[Remotion](https://www.remotion.dev/)、HyperFrames | 帧率、音画同步、离线导出 |

为预览附一句实际选用的资源及出处，说明用在何处。仅供灵感的案例和真正接入的组件分开标明。若需要自写核心效果，说明查过的候选和缺口。不得因为表中列出某个库就全局安装。

这些是检索起点，具体条目的许可单独核对。也可直接查项目已有库的官方示例和同栈开源仓库。

