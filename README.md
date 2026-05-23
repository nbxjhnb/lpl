# LPL 职业选手简介

这是一个使用 Python 和 Streamlit 编写的 LPL 职业选手简介网页，适合部署到 Streamlit Cloud。

## 本地运行

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
.venv\Scripts\python -m streamlit run app.py
```

如果你已经进入虚拟环境，也可以用：

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Cloud 部署

1. 将本项目上传到 GitHub。
2. 打开 Streamlit Cloud，选择该 GitHub 仓库。
3. 入口文件选择 `app.py`。
4. 等待 Streamlit Cloud 根据 `requirements.txt` 安装依赖并启动应用。

## 更新选手资料

编辑 `data/players.csv` 即可更新页面内容。字段说明：

- `id`：选手 ID
- `name`：真实姓名
- `team`：所属战队
- `role`：比赛位置
- `nationality`：国籍
- `birth_year`：出生年份
- `signature_champions`：代表英雄，多个值用中文逗号分隔
- `honors`：主要荣誉，多个值用中文逗号分隔
- `bio`：简介
- `image_url`：头像图片地址，可以留空

选手转会和荣誉会变化，上线前建议按最新资料核对 `players.csv`。
