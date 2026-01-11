#!/usr/bin/env python3
"""
测试天气预报技能
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'skill_system_full'))

from skill_system import create_skill_agent, SkillSystemConfig
from skill_system.core.registry import SkillRegistry
from skill_system.models.deepseek_reasoner import DeepSeekReasonerChatModel

def test_weather_skill():
    """测试天气预报技能"""

    print("🌤️ 开始测试天气预报技能...")
    print("=" * 50)

    try:
        # 创建配置
        config = SkillSystemConfig(
            skills_dir="skill_system_full/skill_system/skills",  # 技能目录
            verbose=True,           # 启用详细日志
            auto_discover=True      # 自动发现技能
        )

        print("📁 技能目录:", config.skills_dir)
        print("🔍 自动发现:", config.auto_discover)
        print()

        # 创建机器人助手
        # 使用 DeepSeek 模型（如果有配置的话）
        try:
            model = DeepSeekReasonerChatModel(
                model="deepseek-reasoner",
                temperature=0.7
            )
            print("🤖 使用 DeepSeek 模型")
        except:
            print("⚠️  DeepSeek 模型不可用，使用模拟测试")
            model = None

        if model:
            agent = create_skill_agent(
                model=model,
                config=config
            )

            print("✅ 机器人助手创建成功！")
            print(f"📚 已加载技能数量：{len(agent.list_skills())}")

            # 列出所有技能
            skills = agent.list_skills()
            print("📋 所有技能：")
            for skill in skills:
                print(f"  - {skill}")

            # 测试天气查询
            print("\n🧪 开始测试天气功能...")

            test_cases = [
                "今天北京天气怎么样？",
                "上海适合穿什么衣服？",
                "下雨天要注意什么？",
                "广州现在是什么天气？"
            ]

            for i, question in enumerate(test_cases, 1):
                print(f"\n{i}. ❓ 问题：{question}")
                try:
                    result = agent.invoke({
                        "messages": [{"role": "user", "content": question}]
                    })
                    # 提取回答内容
                    if hasattr(result, 'content'):
                        answer = result.content
                    elif isinstance(result, dict) and 'messages' in result:
                        answer = result['messages'][-1].content if result['messages'] else "无回答"
                    else:
                        answer = str(result)

                    print(f"   🤖 回答：{answer[:200]}..." if len(str(answer)) > 200 else f"   🤖 回答：{answer}")

                except Exception as e:
                    print(f"   ❌ 错误：{e}")
        else:
            # 如果没有模型，直接测试技能注册
            print("🔧 测试技能注册...")
            registry = SkillRegistry()
            loaded_count = registry.discover_and_load(
                skills_dir=config.skills_dir,
                module_name="skill"
            )

            print(f"📦 成功加载 {loaded_count} 个技能")

            skills = registry.list_skills()
            print("📋 已注册技能：")
            for skill_name in skills:
                try:
                    metadata = registry.get_metadata(skill_name)
                    print(f"  - {skill_name}: {metadata.description}")
                except:
                    print(f"  - {skill_name}")

            # 直接测试工具
            print("\n🛠️ 直接测试天气工具...")

            if "weather_forecast" in skills:
                skill = registry.get("weather_forecast")
                tools = skill.get_tools()

                print(f"天气技能包含 {len(tools)} 个工具：")
                for tool in tools:
                    print(f"  - {tool.name}")

                # 测试 get_weather 工具
                print("\n🌤️ 测试 get_weather 工具：")
                weather_tool = tools[0]  # get_weather
                result = weather_tool.invoke({"city": "北京"})
                print(f"北京天气：{result}")

                # 测试 get_weather_advice 工具
                print("\n💡 测试 get_weather_advice 工具：")
                advice_tool = tools[1]  # get_weather_advice
                result = advice_tool.invoke({"weather": "晴天"})
                print(f"晴天建议：{result}")

                print("\n✅ 天气预报技能测试完成！")
            else:
                print("❌ 天气预报技能未找到")

    except Exception as e:
        print(f"❌ 测试失败：{e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_weather_skill()
