# Weather Stats - 气温统计工具

统计指定地点在指定时间段内的每日最高气温和最低气温，并生成可视化图表。

## 功能特性

- 🌍 支持全球任意地点的历史天气数据查询
- 📅 查询自 1940 年以来的历史数据
- 📊 生成精美的气温趋势图表（SVG/PNG 格式）
- 🆓 完全免费，无需 API Key
- 🎯 支持中英文地名

## 安装

### 1. 克隆仓库

```bash
git clone https://github.com/jsy96/weather_stat.git
cd weather_stat/weather-stats
```

### 2. 依赖要求

- Python 3.6+
- curl（用于获取天气数据）

### 3. 安装图表转换依赖（可选）

如果需要将 SVG 转换为 PNG：

```bash
pip3 install cairosvg
```

## 使用方法

### 获取历史天气数据

```bash
python3 scripts/fetch_weather.py \
  <地点名称> \
  <开始日期> \
  <结束日期> \
  --output <输出JSON文件路径>
```

**示例：**

```bash
# 获取北京 2024 年 1 月的天气数据
python3 scripts/fetch_weather.py \
  Beijing \
  2024-01-01 \
  2024-01-31 \
  --output /tmp/beijing_jan.json
```

### 生成气温图表

```bash
python3 scripts/generate_chart.py \
  <输入JSON文件> \
  <输出SVG文件> \
  [--width <宽度>] \
  [--height <高度>]
```

**示例：**

```bash
# 生成图表
python3 scripts/generate_chart.py \
  /tmp/beijing_jan.json \
  /tmp/beijing_jan_chart.svg \
  --width 1000 \
  --height 500
```

### 转换为 PNG 格式（可选）

```bash
python3 -c "import cairosvg; cairosvg.svg2png(url='/tmp/beijing_jan_chart.svg', write_to='/tmp/beijing_jan_chart.png')"
```

## 完整示例

```bash
# 步骤 1: 获取上海 2024 年全年的天气数据
python3 scripts/fetch_weather.py \
  Shanghai \
  2024-01-01 \
  2024-12-31 \
  --output /tmp/shanghai_2024.json

# 步骤 2: 生成图表
python3 scripts/generate_chart.py \
  /tmp/shanghai_2024.json \
  /tmp/shanghai_2024_chart.svg

# 步骤 3: 转换为 PNG（可选）
python3 -c "import cairosvg; cairosvg.svg2png(url='/tmp/shanghai_2024_chart.svg', write_to='/tmp/shanghai_2024_chart.png')"
```

## 数据格式

### JSON 输出格式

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

### 图表说明

- **红色线**：最高气温趋势
- **蓝色线**：最低气温趋势
- **网格线**：温度刻度参考
- **日期标签**：底部日期显示
- **图例**：最高/最低气温说明

## 数据来源

本项目使用 [Open-Meteo Historical Weather API](https://open-meteo.com/)：
- 完全免费，无需注册
- 数据来自气象观测站和卫星
- 支持全球历史天气数据
- 数据自 1940 年起

## 注意事项

1. **历史数据限制**：Open-Meteo 提供自 1940 年以来的历史数据
2. **查询范围**：建议单次查询不超过 1 年，以提高性能
3. **地点精度**：使用城市名称即可，API 会自动解析经纬度
4. **图表格式**：默认输出 SVG 格式，可在浏览器中打开或嵌入文档

## 常见问题

**Q: 支持哪些地点？**
A: 支持全球任意城市和地区，包括中文和英文名称。

**Q: 数据有多准确？**
A: 数据来自气象观测站和卫星数据，通常每日数据较为准确。

**Q: 可以查询多久以前的数据？**
A: 支持查询自 1940 年以来的历史天气数据。

**Q: 图表可以导出为其他格式吗？**
A: SVG 可以通过在线工具或图像编辑软件转换为 PNG、JPG 等格式。也可以使用 cairosvg 库进行转换。

## OpenClaw Skill

本项目也是 OpenClaw 的一个 Skill，可以与 OpenClaw AI 助手集成使用。

### 安装为 OpenClaw Skill

```bash
# 下载 .skill 文件后
openclaw skill install weather-stats.skill
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 作者

Created with ❤️ for OpenClaw
