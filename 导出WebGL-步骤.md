# 怎么把这个 Unity 小游戏导出成网页能玩的版本

> 先说结论：你现在这个页面**已经能看**（演示视频）。下面这一套是"想让人真的点进去玩"才需要的，属于加分项，不是必须。

---

## 你下的那个东西是什么

`Tuanjie Cowork-2.3.3` = **Codely**，团结引擎的 AI 协作客户端（类似 Cursor），**不是引擎本体**。

它自带一个 Hub 外壳（`hub\tuanjie.exe`），但我试着用命令行调它，被挡了：

> This tuanjie CLI runs inside Codely (Tuanjie Cowork) and is driven by a codely session.

意思是：命令行只能在 Codely 自己的会话里用，我从外面没法替你下载编辑器、也没法替你构建。

而且现在 `Tuanjie\licenses\packages` 是空的 —— 编辑器一个都没装。

---

## 两条路，选一条

| | 方案 A：Unity 2020.3.48f1c1（中国版） | 方案 B：团结引擎 2.x |
| --- | --- | --- |
| 和你工程的关系 | **完全一致**，不用升级 | 内核是 2022.3，打开会提示升级 |
| 风险 | 低 | 中高：工程里有 Odin Inspector 这类第三方插件，跨版本升级容易报错 |
| 能导出 WebGL 吗 | 能 | 能（团结也支持 WebGL/H5） |
| 下载量 | 约 2–4 GB | 约 3–5 GB |

**推荐 A。** 你的工程版本号就是 `2020.3.48f1c1`，用同版本打开，什么都不用改。

---

## 方案 A 的具体步骤

1. **装 Unity Hub 和编辑器**
   - 去 [unity.cn](https://unity.cn)（Unity 中国官网）下 Hub
   - Hub 里装 **2020.3.48f1c1**，安装时勾上 **WebGL Build Support**（这个模块一定要勾，不勾就没有 WebGL 选项）
   - 需要登录 Unity 账号，个人版免费

2. **把工程挪到纯英文路径**
   - 现在在 `C:\Users\huuli\Desktop\huu\大二\2D游戏 计算机系统\175\LeapFate(源文件)`
   - 路径里有中文和空格，WebGL 导出容易出问题
   - 复制整个文件夹到 `D:\LeapFate`

3. **放导出脚本**
   - 把本目录 `games/BuildWebGL.cs` 复制到 `D:\LeapFate\Assets\Editor\`（没有 `Editor` 文件夹就自己建一个）

4. **在 Unity 里导出**
   - 打开 `D:\LeapFate`
   - 菜单 **Tools → Export WebGL (portfolio)**
   - 等它跑完，会自动打开 `D:\LeapFate\WebGLBuild` 文件夹

5. **复制到作品集**
   - 把 `WebGLBuild` 里的**全部内容**复制到
     `桌面\胡瑾丹_作品集_v3\games\leapfate\`
   - 最终结构长这样：
     ```
     games/leapfate/index.html
     games/leapfate/Build/*.loader.js  *.data  *.framework.js  *.wasm
     games/leapfate/TemplateData/...
     ```

6. **预览**
   - 双击 `启动本地预览.bat`
   - 它会自动打开 `http://localhost:8000/play-2d.html`
   - 点「开始试玩」，页面检测到构建就会加载游戏

---

## 常见报错对照

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| Build Settings 里没有 WebGL 选项 | 没装模块 | Hub → 该版本 → 齿轮 → Add modules → WebGL Build Support |
| 导出到一半报 IL2CPP 相关错误 | 缺 IL2CPP 模块 | 同上，一起勾 |
| 网页白屏、控制台报 MIME / wasm | 压缩设置或服务器没配 header | 脚本已把压缩设为 Disabled；确认是通过 http 打开而不是双击 html |
| 报 `Odin Inspector` / 插件相关错误 | 版本不匹配 | 先删工程里的 `Library/` 文件夹重新打开；仍不行就换方案 A 的原版本 |
| 导出很慢 / 卡住 | 首次构建要编译 IL2CPP | 正常，5–10 分钟，别中途关 |

---

## 如果 30 分钟还没导出来

那就**先不导**。

页面上的演示视频已经能完整表达这个项目：46 秒、1.7 MB、点开就看、手机上也能播。对招聘方来说，"看过你怎么玩"和"自己玩一下"的差别，小于"这个项目有没有讲清楚"的差别。

把时间留给补案例文案和图片，回报更高。

---

## 导出后我要改什么？

**什么都不用改。** 页面会自动检测 `games/leapfate/index.html`：

- 有 → 点「开始试玩」直接加载游戏
- 没有 → 只播演示视频

如果导出后发现游戏画面和页面比例不搭，告诉我，我调 iframe 的尺寸和比例。
