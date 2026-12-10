# GateCar 社区插件目录

收录社区提交的 GateCar 插件。插件作者通过 Pull Request 投稿，维护者审核合并后，用户即可在软件中浏览收录条目。

## 添加到 GateCar

打开“插件市场 → 索引来源”，粘贴下面的地址，点击“添加索引”，然后浏览来源。

```text
https://raw.githubusercontent.com/chenlz125/gatecar-plugin-index/main/index.json
```

目录已收录 **穿针引线插件 · 场地工作室 2.0.0**，将穿针引线场地与地图编辑器合并为一个插件，支持在 APP 内新建地图、设置场地、编辑、应用和导出。源码与安装说明见 [穿针引线插件 · 场地工作室](https://github.com/chenlz125/gatecar-thread-the-needle)。升级前请先导出需要保留的地图，再卸载旧场地包和旧编辑器。索引仅保留合并后的一个条目。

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
