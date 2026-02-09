import json
import time
from config.settings import CACHE_FILE, CACHE_EXPIRE

def load_cache():
    """加载本地缓存文件"""
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_cache(stock_code, report_type, report):
    """保存缓存（区分实时/盘后报告类型）"""
    cache = load_cache()
    if stock_code not in cache:
        cache[stock_code] = {}
    cache[stock_code][report_type] = {
        "report": report,
        "cache_time": time.time()
    }
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)

def check_cache(stock_code, report_type):
    """检查缓存（按股票代码+报告类型）"""
    cache = load_cache()
    current_time = time.time()
    if stock_code in cache and report_type in cache[stock_code]:
        cache_data = cache[stock_code][report_type]
        if current_time - cache_data["cache_time"] < CACHE_EXPIRE:
            return cache_data["report"]
    return None