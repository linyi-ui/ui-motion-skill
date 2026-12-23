# UI/UX 动效交互 · ui-motion

给 Claude Code、Codex、Cursor 等 AI 编码助手用的交互动效库。描述你要做的页面，让 AI 按场景选择动效，写出能操作的界面。

**313 个动效** · [视频提示词](prompts/README.md) · [完整索引](skills/ui-motion/references/motions.md) · [v0.75.0 更新记录](CHANGELOG.md) · [MIT](LICENSE)

## 先试一个效果

> 用 ui-motion 做一个文章收藏按钮。按下书签再滑出去松手，保持原状态。在按钮内松手才收藏，再点一次取消。

想直接复制提示词，可以从这三期开始。

| [第 64 期 · 下载按钮](prompts/下载按钮动效.md) | [第 63 期 · 列表侧滑](prompts/列表侧滑动效.md) | [第 62 期 · 侧边栏](prompts/侧边栏动效.md) |
| --- | --- | --- |
| 双盘收带、逐页装订等 6 种 | 笔迹划销、滑尺调量等 6 种 | 折页、圆窗、百叶等 6 种 |

## 安装

复制这句话给有安装权限的 AI 助手。

> 请帮我安装 https://github.com/linyi-ui/ui-motion-skill 中的 ui-motion，如果已安装就更新，并确认能找到“织带书签”动效。

也可以在终端执行以下命令。

```bash
npx skills add https://github.com/linyi-ui/ui-motion-skill
```

### Claude Code 插件安装

在 Claude Code 里依次输入：

```
/plugin marketplace add linyi-ui/ui-motion-skill
/plugin install ui-motion@ui-motion
```

## 按场景查找

每个分类开头都有选择建议和使用限制。点击动效名称，查看具体动作、时间参数和提示词。

| 分类 | 适用场景 |
| --- | --- |
| [按钮与开关](skills/ui-motion/references/motions/按钮与开关.md) | 点赞、提交、试听、长按确认、果冻与拟物开关 |
| [收藏与回应](skills/ui-motion/references/motions/收藏与回应.md) | 表情回应、星标、书签、收藏与取消 |
| [导航与转场](skills/ui-motion/references/motions/导航与转场.md) | 底栏、标签切换、回顶、跨页返回 |
| [弹窗与菜单](skills/ui-motion/references/motions/弹窗与菜单.md) | 弹层、侧边栏、抽屉、快捷菜单、面板展开 |
| [加载与刷新](skills/ui-motion/references/motions/加载与刷新.md) | 骨架屏、上传、下载按钮、失败重试、下拉刷新 |
| [列表与滚动](skills/ui-motion/references/motions/列表与滚动.md) | 侧滑、排序、多选、撤销、折叠、定位 |
| [卡片与图片](skills/ui-motion/references/motions/卡片与图片.md) | 卡片展开、轮播、缩放、相册网格 |
| [表单与筛选](skills/ui-motion/references/motions/表单与筛选.md) | 输入、验证码、搜索、选择器、日历 |
| [消息与对话](skills/ui-motion/references/motions/消息与对话.md) | 聊天、语音、AI 回复、通知、角标 |
| [反馈与引导](skills/ui-motion/references/motions/反馈与引导.md) | 粒子、空状态、新手引导、任务进度、可撤销删除 |
| [数据与图表](skills/ui-motion/references/motions/数据与图表.md) | 数字、图表、健身、天气、翻牌开关 |
| [影音与阅读](skills/ui-motion/references/motions/影音与阅读.md) | 音乐、黑胶开关、视频播放、阅读器 |
| [拍摄与发布](skills/ui-motion/references/motions/拍摄与发布.md) | 相机控制、选图、发帖、分享 |
| [设置与材质](skills/ui-motion/references/motions/设置与材质.md) | 设置流程、主题、毛玻璃、透明玻璃、滑杆调节 |
| [购物与会员](skills/ui-motion/references/motions/购物与会员.md) | 加购、卡券、积分、订单、收据 |
| [地图与配送](skills/ui-motion/references/motions/地图与配送.md) | 地图标记、聚散、交换起终点、配送轨迹 |

## 实现与检查

- [Skill 使用规则](skills/ui-motion/SKILL.md) · 如何选动效、处理手势并交付代码
- [通用规范](skills/ui-motion/references/foundations.md) · 时长、曲线、性能与无障碍
- [交付自检](skills/ui-motion/references/anti-cheap.md) · 检查边界状态、反馈与常见错误
