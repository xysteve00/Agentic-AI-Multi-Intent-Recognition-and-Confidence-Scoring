class ConfidenceCalibrator:
    """置信度校准器"""
    
    def __init__(self):
        self.thresholds = {
            "high": 0.85,    # 高置信度
            "medium": 0.6,   # 中等置信度
            "low": 0.3       # 低置信度
        }
    
    def calibrate(self, intent, confidence):
        """校准置信度"""
        if confidence >= self.thresholds["high"]:
            return {
                "intent": intent,
                "confidence": confidence,
                "level": "high",
                "action": "直接执行",
                "message": None
            }
        
        elif confidence >= self.thresholds["medium"]:
            return {
                "intent": intent,
                "confidence": confidence,
                "level": "medium",
                "action": "二次确认",
                "message": f"您是想{intent}吗？"
            }
        
        elif confidence >= self.thresholds["low"]:
            return {
                "intent": intent,
                "confidence": confidence,
                "level": "low",
                "action": "提供选项",
                "message": f"您可能想：\n1. {intent}\n2. 其他...\n请选择"
            }
        
        else:
            return {
                "intent": "未知",
                "confidence": confidence,
                "level": "very_low",
                "action": "拒绝识别",
                "message": "抱歉，我没太理解，能换个说法吗？"
            }

# 使用示例
calibrator = ConfidenceCalibrator()

# 测试不同置信度
test_cases = [
    ("查询天气", 0.95),
    ("订票", 0.7),
    ("退款", 0.4),
    ("未知意图", 0.1)
]

for intent, conf in test_cases:
    result = calibrator.calibrate(intent, conf)
    print(f"意图: {intent}, 置信度: {conf}")
    print(f"处理方式: {result['action']}")
    if result['message']:
        print(f"消息: {result['message']}")
    print()
