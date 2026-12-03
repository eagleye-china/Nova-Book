# 随书代码骨架

本目录是《大国铝基》配套开源工具箱的最小可运行骨架，对应附录 A–F。

## 目录

- `formulas/`：工艺公式库（理论产量、电流效率、直流电耗、单耗）+ `pytest` CI 自检。
- `semantics/`：指标口径语义层 YAML，渲染 / 归因 / NL2SQL 三处共用的单一事实来源。
- `qml/`：工业级 QML 表格组件骨架（`NovaAIReportTable.qml`）。

## 快速校验

```bash
cd formulas
python3 al_formulas.py
python3 -m pytest test_formulas.py -q

cd ../semantics
python3 -c "import yaml,pathlib; d=yaml.safe_load(pathlib.Path('parameters.yaml').read_text(encoding='utf-8')); print(len(d['parameters']), 'params')"
```

## 命名约定

- 品牌显示名可含连字符：`Nova-AIReport`。
- 代码标识符去连字符、大驼峰：`NovaAIReport`。
- Python 包名小写下划线：`nova_ai_report`。
