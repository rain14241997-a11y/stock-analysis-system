import time
from utils.stock_data_fetcher import get_realtime_data
from utils.cache_handler import check_cache, save_cache
from core.llm_client import call_doubao_api

def generate_realtime_report(stock_input):
    """
    生成股票实时分析报告（独立函数，Web可直接调用）
    stock_input: 股票代码/名称
    返回：{"code": 0/1, "msg": "提示", "data": 报告/错误信息}
    """
    # 1. 获取实时数据
    realtime_data = get_realtime_data(stock_input)
    if realtime_data["error"]:
        return {
            "code": 1,
            "msg": "实时数据获取失败",
            "data": realtime_data["error"]
        }
    
    stock_code = realtime_data["code"]
    report_type = "realtime"  # 缓存类型：实时
    
    # 2. 检查缓存
    cache_report = check_cache(stock_code, report_type)
    if cache_report:
        return {
            "code": 0,
            "msg": "命中实时分析缓存",
            "data": cache_report
        }
    
    # 3. 生成实时分析提示词
    prompt = f"""
    基于以下实时数据，生成{realtime_data['name']}（{stock_code}）的盘中实时分析报告：
    【核心实时数据】
    - 实时价格：{realtime_data['real_price']}元
    - 今开/最高/最低：{realtime_data['open_price']}/{realtime_data['high_price']}/{realtime_data['low_price']}元
    - 涨跌幅：{realtime_data['change']}%
    - 实时成交量：{realtime_data['vol']}手
    - 成交额：{realtime_data['amount']}万元
    - 分析时间：{time.strftime('%Y-%m-%d %H:%M:%S')}

    【报告模板】
    ### {realtime_data['name']}（{stock_code}）实时分析报告
    **分析时间**：{time.strftime('%Y-%m-%d %H:%M:%S')}
    1. 盘中走势分析：结合实时价格、涨跌幅、成交量，判断当前盘中趋势（冲高/回落/横盘）
    2. 关键价位参考：盘中支撑位（基于实时最低价/均价）、压力位（基于实时最高价/均价）
    3. 量价关系分析：判断实时成交量与价格变化是否匹配（放量上涨/缩量下跌等）
    4. 盘中操作建议：针对短线交易，给出持仓/减仓/加仓/观望建议，明确止盈止损参考
    5. 风险提示：盘中潜在波动风险（如大盘影响、板块轮动等）
    """
    
    # 4. 调用LLM生成报告
    report = call_doubao_api(prompt)
    if "失败" in report or "超时" in report:
        return {
            "code": 1,
            "msg": "LLM接口调用失败",
            "data": report
        }
    
    # 5. 保存缓存
    save_cache(stock_code, report_type, report)
    
    # 6. 返回标准化结果
    return {
        "code": 0,
        "msg": "实时分析报告生成成功",
        "data": report
    }