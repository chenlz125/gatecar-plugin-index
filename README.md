# GateCar 社区插件目录

收录社区提交的 GateCar 插件。插件作者通过 Pull Request 投稿，维护者审核合并后，用户即可在软件中浏览收录条目。

## 添加到 GateCar

打开“插件市场 → 索引来源”，粘贴下面的地址，点击“添加索引”，然后浏览来源。

```text
https://raw.githubusercontent.com/chenlz125/gatecar-plugin-index/main/index.json
```

**穿针引线插件 · 场地工作室** 当前市场版本为 [2.1.0](https://github.com/chenlz125/gatecar-thread-the-needle/releases/tag/v2.1.0)，需要 GateCar 1.4.4 或更高版本。升级前请导出需要保留的地图。

### 3.0.0 源码预览

[预览源码](https://github.com/chenlz125/gatecar-thread-the-needle/tree/fe96cdb80b1d92caa6ca917ae3d60d3eb0346b9e) · [候选版本和校验值](candidates/thread-the-needle-3.0.0.json) · [原生 SW 车模](https://github.com/chenlz125/gatecar-thread-the-needle/blob/fe96cdb80b1d92caa6ca917ae3d60d3eb0346b9e/models/NeedleMini_SW.zip) · [SDK](https://github.com/chenlz125/gatecar-thread-the-needle/blob/fe96cdb80b1d92caa6ca917ae3d60d3eb0346b9e/models/NeedleMini_SDK.zip)

3.0.0 面向 Windows x64 和 GateCar 1.4.5，新增微型阿克曼样车、双视觉配置、七类传感器、Unity 物理试跑与标定工具。支持场地编辑与双车型原生应用。本次上传用于开发复核。源码归档不含已构建的 Unity 播放器，不能作为完整安装包。

市场按固定提交下载仓库内容。候选记录单独保存，不进入可安装版本列表。核实运行时授权后，需用完整可安装的提交重新验证安装、试跑、回退和 SHA-256，再更新市场中的版本列表。

也可以使用“插件市场 → 安装插件”的 GitHub 仓库地址或本地 ZIP 入口安装插件。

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
