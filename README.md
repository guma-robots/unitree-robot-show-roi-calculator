# Unitree Robot Show & Rental Fleet ROI Calculator (New vs. Pre-Owned)

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator)
> **Custom Dev & Shanghai Showroom**: [**G1 / R1 Stage Choreography & Event Show Delivery**](https://www.lllrobots.com/motion-studio.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-robot-show-roi-calculator)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree G1 / R1 commercial show fleets (no H2 dance) *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | Show utilization, spare battery packs & operator staffing estimator |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

<!-- R49_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_fleet_choreography_sync.webp" alt="Unitree multi-robot commercial show operations 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_yuyuan_taichi_g1.webp" alt="Unitree G1 live performance economics 2026"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-robot-show-roi-calculator.git &amp;&amp; cd unitree-robot-show-roi-calculator &amp;&amp; PYTHONPATH=src python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-robot-show-roi-calculator"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R49_2026_VISUAL_HERO:END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-2563EB?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Unit_Tests-8_Passing-16A34A?style=flat-square)](tests/test_show_roi.py)
[![GitHub Pages](https://img.shields.io/badge/Docs-GitHub_Pages-0D9488?style=flat-square)](https://guma-robots.github.io/unitree-robot-show-roi-calculator/)

[English](README.md) | [简体中文](README_zh.md) | [Show ROI Matrix (EN/ZH)](docs/SHOW_ROI_MATRIX_ZH_EN.md)

Zero-dependency Python 3.10+ CLI built for event production companies, rental fleets, and showroom operators to model **Unitree G1 Basic / G1 EDU / R1 / Go2 EDU** per-show net profit, **50 Hz choreography rehearsal hours**, payback show count, and **New MSRP vs. JiFuBao 48-Pt Verified Pre-Owned** fleet CAPEX across **CN, US, EU, and UAE** bookings.

## Fleet CAPEX & Show Payback Snapshot

| Model | New MSRP (`CNY`) | Grade-A Used (`CNY`) | CAPEX Saved | 50 Hz Rehearsal Est. |
|---|---|---|---|---|
| **Unitree G1 EDU** | `249,000` | `172,000` | `-77,000 / unit` | `~4.0 h / show` |
| **Unitree G1 (23-DoF Basic)** | `85,000` | `62,000` | `-23,000 / unit` | `~4.0 h / show` |
| **Unitree R1** | `29,900` | `21,528` | `-8,372 / unit` | `~3.0 h / show` |
| **Unitree Go2 EDU** | `78,000` | `54,000` | `-24,000 / unit` | `~2.5 h / show` |

## 30-Second Quickstart

```bash
git clone https://github.com/guma-robots/unitree-robot-show-roi-calculator.git
cd unitree-robot-show-roi-calculator

# Run all 8 unit tests (zero external dependencies)
PYTHONPATH=src python3 -m unittest discover -s tests -v

# Model 2x Unitree G1 EDU commercial events in China (CNY 18,000/show, 24 events/yr)
PYTHONPATH=src python3 -m unitree_show_roi.cli estimate --model g1-edu --region CN --units 2 --show-fee 18000 --events-year 24

# Model 3x Unitree G1 Basic events in UAE/Dubai (USD)
PYTHONPATH=src python3 -m unitree_show_roi.cli estimate --model g1-basic --region AE --units 3 --format json
```

## Companion Tools & Show Fleet Desks

- **50 Hz Choreography & Online Consoles**: [Motion Studio Demo (`/motion-demo/`)](https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme&utm_campaign=unitree-robot-show-roi-calculator) · [Robots Studio Demo (`/studio-demo/`)](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme&utm_campaign=unitree-robot-show-roi-calculator) · [`guma-motion-studio`](https://github.com/guma-robots/guma-motion-studio)
- **Pre-Owned Inspection & Valuation CLIs**: [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli) · [`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit) · [`unitree-used-robot-valuation-calc`](https://github.com/guma-robots/unitree-used-robot-valuation-calc) · [`unitree-export-compliance-checklist`](https://github.com/guma-robots/unitree-export-compliance-checklist)
- **48-Pt Used Fleet Sourcing (JiFuBao · 400-110-1606)**: [48-Point Video Inspection Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-robot-show-roi-calculator) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com)
- **New Fleet & Show Choreography Support (GUMA Robots · 400-160-6010)**: [GUMA Robots Contact](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-robot-show-roi-calculator) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-robot-show-roi-calculator)
