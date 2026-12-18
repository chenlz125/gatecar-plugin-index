# GateCar 社区插件目录

把这个目录添加到 GateCar，就能在「插件市场」里查找社区插件、查看兼容版本并安装。**下文仅以「穿针引线插件 · 场地工作室 3.3.5」为例。** 你可以直接搜索自己需要的插件，无需先安装穿针引线。

## 1. 添加社区索引

打开 GateCar 的「插件市场 → 索引来源」，把下面这行完整地址粘贴到「GitHub Raw 索引链接」，点击「添加索引」。

```text
https://raw.githubusercontent.com/chenlz125/gatecar-plugin-index/main/index.json
```

在来源列表中找到 **GateCar 社区插件目录**，点击「浏览」。如果已有这个来源，直接点击「浏览」即可。添加索引只会把目录加入列表，接下来再选择要安装的插件。

## 2. 查找、安装并启用社区插件

在「发现插件」中搜索你需要的插件，核对作者、版本和运行要求，确认安装后到「插件管理」中启用。具体入口和用法请查看对应插件的说明。

## 使用示例：穿针引线插件 · 场地工作室 3.3.5

### 安装示例插件

1. 在「发现插件」中选中社区目录，搜索 **穿针引线**，打开「穿针引线插件 · 场地工作室」。
2. 选择 **3.3.5**，核对作者 `chenlz125`、插件 ID `thread-the-needle` 和运行要求。这个版本适用于 **Windows x64、GateCar 1.4.5 及以上**。如果从旧版升级，先导出场地、调校设置、便携车模和回放。
3. 查看安装信息，确认来源可信后点击安装。安装完成后打开「插件管理」，找到该插件，点击「启用」。
4. 回到 GateCar 顶栏，点击「场地工作室」，在主导航下直接切换编辑和试跑。其他插件的入口可能在不同位置，请查看各自的使用说明。

GateCar 1.4.7 可显示下载、本地检查和安装进度。旧版宿主启用本插件后，可查看本插件包的下载进度。安装仍由你确认。

### 示例插件首次试跑

1. 打开「场地工作室 → 物理试跑」。首次启动需要展开运行文件，等右上角显示 **Godot 已连接**。
2. 场地选「三门直线训练」，驾驶方式选「感知闭环」。
3. 点击「单步」，确认计时从 `00:00.000` 变为 `00:00.005`。再点「复位 → 开始试跑」，观察车辆沿直线穿门。

想试自己的场地？打开「场地编辑」，选「小门 270 mm」，调整门的位置，再点「Godot 试车」。270 mm 小门或 9–10 扇门的布局请在工作室内试跑，此时「应用到原版」会变灰。

在「物理试跑 → 手动驾驶」可直接把目标速度从默认的 1.50 m/s 拉到 8.00 m/s。点「制动」或按空格归零。平地稳态默认约 1 N（20% 风机），拉满约 25 N。本版修复了满档风机下停车后持续横移的问题。门区专项练习仍从静止、风机关开始。「调校」里的控制器限速对感知闭环和外部程序生效。

在「模拟 PAL → 感知」拖动画面下方的分辨率滑块，可选 80×60、160×120 或 320×240，切换后实时生效，保持车位和计时。右侧五组感知数据可点击标题折叠，1×、2×、4× 仅调整预览倍率。在「场地编辑」可按种子随机裁剪铺设网格。原板为 50 × 33 cm，孔径约 4–10 mm，网格区大小可变。规则赛白柱直径和高度均为 20 cm，插件保守地按白柱外缘至门中心至少 50 cm 判定。矮丘与网格不套用该退距。

## 社区插件安装与更新

- **以后怎么装其他插件？** 回到「插件市场 → 发现插件」，选择同一个来源，搜索插件名，核对适用车型和版本后安装。
- **怎么更新？** 打开「插件管理 → 检查插件更新」，查看可用版本并确认更新。插件更新与 GateCar 本体更新分开操作。

## 示例排错：穿针引线 3.3.5

- **找不到穿针引线 3.3.5？** 先核对索引地址是否以 `/main/index.json` 结尾，再检查 GateCar 版本。目录也保留了 3.3.4、3.3.3、3.3.2、3.3.1、3.3.0、2.2.0 和适用于 GateCar 1.4.4 的 2.1.0。
- **下载失败，或只显示「车模与回放」？** 在 Windows x64 上下载下方的完整安装包 `thread-the-needle.zip`，无需解压。打开「插件市场 → 安装插件 → 本地插件包」，选择 ZIP，检查版本后安装并启用。请选发布页的安装包，避开 GitHub 自动生成的 Source code 压缩包。

**穿针引线 3.3.5 相关资料**（完整包已内置 Godot 4.6.3、Jolt 物理、Python 和 C/C++ 工具链）

[下载安装包](https://github.com/chenlz125/gatecar-thread-the-needle/releases/download/v3.3.5/thread-the-needle.zip) · [版本说明与校验值](https://github.com/chenlz125/gatecar-thread-the-needle/releases/tag/v3.3.5) · [安装与排错](https://github.com/chenlz125/gatecar-thread-the-needle/blob/v3.3.5/LOCAL-SETUP.md) · [规则与验收](https://github.com/chenlz125/gatecar-thread-the-needle/blob/v3.3.5/sdk/规则与验收.md)

[反馈目录收录或索引问题](https://github.com/chenlz125/gatecar-plugin-index/issues) · [反馈穿针引线使用问题](https://github.com/chenlz125/gatecar-thread-the-needle/issues)

## 提交插件

先阅读 [投稿说明](CONTRIBUTING.md)，Fork 本仓库，在 `index.json` 添加条目并发起 Pull Request。插件源码放在作者自己的公开 GitHub 仓库，每个版本固定到完整的提交 SHA。

新增版本同样通过 Pull Request 审核。自动检查通过后，维护者还会检查插件内容、安装情况和适用车型。插件安装后可能执行本机代码，请阅读源码并确认作者和用途。

## 开发与校验

- [GateCar 项目](https://github.com/qq735/gatecar-simulator)
- [V2 插件开发指南](https://github.com/qq735/gatecar-simulator/blob/main/docs/PLUGIN_KERNEL.md)
- [V1 插件开发指南](https://github.com/qq735/gatecar-simulator/blob/main/docs/PLUGIN_DEVELOPMENT.md)

本地使用 Python 3.12 或更新版本检查索引格式。

```sh
python tools/validate_index.py
python tools/validate_index.py --check-commits
```

第二条命令还检查仓库是否公开、固定提交是否存在。索引元数据与本仓库校验代码采用 MIT 许可证，插件采用各自仓库声明的许可证。
