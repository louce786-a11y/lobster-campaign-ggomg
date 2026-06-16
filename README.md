# 🦞 虾闹江湖 · 夏日麻辣派对·夜宵特惠

> Campaign Agent Kit v1.0 demo #4 — 小龙虾主题 5 折老虎机抽奖 H5

**品牌：** 虾闹江湖 · 夏日麻辣派对·夜宵特惠
**风格：** 夏日麻辣夜市排挡风 / kawaii 萌系 / 热闹红火
**配色：** 大红 #C0392B + 奶白 #FFF5EE + 金橙 #F4A261 + 鲜橙 #E76F51

---

## 🎯 5 张券

| ID | 折扣 | 券名 | 概率 | 稀有度 |
|---|---|---|---|---|
| C1 | 9折 | 微辣尝鲜券 | 30% | common |
| C3 | 7折 | 麻辣欢享券 | 20% | common |
| **C5** | **5折** | **半价龙虾王** | **10%** | **rare** ⭐ |
| C4 | 6折 | 红魔狂欢券 | 15% | rare ⭐ |
| C2 | 8折 | 香辣派对券 | 25% | common |

**视觉排序（沿弧线左→右）：**
```
P1(outer) ──→ P2(inner) ──→ P3(CENTER, 5折最大) ──→ P4(inner) ──→ P5(outer)
  C1 9折        C3 7折           C5 5折                  C4 6折          C2 8折
```

---

## 📂 项目结构

```
lobster-campaign/
├── brief.json              # Campaign Brief（brand spec + 5 coupons）
├── meta-prompt.md          # Meta-Prompt v2.9（triptych prompt 生成器）
├── compile_prompt.py       # brief → triptych-prompt.md 编译器
├── triptych-prompt.md      # 编译后的三联图 prompt（喂给 opencli）
├── cut_assets.py           # 三联图 → preview/background/elements 切图
├── cut_elements.py         # elements → 5 张 sprite 卡（去绿幕）
├── triptych.png            # 1536×864 三联图原始图（git ignored）
├── demo/
│   ├── index.html          # H5 主页面（手机 9:16 框）
│   ├── game.js             # 抽奖逻辑（ES module，可单测）
│   ├── test.mjs            # Node 测试（23 tests）
│   ├── screenshot-default.png  # 默认状态截图
│   ├── preview.png         # 完整视觉预览
│   ├── background.png      # 背景图（中 panel）
│   ├── background-hires.png # 2× 高分辨率背景
│   ├── elements.png        # UI 元素货架（右 panel）
│   ├── elements-transparent.png # 去绿幕版
│   ├── element-bboxes.json # 切图坐标
│   └── cards/              # 5 张 sprite 卡
│       ├── card-1.png      # P1: 9折 微辣尝鲜券
│       ├── card-2.png      # P2: 7折 麻辣欢享券
│       ├── card-3.png      # P3: 5折 半价龙虾王（中央最大）
│       ├── card-4.png      # P4: 6折 红魔狂欢券
│       └── card-5.png      # P5: 8折 香辣派对券
└── README.md
```

---

## 🚀 运行流程

### 1. 编译三联图 prompt

```bash
cd lobster-campaign
python3 compile_prompt.py   # 读取 brief.json → 输出 triptych-prompt.md
```

### 2. 生成三联图（人工确认）

```bash
opencli chatgpt image "$(cat triptych-prompt.md)" \
  --op /Users/omg/.openclaw/workspace/campaign-test/lobster-campaign \
  --window background
# → 输出 chatgpt_*.png，重命名为 triptych.png
```

**🛑 视觉验收（QA Gate 1）：人工确认三联图后再继续。**

### 3. 切图

```bash
python3 cut_assets.py    # 三联图 → preview/background/elements
python3 cut_elements.py  # elements → 5 张 sprite 卡（去绿幕）
```

### 4. 跑测试

```bash
cd demo && node test.mjs
# 23/23 测试通过 ✅
```

### 5. 启动 sandbox

```bash
cd demo && python3 -m http.server 7785
# 浏览器打开 http://127.0.0.1:7785/index.html
```

### 6. 截图验证

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-sandbox \
  --window-size=480,720 \
  --screenshot=demo/screenshot-default.png \
  --hide-scrollbars http://127.0.0.1:7785/index.html
```

---

## 🎰 玩法

1. **默认状态：** 5 张卡沿弧线排列，5折(中央最大)/6折/7折/8折/9折
2. **点击屏幕 → 触发抽奖：**
   - 5 张卡从弧线**收拢**到水平等大（1500ms 爱奇艺缓动）
   - 切换到**老虎机**模式，reel 从右向左滚动（5000ms 急速减速）
   - 中奖卡精准停在中央（中线高亮）
3. **弹窗：** 显示中奖卡 + 券名 + 折扣
4. **保底：** 连抽 10 次未出稀有 → 第 10 次强制出稀有（C4 6折 / C5 5折）
5. **每日限次：** 3 次免费抽奖（localStorage 持久化）

---

## ✅ QA Gates 通过情况

| Gate | 项 | 状态 |
|---|---|---|
| **Gate 1** | Triptych 视觉验收（人工确认） | ✅ 通过 |
| **Gate 2** | Implementation Pack 数据完整 | ✅ 5/5 卡 + preview + background + elements |
| **Gate 3** | Sandbox 渲染 + 测试 | ✅ 23/23 测试 + 默认状态截图通过 |

---

## 🦞 主题特点

- **吉祥物：** Q版麻辣小龙虾戴主厨帽，举钳子夹辣椒，眨眼睛微笑
- **场景：** 夏日大排档内景，红灯笼高挂，铁板麻辣小龙虾现做现卖，辣椒蒜片散落桌前，啤酒瓶竖立
- **配色氛围：** 大红 + 鲜橙，传达麻辣热情 + 排挡烟火气
- **目标受众：** 喜欢夜宵 / 小龙虾 / 麻辣口味的年轻消费者

---

## 📜 协议

- **play_type:** `five_coupon_arc_draw`（v1.0 锁定）
- **runtime_type:** `image_h5`（image-first / 老虎机玩法）
- **template:** `Campaign Agent Kit v1.0`（见 `campaign-spec-v1.0.md`）
- **风格版本:** s1
- **资源包版本:** a1