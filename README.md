# LRP(Left-Right-Receiving Parameter) 主句范式

> *30 70 between 0 100  -> true*<br>
> *1 2 . . . 99 100 sum  -> 5050*

你愿意写这样的代码吗? 如果代码真的读写变得像说话一样自然, 会发生什么呢?

**LRP(Left-Right-Receiving Parameter) 主句范式** 是一种极简优雅的语法约定, 或者说, 表达式范式, 贯彻最小改动原则的同时,
让任何函数都可以用"主语(左参数) + 谓语(函数) + 宾语(右参数)"的自然语序调用。

- 无需新关键字, 无需复杂解析器, 无需牺牲可读写性
- 只需在参数名上加一个微小标记(`$`)
- 几乎可以在任何语言中用简单预处理器实现

## 为什么"最小惊讶"

当你第一次看到 `30 70 between 0 100` 时, 是否想过:  
*"是不是所有函数都这么自然?"*

LRP 把语言设计者的权力正式交到了每个程序员手中, 或者说, 你本就可以。

## 例子

纯正LRP(伪代码):
```text
name define($lr_lower = null, $lr_upper,
            lower = 0, upper = 100):
    if lr_lower == null: lr_lower = lr_upper
    return (lower <= lrp_lower <= lrp_upper) && (lrp_lower <= lrp_upper <= upper)
```

python版:
```python
# py不支持$符号作为前缀, 使用其他前缀即可, 此处使用lrp_, 以及因为py语法问题, 不展示默认值主语
@lrp_converter("lrp_")
def between(lrp_lower: int | float,
            lrp_upper: int | float,  # 建议主语定义结束时换行
            lower: int | float = 0,
            upper: int | float = 100) -> bool:
            
    return lower <= lrp_lower <= lrp_upper and lrp_lower <= lrp_upper <= upper

# 现在可以像英语句子一样调用(py原生语法的极简实现, 非纯正LRP):
[30, 70] - between                 # True(使用默认 0, 100)
[30, 70] - between - [10, 80]      # False

# 或者原汁原味(用预处理器lrp_evalier处理纯正LRP的字符串)
lrp_evalier("30 70 between")            # True(使用默认 0, 100)
lrp_evalier("30 70 between 10 80")      # False
```

`$` 前缀标记的参数向左接收值, 其余参数从右边获取。

## 当前状态

- ✅ 概念形式化(2026年4月3日)
- ✅ 在 HeptScript 中实现(Lark 解析器 -> AST)
- ✅ 最小 Python/JS 示例就绪(见 `examples/`)
- ⚠️ 优先级：分层优先级并使用括号分组, 复杂场景下可能存在歧义, 欢迎提供解决方案

## 如何在你的语言中使用 LRP

你可以在**任何支持表达式且允许代码变换的语言**中用简单的代码变换实现 LRP 模式：

1. 解析调用：`主语(左参数)1 主语2 . . . 谓语(函数) 宾语(右参数)1 宾语2 ...`
2. 查找 `谓语(函数)`, 检查其参数名
3. 对以 `$`(或其他指定前缀) 开头的参数处理
4. 调用函数

参见 `examples/` 中的 Python 和 JavaScript 可运行示例。

## 为什么是LRP

> *"它将语言设计者的权利移交到了普通用户手中, 抹平了绝大部分的门槛工作。"*

借助 LRP, 你不再受限于内置的中缀操作符或死板的前缀 `func(...)` 语法。你可以创建**领域专用动词**, 让代码读起来就像在描述业务逻辑。

- 测试断言：`预期结果 应该是 42`
- 数据查询：`从商品中选出价格 > 100 的 打九折`
- 数学：`x 加上 y 再除以 2`

## 下一步

- [ ] 为 Python、JavaScript、Rust 等提供预处理器库
- [ ] VSCode 语法高亮插件
- [ ] 学术论文

## 参与进来

- ⭐ 给本仓库加星, 表示你喜欢这个想法
- 🐛 提交 issue 提问或建议
- 🔁 把 `30 70 between 0 100` 这个例子分享给朋友
- ✍️ 用 LRP 创造你自己的动词, 展示给我们看

## 常见问题

**Q：LRP 能用于语句(如 `if`、`for`)吗？**  
答：LRP 是为**表达式级**函数调用设计的, 不打算替代控制流关键字。当然, 如果你将它们降级(提纯)为**表达式**就不一样了(笑)

**Q：需要特殊的编译器吗？**  
答：不需要。简单的源码到源码转换(甚至基于正则的预处理器)就足够了。

**Q：LRP 和 LR 解析器有关吗？**  
答：无关。LRP 是 Left-Right-Receiving Parameter 的缩写, 名称最早来源于$前缀代表的左接受参数(Left-Received Parameter)。

**Q：像 `a b c d` 这样的歧义怎么办？**  
答：LRP 不改变语言底层解析规则。你可以使用括号或定义动词优先级(与任何被允许的语言一样)。