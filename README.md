# 股票分析系统

股票分析系统 - 实时分析与盘后复盘

## 项目介绍

本系统是一个功能完整的股票分析工具，集成了实时数据分析和盘后复盘功能，使用了Doubao-Seed-1.8大语言模型提供智能分析。

## 核心功能

1. **实时分析**：获取股票实时数据，生成盘中实时分析报告
2. **盘后复盘**：获取日级收盘数据，生成盘后复盘报告
3. **智能分析**：集成Doubao-Seed-1.8模型，提供专业股票分析
4. **缓存机制**：本地缓存分析报告，提高响应速度
5. **Web API**：提供RESTful接口，支持HTTP请求

## 技术栈

- **后端框架**：Flask 2.3.3
- **数据处理**：Pandas
- **股票数据**：Tushare 1.2.89
- **LLM集成**：Doubao-Seed-1.8
- **环境管理**：python-dotenv 1.0.0

## 项目结构

```
stock-analysis-system/
├── config/                  # 配置文件夹
│   └── settings.py          # 全局配置
├── core/                    # 核心业务模块
│   ├── realtime_analysis.py # 实时分析模块
│   ├── post_trade_analysis.py # 盘后复盘模块
│   └── llm_client.py        # LLM调用模块
├── utils/                   # 通用工具模块
│   ├── cache_handler.py     # 缓存工具
│   └── stock_data_fetcher.py # 数据获取工具
├── api/                     # Web接口层
│   └── main.py              # Web服务入口
├── .env                     # 密钥文件（本地配置）
├── .gitignore               # Git忽略文件
├── README.md                # 项目说明
└── requirements.txt         # 依赖清单
```

## 快速开始

1. **克隆项目**
   ```bash
   git clone git@github.com:rain14241997-a11y/stock-analysis-system.git
   cd stock-analysis-system
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置API密钥**
   在`.env`文件中填写您的API密钥：
   ```
   DOUBAO_SEED_TOKEN=your_doubao_api_key
   TUSHARE_TOKEN=your_tushare_api_key
   ```

4. **启动服务**
   ```bash
   python api/main.py
   ```

## API接口

### 1. 健康检查
- **URL**：`GET /api/health`
- **返回**：服务状态

### 2. 实时分析
- **URL**：`POST /api/realtime`
- **参数**：`{"stock_input": "股票代码/名称"}`
- **返回**：实时分析报告

### 3. 盘后复盘
- **URL**：`POST /api/post_trade`
- **参数**：`{"stock_input": "股票代码/名称"}`
- **返回**：盘后复盘报告

## 版本说明

- **v1.0**：初始版本，实现了核心功能

## 注意事项

- 实时分析接口仅在交易时间可用
- 盘后复盘接口需要Tushare数据支持
- 系统会自动缓存分析报告，提高响应速度
- 如果遇到API调用失败，请检查网络连接和API密钥是否正确

## 许可证

MIT License
