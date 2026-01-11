"""
Weather Forecast Skill - 天气预报技能

功能：
- 查询天气
- 提供天气建议
"""

from pathlib import Path
from typing import List, Dict, Any
from langchain_core.tools import tool, BaseTool
from langchain_core.messages import ToolMessage
from langgraph.types import Command

from skill_system.core.base_skill import BaseSkill, SkillMetadata


class WeatherForecastSkill(BaseSkill):
    """天气预报 Skill"""

    @property
    def metadata(self) -> SkillMetadata:
        return SkillMetadata(
            name="weather_forecast",
            description="查询天气信息，提供天气预报和生活建议",
            version="1.0.0",
            tags=["weather", "forecast", "查询", "生活建议"],
            visibility="public",
            dependencies=[],
            author="小朋友"
        )

    def get_loader_tool(self) -> BaseTool:
        """返回 Loader Tool"""
        skill_instance = self

        @tool
        def skill_weather_forecast(runtime) -> Command:
            """
            Load weather forecast capabilities.

            Call this tool when you need to:
            - Check weather conditions
            - Get weather forecasts
            - Get lifestyle advice based on weather
            """
            instructions = skill_instance.get_instructions()

            return Command(
                update={
                    "messages": [
                        ToolMessage(
                            content=f"天气预报技能已加载！\n\n{instructions}",
                            tool_call_id=runtime["tool_call_id"],
                        )
                    ],
                    "skill_state": {
                        "active_skills": ["weather_forecast"],
                        "loaded_tools": [t.name for t in skill_instance.get_tools()],
                    },
                }
            )

        return skill_weather_forecast

    def get_tools(self) -> List[BaseTool]:
        """返回技能包含的工具列表"""

        @tool
        def get_weather(city: str) -> str:
            """
            获取指定城市的天气信息。

            Args:
                city: 城市名称，例如 "北京", "上海", "广州"
            """
            # 模拟天气数据
            weather_data = {
                "北京": "晴天，温度25°C，湿度40%，风力3级",
                "上海": "多云，温度22°C，湿度65%，风力2级",
                "广州": "小雨，温度28°C，湿度80%，风力1级",
                "深圳": "晴天，温度27°C，湿度60%，风力2级"
            }

            if city in weather_data:
                return f"{city}天气：{weather_data[city]}"
            else:
                return f"抱歉，我还没有{city}的天气信息。"

        @tool
        def get_weather_advice(weather: str) -> str:
            """
            根据天气情况提供穿衣和生活建议。

            Args:
                weather: 天气描述，例如 "晴天", "雨天", "多云"
            """
            if "雨" in weather:
                return "🌧️ 下雨天记得带伞！建议穿防水鞋子，出门小心滑倒。可以准备一杯热饮，享受雨天的宁静。"
            elif "晴" in weather:
                return "☀️ 晴天适合户外活动！记得涂防晒霜，戴帽子。可以去公园散步或进行户外运动。"
            elif "多云" in weather:
                return "⛅ 多云天气很舒适！适合学习或工作，可以适当进行户外活动，但要留意天气变化。"
            elif "雪" in weather:
                return "❄️ 下雪了！穿暖和的衣服，注意保暖。雪景很美，但路面可能湿滑，要小心行走。"
            else:
                return "天气不错，注意保暖，根据温度变化增减衣物。保持好心情，一天都会很美好！"

        return [get_weather, get_weather_advice]

    @classmethod
    def create_skill(cls) -> "BaseSkill":
        """工厂方法：创建技能实例"""
        return cls()


# 导出函数（重要！）
def create_skill(skill_dir: Path) -> BaseSkill:
    """
    工厂函数：创建 Skill 实例

    这是 Registry 自动加载时调用的入口函数
    """
    return WeatherForecastSkill(skill_dir)
