from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).parent / "data" / "players.csv"


st.set_page_config(
    page_title="LPL 职业选手简介",
    page_icon="🏆",
    layout="wide",
)


@st.cache_data
def load_players() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH).fillna("")


def split_text(value: str) -> list[str]:
    return [item.strip() for item in str(value).split("，") if item.strip()]


def render_player_card(player: pd.Series) -> None:
    with st.container(border=True):
        left, right = st.columns([1, 2.4], vertical_alignment="top")

        with left:
            if player["image_url"]:
                st.image(player["image_url"], use_container_width=True)
            else:
                st.info("暂无头像")

        with right:
            st.subheader(player["id"])
            st.caption(f"{player['name']} · {player['team']} · {player['role']}")

            info_cols = st.columns(3)
            info_cols[0].metric("国籍", player["nationality"] or "-")
            info_cols[1].metric("出生年份", player["birth_year"] or "-")
            info_cols[2].metric("位置", player["role"] or "-")

            champions = split_text(player["signature_champions"])
            if champions:
                st.write("代表英雄")
                st.write(" ".join(f"`{champion}`" for champion in champions))

            honors = split_text(player["honors"])
            if honors:
                st.write("主要荣誉")
                for honor in honors:
                    st.write(f"- {honor}")

            st.write(player["bio"])


players = load_players()

st.title("LPL 职业选手简介")
st.caption("基于 CSV 的 Streamlit 应用，适合部署到 Streamlit Cloud，并可持续维护选手资料。")

with st.sidebar:
    st.header("筛选")

    teams = ["全部"] + sorted(players["team"].dropna().unique().tolist())
    roles = ["全部"] + sorted(players["role"].dropna().unique().tolist())

    selected_team = st.selectbox("战队", teams)
    selected_role = st.selectbox("位置", roles)
    keyword = st.text_input("搜索选手", placeholder="输入 ID、姓名或简介关键词")

    st.divider()
    st.caption("数据来自 `data/players.csv`，更新资料只需要编辑该文件。")

filtered_players = players.copy()

if selected_team != "全部":
    filtered_players = filtered_players[filtered_players["team"] == selected_team]

if selected_role != "全部":
    filtered_players = filtered_players[filtered_players["role"] == selected_role]

if keyword.strip():
    keyword_lower = keyword.strip().lower()
    filtered_players = filtered_players[
        filtered_players.apply(
            lambda row: keyword_lower
            in " ".join(str(value).lower() for value in row.values),
            axis=1,
        )
    ]

top_cols = st.columns(4)
top_cols[0].metric("选手数量", len(filtered_players))
top_cols[1].metric("战队数量", filtered_players["team"].nunique())
top_cols[2].metric("位置数量", filtered_players["role"].nunique())
top_cols[3].metric("数据字段", len(players.columns))

st.divider()

if filtered_players.empty:
    st.warning("没有找到匹配的选手。")
else:
    selected_player = st.selectbox(
        "选择选手查看详情",
        filtered_players["id"].tolist(),
        format_func=lambda player_id: f"{player_id} - {filtered_players.loc[filtered_players['id'] == player_id, 'name'].iloc[0]}",
    )

    selected_row = filtered_players[filtered_players["id"] == selected_player].iloc[0]
    render_player_card(selected_row)

    st.subheader("当前筛选结果")
    st.dataframe(
        filtered_players[
            ["id", "name", "team", "role", "nationality", "birth_year"]
        ].reset_index(drop=True),
        use_container_width=True,
        hide_index=True,
    )
