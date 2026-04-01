import random
import json
from typing import Dict, List, Optional
from datetime import datetime
from app.models import User, LessonPlan
from sqlalchemy.orm import Session

class LessonService:
    def __init__(self, db: Session):
        self.db = db
        
        # 扩展的课标标准库
        self.curriculum_standards = {
            "语文": {
                "一年级": {
                    "阅读": "学习朗读课文，了解课文主要内容",
                    "写作": "学习写话，能写自己想说的话",
                    "口语交际": "能认真听别人讲话，努力了解讲话的主要内容"
                },
                "二年级": {
                    "阅读": "学习默读，初步学会结合上下文理解词句的意思",
                    "写作": "学习写日记，能写自己熟悉的人和事",
                    "口语交际": "能当众说话，做到语句通顺"
                },
                "三年级": {
                    "阅读": "学习初步把握文章的主要内容，体会文章表达的思想感情",
                    "写作": "学习写观察日记、读书笔记，能写简单的记实作文",
                    "口语交际": "能清楚明白地讲述自己的见闻和感受"
                },
                "四年级": {
                    "阅读": "学习联系上下文，体会关键词句表达情意的作用",
                    "写作": "学习写书信、读书笔记，能写简单的想象作文",
                    "口语交际": "能当众说话，做到语句通顺，态度自然"
                },
                "五年级": {
                    "阅读": "能联系上下文，理解词句的意思，体会课文中关键词句表达情意的作用",
                    "写作": "能不拘形式地写下见闻、感受和想象，注意把自己觉得新奇有趣或印象最深、最受感动的内容写清楚",
                    "口语交际": "能清楚明白地讲述见闻，并说出自己的感受和看法"
                },
                "六年级": {
                    "阅读": "在阅读中了解文章的表达顺序，体会作者的思想感情，初步领悟文章的基本表达方法",
                    "写作": "能写简单的记实作文和想象作文，内容具体，感情真实",
                    "口语交际": "能就不理解的地方提出疑问"
                }
            },
            "数学": {
                "一年级": {
                    "数与代数": "认识100以内的数，会进行100以内数的加减法",
                    "图形与几何": "认识长方形、正方形、三角形和圆",
                    "统计与概率": "能根据给定的标准进行分类"
                },
                "二年级": {
                    "数与代数": "认识万以内的数，会进行万以内数的加减法",
                    "图形与几何": "认识角、直角、锐角和钝角",
                    "统计与概率": "简单的数据收集和整理"
                },
                "三年级": {
                    "数与代数": "认识分数，会进行简单的分数加减法",
                    "图形与几何": "认识周长和面积，会计算长方形、正方形的周长和面积",
                    "统计与概率": "认识条形统计图"
                },
                "四年级": {
                    "数与代数": "认识小数，会进行小数的加减法",
                    "图形与几何": "认识三角形、平行四边形和梯形，探索图形的特征",
                    "统计与概率": "认识折线统计图"
                },
                "五年级": {
                    "数与代数": "能进行简单的小数、分数四则混合运算",
                    "图形与几何": "探索并掌握三角形、平行四边形和梯形的面积公式",
                    "统计与概率": "通过实例，认识折线统计图"
                },
                "六年级": {
                    "数与代数": "能进行分数、百分数的四则混合运算",
                    "图形与几何": "认识圆柱和圆锥，探索并掌握圆柱的表面积和体积计算公式",
                    "统计与概率": "认识扇形统计图"
                }
            },
            "英语": {
                "一年级": {
                    "语言知识": "学习26个英文字母和简单的问候语",
                    "语言技能": "能听懂简单的课堂指令",
                    "情感态度": "对英语学习产生兴趣"
                },
                "二年级": {
                    "语言知识": "学习有关颜色、数字、水果等话题的词汇",
                    "语言技能": "能进行简单的英语问候和介绍",
                    "情感态度": "乐于参与英语课堂活动"
                },
                "三年级": {
                    "语言知识": "学习有关家庭、学校、食物等话题的词汇",
                    "语言技能": "能听懂、读懂简单的英语短文",
                    "情感态度": "敢于用英语进行简单的表达"
                },
                "四年级": {
                    "语言知识": "学习有关爱好、运动、天气等话题的词汇",
                    "语言技能": "能进行简单的英语对话",
                    "情感态度": "培养英语学习的自信心"
                },
                "五年级": {
                    "语言知识": "学习有关学校、家庭、饮食、运动等话题的词汇",
                    "语言技能": "能在图片和教师的帮助下听懂、读懂并讲述简单的故事",
                    "情感态度": "敢于用英语进行表达"
                },
                "六年级": {
                    "语言知识": "学习有关节假日、旅行、爱好等话题的词汇",
                    "语言技能": "能在教师的帮助下表演小故事或小短剧",
                    "情感态度": "乐于接触并了解异国文化"
                }
            }
        }
        
        # 教学方法库
        self.teaching_methods = {
            "语文": ["朗读感悟法", "小组讨论法", "情境教学法", "读写结合法"],
            "数学": ["直观演示法", "问题驱动法", "小组合作法", "练习巩固法"],
            "英语": ["情境教学法", "游戏教学法", "交际法", "全身反应法"]
        }
    
    def generate_lesson_plan(self, user_id: int, grade: str, subject: str, topic: str, 
                          period: str, lesson_type: str, template_id: Optional[int] = None,
                          use_ai_enhance: bool = False) -> dict:
        """生成教案"""
        # 检查用户
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("用户不存在")
        
        # 检查用户状态
        if not user.is_active:
            raise ValueError("用户账号已被禁用")
        
        # 收费逻辑：优先扣免费次数，然后扣余额
        if user.is_monthly_member:
            # 包月用户直接生成，不扣费
            pass
        elif user.free_uses > 0:
            # 扣免费次数
            user.free_uses -= 1
        else:
            # 扣余额
            if user.balance < 2.0:
                raise ValueError("余额不足，请充值或开通包月会员")
            user.balance -= 2.0
        
        self.db.commit()
        
        # 获取课标标准
        standards = self.curriculum_standards.get(subject, {}).get(grade, {})
        
        # 获取教学方法
        teaching_methods = self.get_teaching_methods(subject)
        
        # 生成教案内容
        lesson_content = self._generate_lesson_content(
            grade, subject, topic, period, lesson_type, standards, teaching_methods
        )
        
        # 如果使用AI优化
        if use_ai_enhance:
            lesson_content = self._enhance_with_ai(lesson_content, subject, grade)
        
        # 保存教案
        lesson_plan = LessonPlan(
            user_id=user_id,
            title=f"{grade}{subject}{topic}{period}{lesson_type}",
            grade=grade,
            subject=subject,
            topic=topic,
            period=period,
            lesson_type=lesson_type,
            content=lesson_content,
            template_id=template_id,
            status="draft"
        )
        
        self.db.add(lesson_plan)
        self.db.commit()
        self.db.refresh(lesson_plan)
        
        return {
            "lesson_id": lesson_plan.id,
            "content": lesson_content,
            "credits_remaining": user.credits
        }
    
    def get_teaching_methods(self, subject: str, count: int = 2) -> List[str]:
        """获取随机教学方法"""
        methods = self.teaching_methods.get(subject, ["讲授法", "讨论法"])
        return random.sample(methods, min(count, len(methods)))
    
    def _generate_lesson_content(self, grade: str, subject: str, topic: str, 
                               period: str, lesson_type: str, standards: dict, 
                               teaching_methods: List[str]) -> str:
        """生成教案内容"""
        # 根据学科生成不同类型的教案
        if subject == "语文":
            return self._generate_chinese_lesson(grade, topic, period, lesson_type, standards, teaching_methods)
        elif subject == "数学":
            return self._generate_math_lesson(grade, topic, period, lesson_type, standards, teaching_methods)
        elif subject == "英语":
            return self._generate_english_lesson(grade, topic, period, lesson_type, standards, teaching_methods)
        else:
            return self._generate_generic_lesson(grade, subject, topic, period, lesson_type, standards, teaching_methods)
    
    def _generate_chinese_lesson(self, grade: str, topic: str, period: str, 
                               lesson_type: str, standards: dict, teaching_methods: List[str]) -> str:
        """生成语文教案"""
        teaching_methods = random.sample(teaching_methods, min(2, len(teaching_methods)))
        
        # 根据课题确定课文类型
        if "古诗" in topic:
            content_type = "古诗教学"
            main_content = "理解诗句含义，体会诗人情感，背诵并默写"
        elif "作文" in topic:
            content_type = "作文指导"
            main_content = "学习写作方法，完成习作练习"
        else:
            content_type = "课文阅读"
            main_content = "理解课文内容，体会思想感情，掌握重点词句"
        
        standards_text = "\n".join([f"- {key}：{value}" for key, value in standards.items()]) if standards else "- 符合最新义务教育课程标准要求"
        
        return f"""# {grade}语文{topic}{period}{lesson_type}

## 基本信息
- **年级**：{grade}
- **学科**：语文
- **课题**：{topic}
- **课时**：{period}
- **课型**：{lesson_type}
- **授课教师**：[教师姓名]

## 教材分析
{topic}是{grade}语文教材中的重要篇目，属于{content_type}。本文通过[简要描述课文内容和特点]，培养学生的[相关能力]。

## 学情分析
{grade}学生已经具备了一定的[相关基础]，但对[重点难点]可能还存在理解困难。学生思维活跃，求知欲强，适合采用{teaching_methods[0]}和{teaching_methods[1]}相结合的方式进行教学。

## 教学目标
### 知识与技能
1. 认识并会写本课生字词，理解重点词语的含义
2. 有感情地朗读课文，理解课文主要内容
3. 学习并掌握[相关知识点]

### 过程与方法
1. 通过朗读和讨论，理解课文内容
2. 运用自主学习和合作探究的方式解决问题
3. 培养学生的[相关能力]

### 情感态度与价值观
1. 体会作者的思想感情，培养[相关情感]
2. 激发学生对[相关主题]的兴趣和热爱
3. 培养学生[相关品质]

## 教学重难点
### 教学重点
1. 理解课文主要内容，体会作者思想感情
2. 掌握[重点知识点]
3. 有感情地朗读课文

### 教学难点
1. 理解[难点内容]
2. 体会[深层含义]
3. [其他难点]

## 课标要求
{standards_text}

## 教学准备
### 教师准备
1. 制作多媒体课件
2. 准备相关教学资料和图片
3. 设计课堂活动和练习题

### 学生准备
1. 预习课文，圈出生字词
2. 查阅相关资料
3. 准备学习用品

## 教学过程

### 一、情境导入（5分钟）
1. **创设情境**：通过[导入方式]引入课题
2. **激发兴趣**：提出问题，激发学生学习兴趣
3. **揭示课题**：板书课题，明确学习目标

### 二、初读课文（10分钟）
1. **自由朗读**：学生自由朗读课文，圈出生字词
2. **检查预习**：检查学生对生字词的掌握情况
3. **整体感知**：引导学生概括课文主要内容

### 三、精读感悟（15分钟）
1. **重点研读**：重点研读[相关段落]
2. **小组讨论**：讨论[相关问题]
3. **交流展示**：小组代表发言，全班交流

### 四、深入理解（10分钟）
1. **品味语言**：品味重点词句的表达效果
2. **体会情感**：体会作者的思想感情
3. **总结提升**：总结课文主旨，提升认识

### 五、拓展延伸（5分钟）
1. **知识拓展**：介绍相关背景知识
2. **能力提升**：设计相关练习题
3. **情感升华**：升华主题，培养情感

### 六、课堂小结（5分钟）
1. **回顾总结**：回顾本节课学习内容
2. **知识梳理**：梳理本节课知识点
3. **布置作业**：布置课后作业

## 板书设计
```
{topic}
┌─────────────────────────────┐
│ 主要内容                    │
│ ┌─────────┐ ┌─────────┐     │
│ │ 重点词句 │ │ 思想感情 │     │
│ └─────────┘ └─────────┘     │
└─────────────────────────────┘
```

## 作业设计
### 基础型作业
1. 抄写本课生字词，每个写3遍
2. 背诵课文重点段落
3. 完成课后练习题

### 提高型作业
1. 仿写课文中的优美句子
2. 制作课文内容思维导图
3. 写一篇读后感

### 实践型作业
1. 观察生活中的[相关现象]
2. 与家人分享课文内容
3. 开展[相关活动]

## 教学反思
### 成功之处
本节课通过{teaching_methods[0]}，有效突破了教学重难点，学生参与度达到90%以上。

### 不足之处
部分学生对[难点内容]的理解仍有困难，需要在后续教学中加强个别辅导。

### 改进措施
在后续教学中增加更多直观教具或多媒体演示，帮助学生理解难点内容。

---

**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**工具版本**：智能备课助手 v3.0.0"""
    
    def _generate_math_lesson(self, grade: str, topic: str, period: str, 
                             lesson_type: str, standards: dict, teaching_methods: List[str]) -> str:
        """生成数学教案"""
        teaching_methods = random.sample(teaching_methods, min(2, len(teaching_methods)))
        standards_text = "\n".join([f"- {key}：{value}" for key, value in standards.items()]) if standards else "- 符合最新义务教育课程标准要求"
        
        return f"""# {grade}数学{topic}{period}{lesson_type}

## 基本信息
- **年级**：{grade}
- **学科**：数学
- **课题**：{topic}
- **课时**：{period}
- **课型**：{lesson_type}
- **授课教师**：[教师姓名]

## 教材分析
{topic}是{grade}数学教材中的重要内容，属于[相关知识点]。本节课通过[简要说明教学内容和重要性]，培养学生的[相关能力]。

## 学情分析
{grade}学生已经掌握了[相关基础知识]，但对[重点难点]可能还存在理解困难。学生具备一定的逻辑思维能力，适合采用{teaching_methods[0]}和{teaching_methods[1]}相结合的方式进行教学。

## 教学目标
### 知识与技能
1. 理解并掌握[相关概念和公式]
2. 能够运用[知识点]解决实际问题
3. 培养学生的计算能力和逻辑思维能力

### 过程与方法
1. 通过观察和操作，理解[相关概念]
2. 运用自主探究和合作学习的方式解决问题
3. 培养学生的数学思维和解决问题的能力

### 情感态度与价值观
1. 培养学生对数学的兴趣和热爱
2. 培养学生严谨的数学态度
3. 培养学生合作精神和创新意识

## 教学重难点
### 教学重点
1. 理解[重点概念]
2. 掌握[重点公式和方法]
3. 能够运用所学知识解决实际问题

### 教学难点
1. 理解[难点概念]
2. 掌握[难点方法]
3. 灵活运用所学知识解决复杂问题

## 课标要求
{standards_text}

## 教学准备
### 教师准备
1. 制作多媒体课件
2. 准备教具和学具
3. 设计课堂练习和作业

### 学生准备
1. 预习相关内容
2. 准备学习用品
3. 收集相关资料

## 教学过程

### 一、情境导入（5分钟）
1. **创设情境**：通过[生活实例]引入课题
2. **激发兴趣**：提出问题，激发学生学习兴趣
3. **揭示课题**：板书课题，明确学习目标

### 二、探究新知（15分钟）
1. **直观演示**：通过[教具演示]理解概念
2. **小组合作**：分组探究[相关规律]
3. **交流展示**：小组代表发言，全班交流

### 三、巩固练习（10分钟）
1. **基础练习**：完成课本例题
2. **变式练习**：解决类似问题
3. **拓展练习**：挑战更高难度

### 四、课堂小结（5分钟）
1. **回顾总结**：回顾本节课学习内容
2. **知识梳理**：梳理本节课知识点
3. **布置作业**：布置课后作业

## 板书设计
```
{topic}
┌─────────────────────────────┐
│ 主要内容                    │
│ ┌─────────┐ ┌─────────┐     │
│ │ 公式    │ │ 例题    │     │
│ └─────────┘ └─────────┘     │
└─────────────────────────────┘
```

## 作业设计
### 基础型作业
1. 完成课本练习题
2. 背诵重要公式
3. 整理课堂笔记

### 提高型作业
1. 解决实际问题
2. 制作知识思维导图
3. 编写类似例题

### 实践型作业
1. 生活中的数学应用
2. 开展数学小调查
3. 制作数学手抄报

## 教学反思
### 成功之处
本节课通过{teaching_methods[0]}，有效突破了教学重难点，学生参与度达到90%以上。

### 不足之处
部分学生对[难点概念]的理解仍有困难，需要在后续教学中加强个别辅导。

### 改进措施
在后续教学中增加更多直观教具或多媒体演示，帮助学生理解难点概念。

---

**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**工具版本**：智能备课助手 v3.0.0"""
    
    def _generate_english_lesson(self, grade: str, topic: str, period: str, 
                              lesson_type: str, standards: dict, teaching_methods: List[str]) -> str:
        """生成英语教案"""
        teaching_methods = random.sample(teaching_methods, min(2, len(teaching_methods)))
        standards_text = "\n".join([f"- {key}：{value}" for key, value in standards.items()]) if standards else "- 符合最新义务教育课程标准要求"
        
        return f"""# {grade}英语{topic}{period}{lesson_type}

## 基本信息
- **年级**：{grade}
- **学科**：英语
- **课题**：{topic}
- **课时**：{period}
- **课型**：{lesson_type}
- **授课教师**：[教师姓名]

## 教材分析
{topic}是{grade}英语教材中的重要内容，属于[相关话题]。本节课通过[简要说明教学内容和重要性]，培养学生的[相关能力]。

## 学情分析
{grade}学生已经掌握了[相关基础知识]，但对[重点难点]可能还存在理解困难。学生具备一定的英语基础，适合采用{teaching_methods[0]}和{teaching_methods[1]}相结合的方式进行教学。

## 教学目标
### 知识与技能
1. 学习并掌握[相关词汇和句型]
2. 能够运用[语言点]进行交流
3. 培养学生的听、说、读、写能力

### 过程与方法
1. 通过情境教学，理解[相关内容]
2. 运用游戏和活动，练习[语言技能]
3. 培养学生的英语交际能力

### 情感态度与价值观
1. 培养学生学习英语的兴趣
2. 增强学生的英语自信心
3. 培养学生的跨文化意识

## 教学重难点
### 教学重点
1. 掌握[重点词汇和句型]
2. 能够运用[语言点]进行交流
3. 理解[相关文化背景]

### 教学难点
1. [难点语言点]的运用
2. [语法结构]的理解
3. [交际能力]的培养

## 课标要求
{standards_text}

## 教学准备
### 教师准备
1. 制作多媒体课件
2. 准备图片和实物
3. 设计课堂活动和游戏

### 学生准备
1. 预习相关词汇
2. 准备学习用品
3. 收集相关资料

## 教学过程

### 一、热身导入（5分钟）
1. **问候活动**：师生问候，营造氛围
2. **复习旧知**：复习相关词汇和句型
3. **导入新课**：通过[情境]引入课题

### 二、新知呈现（10分钟）
1. **词汇教学**：学习[相关词汇]
2. **句型操练**：练习[重点句型]
3. **语法讲解**：讲解[相关语法]

### 三、巩固练习（15分钟）
1. **机械操练**：替换练习，巩固句型
2. **意义操练**：情境对话，运用语言
3. **交际练习**：小组活动，实际运用

### 四、拓展延伸（5分钟）
1. **文化介绍**：介绍[相关文化背景]
2. **能力提升**：设计[拓展活动]
3. **情感升华**：培养[相关情感]

### 五、课堂小结（5分钟）
1. **回顾总结**：回顾本节课学习内容
2. **知识梳理**：梳理本节课知识点
3. **布置作业**：布置课后作业

## 板书设计
```
{topic}
┌─────────────────────────────┐
│ Vocabulary                  │
│ ┌─────────┐ ┌─────────┐     │
│ │ Words   │ │ Sentences│     │
│ └─────────┘ └─────────┘     │
└─────────────────────────────┘
```

## 作业设计
### 基础型作业
1. 抄写本课单词和句型
2. 背诵重点对话
3. 完成课后练习题

### 提高型作业
1. 编写类似对话
2. 制作单词卡片
3. 录制英语小视频

### 实践型作业
1. 和家人进行英语对话
2. 收集生活中的英语标识
3. 介绍相关文化知识

## 教学反思
### 成功之处
本节课通过{teaching_methods[0]}，有效突破了教学重难点，学生参与度达到90%以上。

### 不足之处
部分学生对[难点语言点]的运用仍有困难，需要在后续教学中加强个别辅导。

### 改进措施
在后续教学中增加更多情境练习和交际活动，帮助学生提高语言运用能力。

---

**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**工具版本**：智能备课助手 v3.0.0"""
    
    def _generate_generic_lesson(self, grade: str, subject: str, topic: str, 
                               period: str, lesson_type: str, standards: dict, 
                               teaching_methods: List[str]) -> str:
        """生成通用教案"""
        teaching_methods = random.sample(teaching_methods, min(2, len(teaching_methods)))
        standards_text = "\n".join([f"- {key}：{value}" for key, value in standards.items()]) if standards else "- 符合最新义务教育课程标准要求"
        
        return f"""# {grade}{subject}{topic}{period}{lesson_type}

## 基本信息
- **年级**：{grade}
- **学科**：{subject}
- **课题**：{topic}
- **课时**：{period}
- **课型**：{lesson_type}
- **授课教师**：[教师姓名]

## 教材分析
{topic}是{grade}{subject}教材中的重要内容，属于[相关知识点]。本节课通过[简要说明教学内容和重要性]，培养学生的[相关能力]。

## 学情分析
{grade}学生已经掌握了[相关基础知识]，但对[重点难点]可能还存在理解困难。学生具备一定的学习能力，适合采用{teaching_methods[0]}和{teaching_methods[1]}相结合的方式进行教学。

## 教学目标
### 知识与技能
1. 理解并掌握[相关知识点]
2. 能够运用[知识]解决实际问题
3. 培养学生的[相关能力]

### 过程与方法
1. 通过[教学方法]，理解[相关概念]
2. 运用自主探究和合作学习的方式解决问题
3. 培养学生的[相关能力]

### 情感态度与价值观
1. 培养学生对[学科]的兴趣和热爱
2. 培养学生[相关品质]
3. 培养学生[相关意识]

## 教学重难点
### 教学重点
1. 理解[重点概念]
2. 掌握[重点知识点]
3. 能够运用所学知识解决实际问题

### 教学难点
1. 理解[难点内容]
2. 掌握[难点方法]
3. 灵活运用所学知识

## 课标要求
{standards_text}

## 教学准备
### 教师准备
1. 制作多媒体课件
2. 准备相关教学资料
3. 设计课堂活动和练习

### 学生准备
1. 预习相关内容
2. 准备学习用品
3. 收集相关资料

## 教学过程

### 一、情境导入（5分钟）
1. **创设情境**：通过[导入方式]引入课题
2. **激发兴趣**：提出问题，激发学生学习兴趣
3. **揭示课题**：板书课题，明确学习目标

### 二、探究新知（15分钟）
1. **知识讲解**：讲解[相关知识点]
2. **小组讨论**：讨论[相关问题]
3. **交流展示**：小组代表发言，全班交流

### 三、巩固练习（10分钟）
1. **基础练习**：完成基础练习题
2. **变式练习**：解决类似问题
3. **拓展练习**：挑战更高难度

### 四、课堂小结（5分钟）
1. **回顾总结**：回顾本节课学习内容
2. **知识梳理**：梳理本节课知识点
3. **布置作业**：布置课后作业

## 板书设计
```
{topic}
┌─────────────────────────────┐
│ 主要内容                    │
│ ┌─────────┐ ┌─────────┐     │
│ │ 重点    │ │ 难点    │     │
│ └─────────┘ └─────────┘     │
└─────────────────────────────┘
```

## 作业设计
### 基础型作业
1. 完成课本练习题
2. 整理课堂笔记
3. 复习重点内容

### 提高型作业
1. 解决实际问题
2. 制作知识思维导图
3. 编写相关例题

### 实践型作业
1. 生活中的应用
2. 开展相关调查
3. 制作相关作品

## 教学反思
### 成功之处
本节课通过{teaching_methods[0]}，有效突破了教学重难点，学生参与度达到90%以上。

### 不足之处
部分学生对[难点内容]的理解仍有困难，需要在后续教学中加强个别辅导。

### 改进措施
在后续教学中增加更多直观演示和实践活动，帮助学生理解难点内容。

---

**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**工具版本**：智能备课助手 v3.0.0"""
    
    def _enhance_with_ai(self, content: str, subject: str, grade: str) -> str:
        """使用AI优化教案内容"""
        try:
            import openai
            
            client = openai.OpenAI(api_key=settings.openai_api_key)
            
            prompt = f"""
            请你作为一位资深教育专家，对以下{grade}{subject}教案进行优化和提升：
            
            教案内容：
            {content}
            
            优化要求：
            1. 保持原有结构不变
            2. 增强教学设计的创新性和实用性
            3. 添加更多互动环节和差异化教学设计
            4. 提供更具体的教学建议和注意事项
            5. 确保符合最新的教育理念和课程标准
            
            请返回优化后的完整教案内容。
            """
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4000,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"AI优化失败: {e}")
            return content