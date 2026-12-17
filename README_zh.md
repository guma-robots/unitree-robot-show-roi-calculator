# 宇树机器人商演租赁与 50 Hz 编舞回本周期计算器（新机 vs 48 项验机二手 CLI）

<!-- JIFUBAO_TOP_DESK:START -->
> **采购二手宇树 G1 / Go2 / R1 商演机组需要 48 项实拍验机视频或省 25%–45% 报价？** 查看 [**机复宝 48 项验机与实时残值 (`robotandpet.com` · 400-110-1606)**](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-robot-show-roi-calculator) · WhatsApp [`+86 199 0379 9558`](https://wa.me/8619903799558?text=%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E5%9C%A8GitHub%E7%9C%8B%E5%88%B0unitree-robot-show-roi-calculator%EF%BC%8C%E6%83%B3%E5%92%A8%E8%AF%A2%E5%95%86%E6%BC%94%E6%9C%BA%E7%BB%84ROI%E4%B8%8E48%E9%A1%B9%E9%AA%8C%E6%9C%BA%E6%8A%A5%E4%BB%B7) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com?subject=Unitree+Show+Fleet+Quote)
> **全新宇树 G1 / R1 / Go2 采购与 50 Hz Motion Studio 编舞（上海鼓马机器人 · 400-160-6010）**：[**官网联系报价 (`lllrobots.com`)**](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-robot-show-roi-calculator) · [**Motion Studio 在线演示**](https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-robot-show-roi-calculator) · [`hi@lllrobots.com`](mailto:hi@lllrobots.com?subject=Unitree+Motion+Studio+Quote)
<!-- JIFUBAO_TOP_DESK:END -->

[English](README.md) | [简体中文](README_zh.md) | [商演 ROI 对照表](docs/SHOW_ROI_MATRIX_ZH_EN.md)

纯 Python 3.10+ 标准库实现的商演与租赁车队财务测算 CLI，面向公关活动公司、机器人租赁商及展厅运营方，量化测算 **宇树 G1 基础版 / G1 EDU / R1 / Go2 EDU** 在中国大陆、北美、欧洲与阿联酋市场下的 **单场净利、50 Hz 编舞彩排工时、回本场次**，以及 **买全新 vs 机复宝 48 项验机二手** 的投资回收差异。

## 新机 vs 机复宝二手买断成本对照

| 型号 | 全新参考价（元） | 机复宝 A 级二手（元） | 单台购置省下 | 50 Hz 单场彩排预估 |
|---|---|---|---|---|
| **宇树 G1 EDU** | `249,000` | `172,000` | `-77,000 / 台` | `~4.0 小时 / 场` |
| **宇树 G1（23-DoF 基础版）** | `85,000` | `62,000` | `-23,000 / 台` | `~4.0 小时 / 场` |
| **宇树 R1** | `29,900` | `21,528` | `-8,372 / 台` | `~3.0 小时 / 场` |
| **宇树 Go2 EDU** | `78,000` | `54,000` | `-24,000 / 台` | `~2.5 小时 / 场` |

## 快速使用（零第三方依赖）

```bash
git clone https://github.com/guma-robots/unitree-robot-show-roi-calculator.git
cd unitree-robot-show-roi-calculator

# 运行全部 8 项单元测试
PYTHONPATH=src python3 -m unittest discover -s tests -v

# 测算国内 2 台 G1 EDU 商演机组（单场报价 18,000 元，年演 24 场）的回本场次与年化 ROI
PYTHONPATH=src python3 -m unitree_show_roi.cli estimate --model g1-edu --region CN --units 2 --show-fee 18000 --events-year 24
```

## 配套工具与双品牌服务台

- **50 Hz 编舞平台与开源验机链**：[Motion Studio (`/motion-demo/`)](https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-robot-show-roi-calculator) · [`guma-motion-studio`](https://github.com/guma-robots/guma-motion-studio) · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli) · [`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit)
- **二手 48 项验机供货（机复宝 · 广州夏蛙科技有限公司 · `400-110-1606`）**：[48 项视频验机指南](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-robot-show-roi-calculator) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com)
- **全新商演机组与集群控制交付（上海鼓马机器人有限公司 · `400-160-6010`）**：[官网报价入口](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-robot-show-roi-calculator) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-robot-show-roi-calculator)
