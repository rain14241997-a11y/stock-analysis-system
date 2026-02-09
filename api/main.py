from flask import Flask, request, jsonify
from core.realtime_analysis import generate_realtime_report
from core.post_trade_analysis import generate_post_trade_report
from config.settings import WEB_HOST, WEB_PORT

# 初始化Flask应用
app = Flask(__name__)

# ===================== 实时分析API（独立接口） =====================
@app.route("/api/realtime", methods=["POST"])
def realtime_api():
    """
    实时分析API接口
    请求参数：{"stock_input": "股票代码/名称"}
    返回：JSON格式结果
    """
    try:
        data = request.get_json()
        if not data or "stock_input" not in data:
            return jsonify({
                "code": 1,
                "msg": "参数错误，缺少stock_input",
                "data": ""
            })
        # 调用实时分析模块
        result = generate_realtime_report(data["stock_input"])
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "code": 1,
            "msg": "接口异常",
            "data": str(e)
        })

# ===================== 盘后复盘API（独立接口） =====================
@app.route("/api/post_trade", methods=["POST"])
def post_trade_api():
    """
    盘后复盘API接口
    请求参数：{"stock_input": "股票代码/名称"}
    返回：JSON格式结果
    """
    try:
        data = request.get_json()
        if not data or "stock_input" not in data:
            return jsonify({
                "code": 1,
                "msg": "参数错误，缺少stock_input",
                "data": ""
            })
        # 调用盘后复盘模块
        result = generate_post_trade_report(data["stock_input"])
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "code": 1,
            "msg": "接口异常",
            "data": str(e)
        })

# ===================== 健康检查接口 =====================
@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "code": 0,
        "msg": "服务正常运行",
        "data": ""
    })

# 启动Web服务
if __name__ == "__main__":
    app.run(host=WEB_HOST, port=WEB_PORT, debug=False)  # debug=False适配低配电脑