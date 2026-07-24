# RAG 本地环境部署与验收指南

> 技术栈：Windows + Python + LangChain + Chroma + Ollama  
> 本次验证项目：电商售后知识库问答 Demo  
> 结论：环境部署通过；检索排序和回答忠实度进入后续质量优化阶段。

## 1. 环境部署总结

已跑通完整链路：

`文档读取 → 文本切片 → embeddinggemma 向量化 → Chroma 持久化与检索 → Prompt 拼接 → llama3 生成回答`

环境通过不等于回答质量合格。只要能够完成入库、检索和模型生成，即可判定部署成功；正确资料是否排第一、答案是否资料外推断，属于后续 RAG 质量测试。

## 2. 核心配置

| 配置项 | 当前值 |
|---|---|
| 项目目录 | `D:\rag-demo` |
| 虚拟环境 | `.venv` |
| Ollama API | `http://localhost:11434` |
| Embedding 模型 | `embeddinggemma` |
| 生成模型 | `llama3:latest` |
| Chroma 路径 | `./chroma_db` |
| Chunk Size | `300` |
| Chunk Overlap | `50` |
| Top-K | `3` |
| Temperature | `0` |

## 3. 标准部署步骤

```powershell
mkdir D:\rag-demo
cd D:\rag-demo
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -U langchain langchain-core langchain-text-splitters langchain-chroma chromadb langchain-ollama ollama
```

```powershell
ollama pull embeddinggemma
ollama pull llama3
ollama list
```

依赖检查：

```powershell
python -c "from langchain_core.documents import Document; from langchain_chroma import Chroma; from langchain_ollama import ChatOllama, OllamaEmbeddings; import chromadb; print('Python依赖正常')"
```

启动：

```powershell
cd D:\rag-demo
.\.venv\Scripts\Activate.ps1
python app.py
```

## 4. 需要重建 Chroma 的情况

需要重建：修改文档、新增/删除文档、修改 Chunk 参数、更换 Embedding 模型。  
无需重建：修改 Prompt、更换生成模型、修改 Top-K、修改日志格式。

```powershell
Remove-Item -Recurse -Force .\chroma_db
python app.py
```

## 5. 环境验收清单

- [ ] 当前 Python 路径指向 `.venv\Scripts\python.exe`
- [ ] LangChain、Chroma、Ollama 依赖可导入
- [ ] `ollama list` 同时存在 Embedding 和生成模型
- [ ] 首次运行能写入 N 个切片
- [ ] 再次运行能加载本地 Chroma
- [ ] 查询能打印来源、片段和距离分数
- [ ] 能打印最终回答
- [ ] 无答案问题能够拒答或说明资料不足

## 6. 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| `ModuleNotFoundError` | 未激活 `.venv` | 激活虚拟环境并检查 `sys.executable` |
| Embedding 模型 404 | 模型未下载或名称错误 | `ollama pull embeddinggemma` |
| Chroma 文件无法删除 | Python 进程占用 | 退出 app.py 或停止项目 Python 进程 |
| 只打印检索结果 | 生成代码缺失或模型卡住 | 单独运行 `ollama run llama3` |
| 模型长时间转圈 | 上下文过大或 CPU 卸载 | `ollama ps` 检查 CONTEXT/PROCESSOR |
| 正确文档不在 Top-1 | 检索排序问题 | 优化切片、元数据过滤或重排 |
| 回答资料外推断 | Prompt 限制不足 | 增加忠实度与条件判断规则 |

## 7. 新项目复用

复制项目时不要复制旧 `chroma_db`；修改 `collection_name`、知识库文档和配置；准备精准、换问法、多文档、无答案、冲突规则等验收问题；部署通过后导出版本锁定文件：

```powershell
python -m pip freeze > requirements-lock.txt
ollama list > ollama-models.txt
```
