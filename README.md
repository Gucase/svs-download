# Scientific Vector Studio（Antigravity 版本）

> **版本说明**：当前 `main` 分支为 **Antigravity 版本**，支持**无需打开 Adobe Illustrator / PowerPoint 直接输出可编辑纯矢量 SVG 1.1 文件**（同时完整保留 AI / PPT 原生桥接支持），并全面升级了 60 个高精细科研图元资源库与独立 SVG 授权门控。原 **Codex 版本**已完整归档在 [`codex` 分支](https://github.com/Gucase/svs-download/tree/codex) 与 `v0.5.2-pilot` 标签。

SVS 提供两个相互独立的绘图入口：**参考图重建**与**科研图元绘制**。既可以直接在 Antigravity 中不打开任何设计软件输出标准可编辑 `.svg` 纯矢量文件，也可以按需将结果同步到已打开的 Adobe Illustrator 或 PowerPoint 中继续编辑。

## 功能一｜参考图重建

SVS 根据参考图重建可编辑的图形和文字，保留布局、颜色及所需的渐变和透明度。支持独立交付为纯矢量 SVG 1.1（可直接拖入 Illustrator、Inkscape、Figma、PowerPoint 无损编辑），或按用户选择直接同步到已打开的 Adobe Illustrator 或 PowerPoint。

支持 PNG、JPEG、TIFF 或 WebP 科研示意图。SVS 会测量原图布局与细节，再直接构建路径、形状和可编辑文字，不是把位图简单装进 SVG。

## 功能二｜科研图元绘制

不提供参考图时，也可以直接描述需要的医学、生物学、实验器皿或科研仪器。SVS 会从全新升级的 **60 个高精细科研图元库**中选择合适对象，或按写实科研仪器规范独立绘制高精细分层矢量，输出为独立可编辑 SVG 或同步到 Illustrator / PowerPoint。

可绘制箭头、细胞与细胞器、常用器皿、医学结构和实验室仪器等。对于实验室仪器与器皿，支持清晰分层示意风格或更接近真实设备的写实矢量风格；不仿制具体厂商商标和受保护外观。

## 下载与安装（Antigravity）

### 方式一｜PowerShell 一键安装（推荐）

在 PowerShell 中运行以下命令，将 `scientific-vector-studio` 安装到 Antigravity 全局技能目录（`%USERPROFILE%\.agents\skills\scientific-vector-studio`）并自动安装 Python 依赖：

```powershell
irm https://raw.githubusercontent.com/Gucase/svs-download/main/install.ps1 | iex
```

如需覆盖升级已有版本，下载 `install.ps1` 后运行：

```powershell
.\install.ps1 -Force
```

> 如需安装到单个工作区，只需将 `scientific-vector-studio/` 文件夹放到项目的 `.agents/skills/scientific-vector-studio` 目录即可；如需安装旧版 Codex 版本，可切换到 [`codex` 分支](https://github.com/Gucase/svs-download/tree/codex) 或运行 `.\install.ps1 -Target codex -Branch codex`。

### 方式二｜手动安装

1. 下载本仓库，将 `scientific-vector-studio/` 文件夹复制到：
   - **全局生效**：`%USERPROFILE%\.agents\skills\scientific-vector-studio`
   - **仅当前项目生效**：`<你的项目目录>\.agents\skills\scientific-vector-studio`
2. 安装 Python 依赖：

```powershell
python -m pip install -r "$env:USERPROFILE\.agents\skills\scientific-vector-studio\requirements.txt"
```

3. 运行环境检查：

```powershell
& "$env:USERPROFILE\.agents\skills\scientific-vector-studio\scripts\check_runtime.ps1"
```

输出包含 `"ok":true` 与 `"standalone_svg_delivery":true` 即表示安装就绪。

## 环境要求

| 项目 | 要求 | 说明 |
|---|---|---|
| 操作系统 | Windows 10/11（PowerShell 5.1+）；独立 SVG 输出亦支持跨平台 Python | 系统自带，不修改系统设置 |
| AI 客户端 | Antigravity（支持本地 `.agents/skills`） | 用户预先安装 |
| Python | Python 3.8 或更高，带 `pip` | 自动检测；缺失时停止并给出提示 |
| Python 包 | `cryptography`、`fonttools`、`numpy`、`Pillow` | 自动通过 `requirements.txt` 安装 |
| 本地预览（可选） | Chrome / Edge 浏览器 | 用于无头渲染本地 SVG→PNG 视觉自检 |
| Illustrator（可选） | Adobe Illustrator 2026 / 30.x | **仅在需要直接写入 AI 画板时需要**；独立输出 SVG 无需打开或安装 |
| PowerPoint（可选） | 支持 SVG 的桌面版 PowerPoint | **仅在需要直接写入 PPT 幻灯片时需要**；独立输出 SVG 无需打开或安装 |

安装器不会静默安装 Python、Adobe Illustrator、Microsoft Office 或 Antigravity，也不会关闭、启动或修改这些应用。

## 使用方法

### 1. 独立输出纯矢量 SVG（无需打开 AI / PPT）

直接在 Antigravity 中发送参考图或绘图需求即可：

> 请使用 SVS，按这张参考图直接绘制并输出可编辑纯矢量 SVG。

或：

> 帮我用 SVS 绘制一个高精细的单道可调微量移液器（20–200 μL）。

SVS 会自动完成布局测量/构图、语义化 SVG 1.1 手绘、结构校验、本地渲染视觉精修，并通过受授权门控的 `scripts/deliver_svg.ps1`（或 `scripts/deliver_svg.py`）输出最终可编辑 `.svg` 文件。

### 2. 直接同步到 Illustrator 或 PowerPoint（可选）

1. 先自行打开 Adobe Illustrator 2026（与 Antigravity 保持相同权限级别）或 PowerPoint 及目标文档。
2. 在 Antigravity 中说明目标软件：

> 使用 scientific-vector-studio，在我已经打开的 Illustrator 中按这张参考图直接绘制可编辑矢量。

## 参考图重建实际工作流

**读取参考图 → 测量布局和细节 → 直接绘制路径与实时文字 → 结构校验 → 本地渲染与原图/局部对照 → 精修 → 通过门控输出独立 SVG（或同步至 Illustrator / PowerPoint）→ 用户确认。**

根据参考图直接绘制可编辑矢量，保留图形布局、文字标注、连接关系及关键细节。纯色、渐变和透明度按参考图需要使用。绘制后与原图进行整体和局部比较，调整图形位置、轮廓、曲线和颜色。

## 参考图重建示例

以下按示例依次展示原图及绘制结果。

### 示例一｜EGCG-SIS

#### 原图｜非矢量参考图

![原图：非矢量参考图](examples/egcg-sis/reference-original.jpg)

<sub>图来源于网络。</sub>

#### 在 Illustrator 中绘制的可编辑矢量图效果预览

![在 Illustrator 中绘制的可编辑矢量图效果预览](examples/egcg-sis/illustrator-vector-preview.png)

#### 在 PowerPoint 中绘制的可编辑矢量图效果预览

![在 PowerPoint 中绘制的可编辑矢量图效果预览](examples/egcg-sis/powerpoint-vector-preview.png)

*注：第二、三张为矢量绘制结果的 PNG 预览，PNG 本身不是矢量文件。PowerPoint 预览保留了幻灯片画布的留白。*

### 示例二｜气孔谱系与体细胞胚发生

#### 原图｜非矢量参考图

![原图：非矢量参考图](examples/stomatal-embryogenesis/reference.jpg)

<sub>图来源于网络。</sub>

#### 在 Illustrator 中绘制的可编辑矢量图效果预览

![在 Illustrator 中绘制的可编辑矢量图效果预览](examples/stomatal-embryogenesis/illustrator-vector-preview.png)

*注：第二张为 Illustrator 矢量绘制结果的 PNG 预览，PNG 本身不是矢量文件。*

## 科研图元绘制示例（Antigravity 高精细新版）

以下示例均未使用参考图重建，由新版本 SVS 直接绘制为分层可编辑纯矢量图（无需打开 AI / PPT 即可生成，亦支持直接拖入 AI / PPT 二次编辑）。

### 升级版科研图元库示例（共 60 个高精细矢量资产）

下列 10 个图元节选自 SVS 新版高精细科研图元库，覆盖生物学、医学解剖、实验器皿和常用仪器。页面直接渲染可编辑 SVG 源文件：

<table>
  <tr>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/biology/animal-cell.svg" alt="动物细胞" width="140"><br><sub>动物细胞</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/biology/plant-cell.svg" alt="植物细胞" width="140"><br><sub>植物细胞</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/biology/mitochondrion.svg" alt="线粒体" width="140"><br><sub>线粒体</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/biology/antibody.svg" alt="抗体" width="140"><br><sub>抗体</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/medical/human-heart.svg" alt="心脏" width="140"><br><sub>心脏</sub></td>
  </tr>
  <tr>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/labware/test-tube.svg" alt="试管" width="140"><br><sub>试管</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/labware/graduated-cylinder.svg" alt="量筒" width="140"><br><sub>量筒</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/labware/micropipette.svg" alt="移液器" width="140"><br><sub>移液器</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/instruments/benchtop-centrifuge.svg" alt="台式离心机" width="140"><br><sub>台式离心机</sub></td>
    <td align="center" width="20%"><img src="scientific-vector-studio/assets/scientific-library/instruments/compound-microscope.svg" alt="复式显微镜" width="140"><br><sub>复式显微镜</sub></td>
  </tr>
</table>

### 写实单道可调微量移液器（20–200 μL）

![SVS Antigravity 版本独立绘制的高精细微量移液器矢量图预览](examples/scientific-asset-drawing/micropipette-realistic-antigravity.png)

### 写实模块化高效液相色谱仪（HPLC）

![SVS Antigravity 版本独立绘制的写实 HPLC 可编辑矢量图效果预览](examples/scientific-asset-drawing/hplc-realistic-antigravity.png)

*注：以上两张为 Antigravity 独立输出的纯 SVG 1.1 可编辑矢量图的 PNG 预览，所有结构部件与数字文本均保留独立矢量分组与实时可编辑性。*

## 免费体验与买断

- **参考图重建**免费体验 1 张；**科研图元绘制**免费体验 2 张，两项额度分别计算。
- **独立输出纯矢量 SVG 与同步到 Illustrator / PowerPoint 均受同一套次数闸门管控**；同一原图和科研目标（同一 `UsageId`）下的技术失败重试、修改精修，以及同时导出 SVG / Illustrator / PPT，不重复占用免费次数。
- 更换原图、增加新的科研内容/面板，或制作实质不同的构图，试用期间按一张新图计次。
- **39 元一次买断，绑定一台电脑；一个 `.svslicense` 授权文件同时解锁参考图重建与科研图元绘制，两项均不限次数，同机独立 SVG 输出与 Illustrator／PowerPoint 共用（同机 Antigravity 与 Codex 亦自动共享授权）。**
- 不限次仅指 SVS 授权，不包含 AI 工具/模型第三方使用额度。
- 欢迎关注“队长的生物实验室”微信公众号/小红书。
- 添加队长的笔记本微信（`XBBen01`），购买 SVS 买断授权文件。

<img src="assets/wechat-xbben01.png" alt="队长的笔记本微信二维码（XBBen01）" width="280">

| 方案 | 价格 | 绘图次数 |
|---|---:|---|
| 免费体验 | 0 元 | 参考图重建 1 张；科研图元绘制 2 张 |
| 个人买断 | 39 元 | 授权一台电脑，两项功能均不限次 |

购买前先安装 Skill，在 Antigravity 中获取本机机器码：

> 请使用 SVS 获取这台电脑的机器码。

或在 PowerShell 中运行以下两行：

```powershell
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
& "$env:USERPROFILE\.agents\skills\scientific-vector-studio\scripts\get_machine_code.ps1"
```

第一行将当前终端的输出编码设为 UTF-8，避免中文输出导致解析报错，不修改授权状态。

将输出的 `SVS-MACHINE-1.` 开头的完整机器码和订单编号发给队长；无需发送原始设备标识或科研图片。购买后会收到绑定该电脑的 `.svslicense` 授权文件。无需注册账号，将文件交给 Antigravity，并说：

> 请使用 SVS 导入这个买断授权文件，并检查是否已解锁无限次绘图。

状态显示 `unlimited: true` 和 `machine_bound: true` 即已解锁。同机重复导入不会重复计费；直接复制文件或授权记录到机器码不同的电脑将无法使用。若安装在项目目录（`.agents/skills/scientific-vector-studio`），请使用实际 Skill 安装路径。

## 隐私与安全

参考图默认只在本机处理，不会把未公开科研图片上传到第三方服务。离线授权校验无需联网，不会上传原始设备标识或科研图片。
