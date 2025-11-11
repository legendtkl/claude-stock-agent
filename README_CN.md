# Claude 股票分析 Agent

一个专为实时美股市场分析设计的 Claude Code 子代理，使用 yfinance 获取准确的实时市场数据，通过 `uv` 自动执行 Python 代码。

## 概述

该子代理提供全面的股票分析，结合技术指标、基本面指标、情绪分析和同行对比。它会生成专业的 Markdown 分析报告，提供可操作的投资洞察。

**专为 Claude Code 设计**：此 agent 旨在 Claude Code 的代理生态系统中使用。只需安装后，直接与 Claude 对话进行股票分析 - agent 会自动处理一切。

## 功能特性

- **实时市场数据**：实时价格、成交量和市值数据
- **技术分析**：20+ 种指标，包括 MA、RSI、MACD、布林带、随机指标、CCI、MFI、OBV、ATR、Williams %R 等
- **基本面分析**：全面的估值、盈利能力、增长和财务健康指标
- **同行对比**：与竞争对手股票的并排分析
- **期权数据**：看跌/看涨比率和未平仓合约分析
- **情绪分析**：新闻情绪和分析师建议
- **自动化报告**：自动保存专业的 Markdown 报告

## 快速开始

### 安装

运行自动化安装脚本：

```bash
./install.sh
```

该脚本将：
1. 将 agent 文件复制到 `~/.claude/agents/` 目录
2. 通过 `uv` 安装 Python 依赖（yfinance、pandas、numpy）
3. 设置正确的权限

**要求**：
- 已安装并配置 Claude Code
- `uv` 包管理器（[安装指南](https://github.com/astral-sh/uv)）

### 在 Claude Code 中使用

只需自然地向 Claude 询问股票：

```
你：分析 AAPL 股票
或

你：使用 us-stock-realtime agent 分析 AAPL 股票
```

Claude 将自动：
1. 调用股票分析 agent
2. 获取实时市场数据
3. 计算技术指标
4. 分析基本面
5. 与同行进行对比
6. 生成全面的 Markdown 报告
7. 将报告保存为 `stock_analysis_[股票代码]_[日期].md`

## 工作原理

当你向 Claude Code 询问股票分析时，agent 会：

1. **识别请求**：识别股票分析查询
2. **获取数据**：使用 yfinance 获取实时市场数据
3. **计算指标**：计算 20+ 种技术指标
4. **分析基本面**：评估估值、盈利能力、增长
5. **识别同行**：自动选择相关的竞争对手股票
6. **生成报告**：创建全面的 Markdown 分析
7. **保存输出**：将报告存储在您的当前目录中

## 分析方法论

该子代理在四个关键领域执行多维度分析：

### 1. 技术分析（权重：30%）
- 使用多个移动平均线评估趋势
- 动量指标（RSI、MACD、随机指标）
- 波动性分析（布林带、ATR）
- 支撑/阻力位（枢轴点）

### 2. 基本面分析（权重：40%）
- 估值指标（P/E、PEG、P/S、P/B、EV/EBITDA）
- 盈利能力（利润率、ROE、ROA）
- 增长指标（营收、盈利增长）
- 财务健康（流动性、债务比率、现金流）

### 3. 情绪与市场结构（权重：20%）
- 近期新闻情绪
- 分析师共识和目标价
- 期权流动分析
- 成交量和空头兴趣

### 4. 同行对比（权重：10%）
- 相对估值
- 竞争定位
- 市场份额趋势

## 输出

### JSON 输出
脚本返回包含以下内容的结构化 JSON 数据：
- 实时价格数据
- 所有技术指标
- 基本面指标
- 期权数据
- 同行对比数据

### Markdown 报告
当用作 Claude Code 子代理时，全面的分析报告会自动保存为：
```
stock_analysis_[股票代码]_[YYYY-MM-DD].md
```

示例：`stock_analysis_NVDA_2025-09-23.md`

**包含的示例报告：**
本仓库包含示例分析报告供参考：
- [`stock_analysis_NVDA_2025-09-23.md`](stock_analysis_NVDA_2025-09-23.md) - NVIDIA 全面分析 (10KB)
- [`stock_analysis_COIN_2025-11-11.md`](stock_analysis_COIN_2025-11-11.md) - Coinbase 分析及同行对比 (20KB)
- [`stock_analysis_BABA_2025-11-11_GLM4.6.md`](stock_analysis_BABA_2025-11-11_GLM4.6.md) - 阿里巴巴分析 (7KB)

这些示例展示了自动化分析报告的深度和格式。

## 评分系统

**综合评分（0-100）**：
- 80-100：强烈买入
- 65-79：买入
- 50-64：持有
- 35-49：减持
- 0-34：卖出

## 关键指标参考

### 估值阈值
- **市盈率（P/E）**：<15（低估）| 15-25（合理）| >25（成长溢价）
- **PEG 比率**：<1（低估）| 1-2（合理）| >2（高估）
- **市销率（P/S）**：<1（有吸引力）| 1-3（合理）| >3（昂贵）

### 盈利能力基准
- **毛利率**：>40%（优秀）| 20-40%（良好）| <20%（令人担忧）
- **净利率**：>20%（优秀）| 10-20%（良好）| <5%（疲弱）
- **ROE**：>20%（优秀）| 15-20%（良好）| <10%（较差）

### 技术指标
- **RSI**：<30（超卖）| 30-70（中性）| >70（超买）
- **看跌/看涨比率**：<0.5（看涨）| 0.7-1.3（中性）| >1.5（看跌）

## 代码结构

### 主要组件

**stock_analyzer.py**：核心分析模块
- `get_realtime_data(ticker)`：获取实时市场数据和指标
- `calculate_technical_indicators(ticker, period)`：计算 20+ 种技术指标
- `get_options_data(ticker)`：检索期权链数据
- `fetch_stock_data(ticker, peer_tickers)`：主要数据聚合函数
- `quick_price(ticker)`：快速价格查询工具

### 数据流程

1. 用户请求股票分析
2. 脚本通过 yfinance 获取实时数据
3. 从历史数据计算技术指标
4. 检索基本面指标和期权数据
5. 可选择获取同行对比数据
6. 返回结构化 JSON
7. Claude Code 子代理分析并生成 Markdown 报告

## 错误处理

agent 自动处理常见问题：

| 问题 | 处理方式 |
|------|---------|
| 缺少依赖 | 安装脚本会安装所有必需的包 |
| 速率限制 | API 调用之间自动延迟 |
| 市场闭市 | 返回最近可用的数据 |
| 无效股票代码 | 提供错误消息并建议检查代码 |
| API 不可用 | 优雅的错误处理和部分数据返回 |

## 文件结构

```
claude-stock-agent/
├── install.sh                          # 自动化安装脚本
├── stock_analyzer.py                   # 核心 Python 分析模块
├── us-stock-realtime.md               # Claude Code agent 定义
├── README.md                          # 英文说明文档
├── README_CN.md                       # 中文说明文档（本文件）
└── stock_analysis_*.md                # 生成的分析报告（示例）
```

**安装位置**（运行 install.sh 后）：
```
~/.claude/agents/
├── stock_analyzer.py                   # 分析引擎
└── us-stock-realtime.md               # Agent 配置
```

## 示例对话

### 与 Claude Code 的示例对话

**基本股票查询：**
```
你：AAPL 最新情况如何？

Claude：我将分析 Apple 当前的股票表现...
[生成全面的分析报告，保存为 stock_analysis_AAPL_2025-11-11.md]
```

**同行对比：**
```
你：对比 NVDA 与 AMD 和 Intel

Claude：我将比较 NVIDIA 与其半导体竞争对手...
[分析 NVDA、AMD、INTC 并进行并排指标对比]
```

**行业分析：**
```
你：分析特斯拉并与其他电动车制造商对比

Claude：我将分析 TSLA 并与 RIVN、LCID、NIO 和 XPEV 进行对比...
[生成全面的电动车行业对比]
```

## 限制

- 某些交易所的市场数据可能有 15-20 分钟延迟
- 期权数据的可用性取决于股票
- 同行对比限制为 6 只股票以避免速率限制
- 实时数据质量取决于 yfinance API 的可用性

## 免责声明

此工具仅用于教育和研究目的。提供的分析和建议不构成投资建议。在做出投资决定之前，请务必进行自己的尽职调查并咨询合格的财务顾问。

## 数据来源

所有市场数据均通过 yfinance Python 库从 Yahoo Finance 获取。

## 许可证

此项目是 Claude Code agent 生态系统的一部分。

## 版本

当前版本：1.0

## 支持

- **安装问题**：确保已安装 `uv` 并配置 Claude Code
- **Agent 无法工作**：验证文件是否在 `~/.claude/agents/` 目录中
- **数据问题**：在 Yahoo Finance 上检查股票代码的有效性
- **Claude Code 帮助**：参考 [Claude Code 文档](https://docs.claude.com/claude-code)

## 贡献

这是一个专门的 Claude Code 子代理。贡献时请：

1. 保持与 Claude Code agent 框架的兼容性
2. 遵循 `us-stock-realtime.md` 中的分析方法论
3. 确保所有数据获取使用 `uv run python`
4. 使用多个股票代码和市场条件进行测试
5. 更新任何新功能的文档

## 致谢

- 为 Claude Code 生态系统构建
- 市场数据由 [yfinance](https://github.com/ranaroussi/yfinance) 提供支持
- 使用 Yahoo Finance 作为数据源
