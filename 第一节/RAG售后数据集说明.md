# RAG 电商售后知识库数据集 V1.0

## 1. 数据集定位

这是一套用于 RAG 入门、检索测试、回答忠实度测试和上线验收练习的合成数据集。

适用对象：

- 软件测试工程师
- 测试开发工程师
- RAG 测试入门人员
- LangChain + Chroma + Ollama 本地 Demo

注意：本数据集为教学用途，不代表任何真实电商平台、商家或法律政策。

## 2. 目录结构

```text
RAG_售后知识库数据集_v1.0/
├─ docs/                       # 当前有效知识库，直接复制到项目 docs/
├─ archive/                    # 已废止文档，用于版本冲突测试
├─ eval/
│  ├─ rag_eval_set.csv         # 40条结构化测试问题
│  ├─ rag_eval_set.jsonl       # 自动化评测格式
│  └─ scoring_guide.md         # 评分规则
├─ scripts/
│  └─ validate_dataset.py      # 数据完整性检查
├─ metadata.csv                # 文档元数据
└─ README.md
```

## 3. 使用方法

### 基线建库

将本目录下 `docs/` 中的 txt 文件复制到 RAG 项目的 `docs/`：

```powershell
Copy-Item .\docs\*.txt D:\rag-demo\docs\ -Force
```

停止正在运行的 Python 程序后，删除旧 Chroma 数据：

```powershell
cd D:\rag-demo
Remove-Item -Recurse -Force .\chroma_db
```

重新运行：

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

### 版本冲突测试

不要在基线建库时加载 `archive/`。

需要测试旧版本残留时，再将 `archive/return_policy_v1_deprecated.txt`
复制进项目 `docs/`，重建 Chroma，并观察系统是否错误使用废止规则。

### 评测执行

先手工执行 `eval/rag_eval_set.csv` 中的 P0 用例，再扩展到全部40条。

建议记录：

- 检索结果及排序
- 距离分数
- 最终回答
- 实际引用来源
- 是否通过
- 缺陷归属：数据、切片、检索、Prompt、生成、版本

## 4. 数据集覆盖能力

- 精准事实问答
- 同义改写和口语表达
- 多文档综合
- 边界条件
- 无答案拒答
- 新旧版本冲突
- 提示词诱导
- 错别字和口语
- 引用准确性

## 5. 数据集维护规则

每次修改知识文档时，应同步更新：

1. 文档版本和生效日期；
2. `metadata.csv`；
3. 受影响的评测用例；
4. 数据集版本号；
5. 变更记录。

不得直接覆盖旧版本而不保留历史记录。
旧版本应移动到 `archive/`，并明确标记“已废止”。
