import os
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

# ========== LLM配置（Doubao-Seed-1.8） ==========
DOUBAO_SEED_TOKEN = os.getenv("DOUBAO_SEED_TOKEN")
DOUBAO_API_URL = os.getenv("DOUBAO_API_URL", "https://api.doubao.com/v1/chat/completions")
DOUBAO_MODEL = "doubao-seed-1.8"
DOUBAO_TEMPERATURE = 0.1
DOUBAO_MAX_TOKENS = 1200

# ========== 数据源配置 ==========
# Tushare（盘后数据）
TUSHARE_TOKEN = os.getenv("TUSHARE_TOKEN")
# 新浪实时接口（固定前缀）
SINA_REALTIME_PREFIX = "https://hq.sinajs.cn/list="

# ========== 缓存配置 ==========
CACHE_FILE = "stock_cache.json"
CACHE_EXPIRE = int(os.getenv("CACHE_EXPIRE", "3600"))  # 1小时有效期

# ========== Web服务配置 ==========
WEB_HOST = os.getenv("WEB_HOST", "127.0.0.1")
WEB_PORT = int(os.getenv("WEB_PORT", "5000"))