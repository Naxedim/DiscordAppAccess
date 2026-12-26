# Discord App Access

让 Discord 的两个桌面应用都能配合 NVDA 使用：新应用（Phoenix）和旧应用。适用于 Discord 的所有语言。需要 NVDA 2025.1 或更高版本。

## 使用 Discord 的两种方式

在 Discord 中按 NVDA+alt+n 可随时在两种方式之间切换；NVDA 会说出当前启用的是哪一种。该选择在 NVDA 重新启动后仍会保留。

- 附加组件的方式（默认开启）：像网页一样的浏览模式，并带有下文描述的所有改进。
- Discord 自己的方式：附加组件不生成页面。您使用 Discord 自带的按键（Tab、方向键、F6）移动，Discord 的所有按键都会直接传给 Discord，例如消息上的 Q、R 或 E。

同样的选项也在 NVDA 设置的 Discord App Access 类别中：“在 Discord 中使用浏览模式”。

## 按键

这些按键只在 Discord 中有效。可以在 NVDA 的“输入手势”中，Discord 类别下更改。

- NVDA+F5：重新朗读整个窗口（新应用）。
- NVDA+F7：标题、链接、按钮和其他元素的列表（新应用）。
- Escape：关闭当前所在的对话框；在消息输入框中，返回浏览模式。
- Ctrl+End：在消息列表中向上滚动后，回到最新的消息。
- Applications 或 Shift+F10：当前元素的菜单；在拼写错误的单词上，显示更正建议。
- NVDA+alt+f：列出消息输入框中的拼写错误。
- NVDA+alt+p：在语音频道中，报告延迟（ping）。
- Ctrl+Shift+M 和 Ctrl+Shift+D：Discord 用于麦克风和声音的按键；NVDA 会说明发生了什么变化。
- Ctrl+6：在此键输入“-”的键盘（法语 AZERTY）上，打开第 6 个服务器。
- NVDA+alt+m：返回上一个菜单选项（旧应用）。
- NVDA+alt+r：保存关于当前元素的匿名报告。
- NVDA+alt+n：在附加组件的方式和 Discord 自己的方式之间切换（浏览模式开启或关闭）。

## 设置

在 NVDA 设置中，Discord App Access 类别有三个选项：

- 在 Discord 中使用浏览模式（默认开启）。关闭时，附加组件不生成页面：您使用 Discord 自带的键盘操作（Tab、方向键、F6），Discord 的所有按键都会直接传给 Discord，例如消息上的 Q、R 或 E。NVDA+alt+n 的作用相同。
- 每天在 GitHub 上检查一次更新（附加组件来自附加组件商店时不显示）。
- 同时提供预发布版本（默认关闭；附加组件来自附加组件商店时不显示）。预发布版本是在正式版之前发布在 GitHub 上的测试版本。它们的测试较少，可能比稳定版本有更多错误。

## 新应用

- Discord 自带的键盘操作可以使用：F6 在各区域之间移动，Tab 在元素之间移动。与旧应用一样，附加组件在其上添加浏览模式。
- 在 Discord 的窗口（置顶消息、收件箱）中，NVDA 光标所在的消息会被鼠标悬停，因此可以使用只在鼠标悬停时才出现的按钮，例如“跳转”。Discord 必须位于前台。
- 浏览模式的工作方式与网页相同：方向键、快速导航键（H 用于消息，D 用于区域，B 用于按钮，K 用于链接，E 用于编辑框，I 用于列表项），按 Enter 激活。
- 页面会自动跟随 Discord：新消息、频道切换。
- 到达频道顶部时会加载更早的消息；长列表（好友、成员）在到达末尾时加载。
- 在服务器或私信上按 Enter 会打开它；在频道分类上，则折叠或展开。
- 输入时，拼写错误的单词会播放 NVDA 的错误提示音。
- 麦克风和声音是开关：按 X 可以找到它们。
- 逗号和 Shift+逗号可跳到列表或消息的末尾或开头。
- 如果 Discord 卡死，NVDA 会提示，而不是跟着一起卡死。

## 旧应用

- 上下文菜单会完整朗读；在用户音量滑块上，左右键调节音量，上下键在菜单中移动。
- 服务器列表会自动切换到焦点模式。

## 更新

插件每天一次在 GitHub 上检查新版本，并在安装前询问。勾选“同时提供预发布版本”后，也会提供测试版本，并在询问时说明。预发布版本的测试较少，可能比稳定版本有更多错误。如果是从 Add-on Store 安装的，则不会检查：由 Store 负责更新。

## 报告问题

在出现问题的元素上按 NVDA+alt+r。报告保存在 `%APPDATA%\nvda\discordAppAccess-reports`。报告是匿名的：在保存文件之前，人名、服务器名和频道名、消息以及数字都会替换为中性代码（m1、m2、0）。请连同说明一起发送到 [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues)。

欢迎在[讨论区](https://github.com/Naxedim/DiscordAppAccess/discussions)提出问题、想法和反馈。

## 许可证

GNU General Public License version 2。作者：Naxedim。
