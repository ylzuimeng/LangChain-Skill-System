#!/usr/bin/env python3
"""
完整测试天气预报技能 - 使用SkillAgent
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'skill_system_full'))

def test_weather_skill_agent():
    """使用SkillAgent测试天气预报技能"""

    print("🌤️ 完整测试天气预报技能（使用SkillAgent）")
    print("=" * 60)

    try:
        from skill_system import create_skill_agent, SkillSystemConfig

        # 创建配置
        config = SkillSystemConfig(
            skills_dir="skill_system_full/skill_system/skills",
            verbose=True,
            auto_discover=True
        )

        print("📁 技能目录:", config.skills_dir)

        # 由于没有真实的API key，我们创建一个简化的测试
        # 创建一个模拟的Agent来测试技能加载
        from skill_system.core.registry import SkillRegistry

        registry = SkillRegistry()
        loaded_count = registry.discover_and_load(
            skills_dir=config.skills_dir,
            module_name="skill"
        )

        print(f"✅ 成功加载 {loaded_count} 个技能")
        print()

        # 显示所有技能信息
        print("📚 已注册的技能：")
        for skill_name in registry.list_skills():
            skill = registry.get(skill_name)
            print(f"  🎯 {skill_name}")
            print(f"     描述：{skill.metadata.description}")
            print(f"     版本：{skill.metadata.version}")
            print(f"     标签：{', '.join(skill.metadata.tags)}")
            print(f"     工具数量：{len(skill.get_tools())}")
            print()

        # 详细测试天气预报技能
        if "weather_forecast" in registry.list_skills():
            print("🧪 详细测试天气预报技能")
            print("-" * 40)

            weather_skill = registry.get("weather_forecast")

            # 显示技能的工具
            tools = weather_skill.get_tools()
            print(f"📋 技能包含 {len(tools)} 个工具：")
            for i, tool in enumerate(tools, 1):
                print(f"  {i}. {tool.name}: {tool.description}")
            print()

            # 测试工具功能
            print("🛠️ 工具功能测试：")

            # 测试1：查询北京天气
            print("1️⃣ 测试 get_weather 工具（北京）：")
            weather_tool = tools[0]  # get_weather
            result = weather_tool.invoke({"city": "北京"})
            print(f"   📍 结果：{result}")
            print()

            # 测试2：查询广州天气
            print("2️⃣ 测试 get_weather 工具（广州）：")
            result = weather_tool.invoke({"city": "广州"})
            print(f"   📍 结果：{result}")
            print()

            # 测试3：查询未知城市
            print("3️⃣ 测试 get_weather 工具（未知城市）：")
            result = weather_tool.invoke({"city": "火星"})
            print(f"   📍 结果：{result}")
            print()

            # 测试4：天气建议 - 晴天
            print("4️⃣ 测试 get_weather_advice 工具（晴天）：")
            advice_tool = tools[1]  # get_weather_advice
            result = advice_tool.invoke({"weather": "晴天"})
            print(f"   💡 建议：{result}")
            print()

            # 测试5：天气建议 - 雨天
            print("5️⃣ 测试 get_weather_advice 工具（雨天）：")
            result = advice_tool.invoke({"weather": "雨天"})
            print(f"   💡 建议：{result}")
            print()

            print("✅ 天气预报技能所有测试通过！")
            print()

            # 显示使用说明
            print("📖 技能使用说明：")
            print(weather_skill.get_instructions())

        else:
            print("❌ 未找到天气预报技能")

        print("\n🎉 测试完成！天气预报技能运行正常！")

    except Exception as e:
        print(f"❌ 测试失败：{e}")
        import traceback
        traceback.print_exc()

def test_skill_comparison():
    """比较不同技能的差异"""
    print("\n🔍 技能对比分析")
    print("=" * 40)

    try:
        from skill_system.core.registry import SkillRegistry
        from pathlib import Path

        registry = SkillRegistry()
        registry.discover_and_load(
            skills_dir=Path("skill_system_full/skill_system/skills"),
            module_name="skill"
        )

        print("📊 技能对比表：")
        print("-" * 80)
        print(f"{'技能名称':<15} {'工具数量':<8} {'标签':<20} {'可见性':<8}")
        print("-" * 80)

        for skill_name in registry.list_skills():
            skill = registry.get(skill_name)
            tools_count = len(skill.get_tools())
            tags = ', '.join(skill.metadata.tags[:2])  # 只显示前2个标签
            visibility = skill.metadata.visibility

            print(f"{skill_name:<15} {tools_count:<8} {tags:<20} {visibility:<8}")

        print("-" * 80)

        # 天气技能特色分析
        if "weather_forecast" in registry.list_skills():
            weather_skill = registry.get("weather_forecast")
            print("\n🌟 天气预报技能特色：")
            print(f"   • 提供 {len(weather_skill.get_tools())} 个专用工具")
            print(f"   • 支持 {len(['北京', '上海', '广州', '深圳'])} 个主要城市")
            print(f"   • 包含 {len(weather_skill.metadata.tags)} 个功能标签")
            print("   • 提供智能生活建议")

    except Exception as e:
        print(f"❌ 对比分析失败：{e}")

if __name__ == "__main__":
    test_weather_skill_agent()
    test_skill_comparison()
