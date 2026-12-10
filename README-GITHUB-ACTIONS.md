# 用 GitHub Actions 构建小鹤双拼 Trime APK

这个目录是一个 overlay，直接叠到 **X2M7/trime** 的 fork 根目录即可。  
工作流会：应用小鹤双拼配置 → 安装 Android SDK/NDK → `make debug` → 上传 APK。

> 构建的是 **debug APK**，包名 `com.osfans.trime.debug`，可以和官方的 Trime 共存。  
> 只编译 `arm64-v8a`，手机基本都是这个架构。

## 1. Fork 仓库

打开 https://github.com/X2M7/trime ，点右上角 **Fork**。  
默认分支一般是 `develop`，后面都在这个分支上操作。

## 2. 把 overlay 放进仓库

在电脑上：

```bash
git clone https://github.com/<你的用户名>/trime.git
cd trime
```

把本目录的内容（`.github/`、`script/flypy/`、本说明）复制到仓库根目录，然后：

```bash
git add .github/workflows/build-flypy-apk.yml script/flypy
git commit -m "Add Flypy APK build"
git push
```

推送后，GitHub 的 **Actions** 页应该会出现 `Build Flypy APK` 工作流。  
如果没自动运行，点进去 → **Run workflow** → 选 `develop` → 运行。

## 3. 下载 APK

工作流跑完后（第一次通常 20~40 分钟，主要耗在 native 编译）：

1. 打开 Actions → 这次运行 → 页面底部 **Artifacts**
2. 下载 `trime-flypy-debug-apk`
3. 解压得到 `app-debug.apk`

## 4. 安装和使用

1. 把 APK 传到手机安装（允许未知来源）。
2. 系统设置 → 语言和输入法 → 启用 `Trime`（debug 版）。
3. 打开 Trime，点「部署」。
4. 长按空格切换方案：
   - **小鹤双拼**：26 键，键帽带声母/韵母提示
   - **朙月拼音九键**：九宫格拼音
5. 小鹤键盘上的长按：`a` 全选、`x` 剪切、`c` 复制、`v` 粘贴、`,` 剪贴板。

## 常见问题

- **`ubuntu-26.04` 不可用**：把 workflow 里的 `runs-on` 改成 `ubuntu-latest`。
- **构建失败在 CMake/NDK**：看日志里 `setup_android_cli.py` 和 `cmake` 那两步；确认仓库子模块已经递归拉取（workflow 里已带 `submodules: recursive`）。
- **想编译其他架构**：改 workflow 里的 `BUILD_ABI`，例如 `arm64-v8a,armeabi-v7a`。
- **想做成 release 签名**：需要自己生成 keystore 并配置 Gradle signing；debug 包日常用足够了。
- **设置页看不到小鹤双拼**：Trime 设置页的「输入布局」只识别内置方案，用方案菜单（长按空格或工具栏）切换即可。

## 许可

X2M7/trime 和 Rime 都是 GPL-3.0-or-later。fork 和分发 APK 时保留仓库公开、附上源码即可。
