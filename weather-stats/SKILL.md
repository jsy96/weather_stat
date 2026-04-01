---
name: weather-stats
description: "统计指定地点在指定时间段内的每日最高气温和最低气温，并生成图表。使用 Open-Meteo 历史天气 API（免费，无需 API Key）。支持全球任意地点的历史天气数据查询。当用户要求：统计某个地方从某日期到某日期的气温数据、生成气温统计图表、查看历史气温变化趋势时使用此技能。"
---

# Weather Stats - 气温统计工具

统计指定地点在指定时间段内的每日最高气温和最低气温，并生成可视化图表。

## 使用场景

当用户需要以下功能时使用此技能：

- 统计某个地方从开始日期到结束日期的每日最高和最低气温
- 生成气温变化趋势图表
- 分析历史气温数据
- 对比不同时间段或地点的气温变化

## 工作流程

### 1. 获取历史天气数据

使用 `fetch_weather.py` 脚本获取历史天气数据：

```bash
python3 ~/.openclaw/skills/weather-stats/scripts/fetch_weather.py \
  <地点名称> \
  <开始日期> \
  <结束日期> \
  --output <输出JSON文件路径>
```

**参数说明：**
- `<地点名称>`：城市名称，支持中文和英文（如：北京、Shanghai、New York）
- `<开始日期>`：格式为 `YYYY-MM-DD`（如：2024-01-01）
- `<结束日期>`：格式为 `YYYY-MM-DD`（如：2024-01-31）
- `--output`：可选，指定输出 JSON 文件路径（如：weather_data.json）

**示例：**
```bash
# 获取北京 2024 年 1 月的天气数据
python3 ~/.openclaw/skills/weather-stats/scripts/fetch_weather.py \
  Beijing \
  2024-01-01 \
  2024-01-31 \
  --output /tmp/beijing_jan.json
```

### 2. 生成气温图表

使用 `generate_chart.py` 脚本生成 SVG 图表：

```bash
python3 ~/.openclaw/skills/weather-stats/scripts/generate_chart.py \
  <输入JSON文件> \
  <输出SVG文件> \
  [--width <宽度>] \
  [--height <高度>]
```

**参数说明：**
- `<输入JSON文件>`：上一步生成的 JSON 文件路径
- `<输出SVG文件>`：输出的图表文件路径（如：chart.svg）
- `--width`：可选，图表宽度（像素，默认 800）
- `--height`：可选，图表高度（像素，默认 400）

**示例：**
```bash
# 生成图表
python3 ~/.openclaw/skills/weather-stats/scripts/generate_chart.py \
  /tmp/beijing_jan.json \
  /tmp/beijing_jan_chart.svg \
  --width 1000 \
  --height 500
```

### 3. 完整示例

```bash
# 步骤 1: 获取上海 2024 年全年的天气数据
python3 ~/.openclaw/skills/weather-stats/scripts/fetch_weather.py \
  Shanghai \
  2024-01-01 \
  2024-12-31 \
  --output /tmp/shanghai_2024.json

# 步骤 2: 生成图表
python3 ~/.openclaw/skills/weather-stats/scripts/generate_chart.py \
  /tmp/shanghai_2024.json \
  /tmp/shanghai_2024_chart.svg
```

## 输出格式

### JSON 数据格式

`fetch_weather.py` 输出的 JSON 文件包含以下结构：

```json
{
  "location": "Shanghai",
  "latitude": 31.2222,
  "longitude": 121.4581,
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "data": [
    {
      "date": "2024-01-01",
      "temp_max": 8.5,
      "temp_min": 2.1
    },
    {
      "date": "2024-01-02",
      "temp_max": 7.9,
      "temp_min": 1.8
    }
  ]
}
```

### 图表格式

`generate_chart.py` 生成 SVG 格式的图表，包含：

- **红色线**：最高气温趋势
- **蓝色线**：最低气温趋势
- **网格线**：温度刻度参考
- **日期标签**：底部日期显示
- **图例**：最高/最低气温说明

## 注意事项

1. **数据来源**：使用 Open-Meteo Historical Weather API，完全免费，无需 API Key
2. **历史数据限制**：Open-Meteo 提供自 1940 年以来的历史数据
3. **查询范围**：建议单次查询不超过 1 年，以提高性能
4. **地点精度**：使用城市名称即可，API 会自动解析经纬度
5. **图表格式**：输出为 SVG 格式，可在浏览器中打开或嵌入文档

## 常见问题

**Q: 支持哪些地点？**
A: 支持全球任意城市和地区，包括中文和英文名称。

**Q: 数据有多准确？**
A: 数据来自气象观测站和卫星数据，通常每日数据较为准确。

**Q: 可以查询多久以前的数据？**
A: 支持查询自 1940 年以来的历史天气数据。

**Q: 图表可以导出为其他格式吗？**
A: SVG 可以通过在线工具或图像编辑软件转换为 PNG、JPG 等格式。

**Q: 如何对比多个地点的数据？**
A: 分别获取不同地点的数据后，可以手动对比 JSON 数据中的 temp_max 和 temp_min 字段。
