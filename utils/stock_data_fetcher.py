import requests
import time
import tushare as ts
from config.settings import TUSHARE_TOKEN, SINA_REALTIME_PREFIX

# 初始化Tushare（仅盘后数据用）
ts.set_token(TUSHARE_TOKEN)
pro = ts.pro_api()

# ===================== 实时数据获取（独立函数） =====================
def get_realtime_data(stock_input):
    """
    获取股票实时数据（新浪免费接口，仅交易时间可用）
    返回：标准化字典 | 含error的字典
    """
    try:
        # 1. 标准化股票代码/名称
        if stock_input.isdigit():
            stock_code = stock_input
            prefix = "sh" if stock_code.startswith("6") else "sz" if stock_code.startswith(("0", "3")) else ""
            if not prefix:
                return {"error": "股票代码格式错误（沪6/深0/3开头）"}
            # 获取股票名称
            ts_code = f"{stock_code}.SH" if prefix == "sh" else f"{stock_code}.SZ"
            stock_name = pro.stock_basic(ts_code=ts_code).iloc[0]["name"]
        else:
            # 按名称查代码
            stock_basic = pro.stock_basic(name=stock_input)
            if len(stock_basic) == 0:
                return {"error": f"未找到股票：{stock_input}"}
            stock_name = stock_basic.iloc[0]["name"]
            stock_code = stock_basic.iloc[0]["ts_code"].replace(".SH", "").replace(".SZ", "")
            prefix = "sh" if stock_basic.iloc[0]["ts_code"].endswith(".SH") else "sz"
        
        # 2. 调用新浪实时接口
        url = f"{SINA_REALTIME_PREFIX}{prefix}{stock_code}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/121.0.0.0 Safari/537.36"
        }
        res = requests.get(url, headers=headers, timeout=5)
        res.encoding = "gb2312"
        realtime_list = res.text.strip().split(",")
        
        if len(realtime_list) < 30:
            return {"error": "实时数据获取失败（非交易时间/股票代码错误）"}
        
        # 3. 解析实时数据（标准化输出）
        return {
            "code": stock_code,
            "name": stock_name,
            "real_price": round(float(realtime_list[3]), 2),
            "open_price": round(float(realtime_list[1]), 2),
            "high_price": round(float(realtime_list[4]), 2),
            "low_price": round(float(realtime_list[5]), 2),
            "vol": int(float(realtime_list[8])),
            "change": round(float(realtime_list[32]), 2),
            "amount": round(float(realtime_list[9])/10000, 2),
            "error": None
        }
    except Exception as e:
        return {"error": f"实时数据获取失败：{str(e)}"}

# ===================== 盘后数据获取（独立函数） =====================
def get_post_trade_data(stock_input):
    """
    获取股票盘后数据（Tushare免费接口，日级收盘数据）
    返回：标准化字典 | 含error的字典
    """
    try:
        # 1. 标准化股票代码/名称
        if stock_input.isdigit():
            stock_code = stock_input
            ts_code = f"{stock_code}.SH" if stock_code.startswith("6") else f"{stock_code}.SZ"
            stock_basic = pro.stock_basic(ts_code=ts_code)
        else:
            stock_basic = pro.stock_basic(name=stock_input)
            if len(stock_basic) == 0:
                return {"error": f"未找到股票：{stock_input}"}
            stock_code = stock_basic.iloc[0]["ts_code"].replace(".SH", "").replace(".SZ", "")
            ts_code = stock_basic.iloc[0]["ts_code"]
        
        # 2. 获取日级行情数据
        daily_data = pro.daily(
            ts_code=ts_code,
            start_date=str(int(time.strftime("%Y%m%d"))-10),
            end_date=time.strftime("%Y%m%d")
        )
        if len(daily_data) == 0:
            return {"error": "暂无盘后行情数据"}
        
        # 3. 解析盘后数据（标准化输出）
        latest = daily_data.iloc[0]
        return {
            "code": stock_code,
            "name": stock_basic.iloc[0]["name"],
            "close_price": round(float(latest["close"]), 2),
            "vol": int(latest["vol"]),
            "ma5": round(daily_data["close"].rolling(5).mean().iloc[0], 2) if len(daily_data)>=5 else round(float(latest["close"]), 2),
            "ma10": round(daily_data["close"].rolling(10).mean().iloc[0], 2) if len(daily_data)>=10 else round(float(latest["close"]), 2),
            "error": None
        }
    except Exception as e:
        return {"error": f"盘后数据获取失败：{str(e)}"}