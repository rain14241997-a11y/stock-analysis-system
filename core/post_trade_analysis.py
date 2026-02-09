import time
from utils.stock_data_fetcher import get_post_trade_data
from utils.cache_handler import check_cache, save_cache
from core.llm_client import call_doubao_api

def generate_post_trade_report(stock_input):
    """
    生成股票盘后复盘报告（独立函数，Web可直接调用）
    stock_input: 股票代码/名称
    返回：{"code": 0/1, "msg": "提示", "data": 报告/错误信息}
    """
    # 1. 获取盘后数据
    post_trade_data = get_post_trade_data(stock_input)
    if post_trade_data["error"]:
        return {
            "code": 1,
            "msg": "盘后数据获取失败",
            "data": post_trade_data["error"]
        }
    
    stock_code = post_trade_data["code"]
    report_type = "post_trade"  # 缓存类型：盘后
    
    # 2. 检查缓存
    cache_report = check_cache(stock_code, report_type)
    if cache_report:
        return {
            "code": 0,
            "msg": "命中盘后复盘缓存",
            "data": cache_report
        }
    
    # 3. 生成盘后复盘提示词
    prompt = f"""
    基于以下盘后数据，生成{post_trade_data['name']}（{stock_code}）的当日盘后复盘报告：
    【核心盘后数据】
    - 当日收盘价：{post_trade_data['close_price']}元
    - 5日均线：{post_trade_data['ma5']}元 | 10日均线：{post_trade_data['ma10']}元
    - 当日成交量：{post_trade_data['vol']}手
    - 复盘日期：{time.strftime('%Y-%m-%d')}

    【报告模板】
    ### {post_trade_data['name']}（{stock_code}）盘后复盘报告
    **复盘日期**：{time.strftime('%Y-%m-%d')}
    1. 当日走势总结：结合收盘价、均线、成交量，总结当日整体走势
    2. 技术面分析：基于均线系统（5/10日均线）判断短期趋势，给出支撑/压力位
    3. 量价分析：分析当日成交量与收盘价的匹配度，判断资金动向
    4. 板块对比：对比所属板块当日表现，判断个股相对强弱
    5. 后续操作建议：针对中短线，给出持仓/观望/买入/卖出建议，明确止盈止损规则
    6. 风险提示：行业/公司层面的潜在利空因素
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
        "msg": "盘后复盘报告生成成功",
        "data": report
    }