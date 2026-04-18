"""
国采 1–8 批协议期满品种接续采购 — 各省执行政策跟进（Streamlit）
首页视觉与交互对齐 policy-vk「政策直通车」（样式自用户保存的 saved_resource.html 提取）。
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

PORTALS: dict[str, tuple[str, str]] = {
    "河南": ("河南省医疗保障局", "https://ylbz.henan.gov.cn/"),
    "江西": ("江西省医疗保障局", "https://ybj.jiangxi.gov.cn/"),
    "黑龙江": ("黑龙江省医疗保障局", "https://ybj.hlj.gov.cn/"),
    "广东": ("广东省医疗保障局", "https://hsa.gd.gov.cn/"),
    "江苏": ("江苏省医疗保障局", "https://ybj.jiangsu.gov.cn/"),
    "内蒙古": ("内蒙古自治区医疗保障局", "https://ybj.nmg.gov.cn/"),
    "广西": ("广西壮族自治区医疗保障局", "https://ybj.gxzf.gov.cn/"),
    "陕西": ("陕西省医疗保障局", "https://ybj.shaanxi.gov.cn/"),
    "青海": ("青海省医疗保障局", "https://ybj.qinghai.gov.cn/"),
    "西藏": ("西藏自治区医疗保障局", "http://ybj.xizang.gov.cn/"),
    "重庆": ("重庆市医疗保障局", "https://ylbzj.cq.gov.cn/"),
    "新疆": ("新疆维吾尔自治区医疗保障局", "https://ybj.xinjiang.gov.cn/"),
    "山西": ("山西省医疗保障局", "https://ybj.shanxi.gov.cn/"),
    "四川": ("四川省医疗保障局", "https://ybj.sc.gov.cn/"),
    "辽宁": ("辽宁省医疗保障局", "https://ybj.ln.gov.cn/"),
    "海南": ("海南省医疗保障局", "https://ybj.hainan.gov.cn/"),
    "安徽": ("安徽省医疗保障局", "https://ybj.ah.gov.cn/"),
    "山东": ("山东省医疗保障局", "https://ybj.shandong.gov.cn/"),
    "云南": ("云南省医疗保障局", "https://ynsylbz.yn.gov.cn/"),
    "浙江": ("浙江省医疗保障局", "https://zjylb.zj.gov.cn/"),
    "河北": ("河北省医疗保障局", "https://ylbz.hebei.gov.cn/"),
    "北京": ("北京市医疗保障局", "https://ybj.beijing.gov.cn/"),
    "吉林": ("吉林省医疗保障局", "https://ybj.jl.gov.cn/"),
    "湖北": ("湖北省医疗保障局", "https://ybj.hubei.gov.cn/"),
    "上海": ("上海市医疗保障局", "https://ybj.sh.gov.cn/"),
    "湖南": ("湖南省医疗保障局", "https://ybj.hunan.gov.cn/"),
    "宁夏": ("宁夏回族自治区医疗保障局", "https://ybj.nx.gov.cn/"),
    "天津": ("天津市医疗保障局", "https://ybj.tj.gov.cn/"),
    "甘肃": ("甘肃省医疗保障局", "https://ybj.gansu.gov.cn/"),
    "福建": ("福建省医疗保障局", "https://ybj.fujian.gov.cn/"),
    "贵州": ("贵州省医疗保障局", "https://ybj.guizhou.gov.cn/"),
}

NOTICE_OVERRIDES: dict[str, str] = {
    "重庆": "https://ylbzj.cq.gov.cn/zwgk_535/gstz/202603/t20260324_15562698.html",
    "广东": "https://hsa.gd.gov.cn/zwdt/snkb/content/post_4872813.html",
    "湖南": "https://ybj.hunan.gov.cn/ybj/first113541/firstF/f3113607/202603/t20260330_33943868.html",
}

NATIONAL_NOTICE = "https://www.nhsa.gov.cn/art/2026/2/27/art_185_19749.html"
REFERENCE_APP = "https://policy-vk.streamlit.app/"


def _link_label(province: str) -> str:
    title, _ = PORTALS[province]
    if province in NOTICE_OVERRIDES:
        return f"{title}（执行通知）"
    return f"{title}（门户，请站内检索「接续采购」）"


def _policy_url(province: str) -> str:
    return NOTICE_OVERRIDES.get(province, PORTALS[province][1])


def _badge_class(category: str) -> str:
    if category == "已发执行文件":
        return "vk-badge vk-badge--ok"
    if category == "已发前期准备工作":
        return "vk-badge vk-badge--warn"
    return "vk-badge vk-badge--mute"


def build_rows() -> list[dict]:
    rows: list[dict] = []

    def row(
        idx: int,
        province: str,
        category: str,
        exec_date: str,
        ratio: str,
        red_yellow: str,
        merge_eval: str,
        no_one_size: str,
        shupushen: str,
        direct_switch: str,
        info_maint: str,
        distribution: str,
        agreement: str,
    ) -> dict:
        return {
            "#": idx,
            "省份": province,
            "类型": category,
            "执行日期": exec_date,
            "中选:非中选使用比例": ratio,
            "提及红黄标色": red_yellow,
            "提及合并考核": merge_eval,
            "禁止一刀切": no_one_size,
            "舒普深省采中选": shupushen,
            "直接切换": direct_switch,
            "信息维护": info_maint,
            "确定配送": distribution,
            "签订协议": agreement,
            "政策原文": _policy_url(province),
            "链接说明": _link_label(province),
        }

    rows.append(row(1, "河南", "已发执行文件", "2026-03-31", "5:5", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(2, "江西", "已发执行文件", "2026-03-31", "5:5", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(3, "黑龙江", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(4, "广东", "已发执行文件", "2026-03-31", "5:5", "Y", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(5, "江苏", "已发执行文件", "2026-04-01", "无明确比例限制", "—", "—", "Y", "—", "Y", "Y", "Y", "Y"))
    rows.append(row(6, "内蒙古", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(7, "广西", "已发执行文件", "2026-03-31", "7:3", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(8, "陕西", "已发执行文件", "2026-03-31", "5:5", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(9, "青海", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(10, "西藏", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(11, "重庆", "已发执行文件", "2026-03-31", "5:5", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(12, "新疆", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(13, "山西", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(14, "四川", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(15, "辽宁", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(16, "海南", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(17, "安徽", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(18, "山东", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(19, "云南", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(20, "浙江", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(21, "河北", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(22, "北京", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y", "Y", "Y"))
    rows.append(row(23, "吉林", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(24, "湖北", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(25, "上海", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(26, "湖南", "已发执行文件", "2026-03-31", "5:5", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(row(27, "宁夏", "已发执行文件", "2026-03-31", "无明确比例限制", "—", "—", "Y", "—", "—", "Y", "Y", "Y"))
    rows.append(
        row(28, "天津", "已发前期准备工作", "另行通知", "无明确比例限制", "—", "—", "Y", "Y", "—", "Y（见省通知）", "Y", "Y")
    )
    rows.append(
        row(29, "甘肃", "已发前期准备工作", "另行通知", "无明确比例限制", "—", "—", "Y", "—", "—", "Y（见省通知）", "Y", "Y")
    )
    rows.append(row(30, "福建", "尚未发文", "—", "—", "—", "—", "—", "Y", "—", "—", "—", "—"))
    rows.append(row(31, "贵州", "尚未发文", "—", "—", "—", "—", "—", "—", "—", "—", "—", "—"))

    return rows


def _inject_policy_vk_css() -> None:
    """与 policy-vk 保存页内 `<style>` 一致，并补充本应用卡片/Tab 样式。"""
    st.markdown(
        """
        <style>
        .stApp { background-color: #ffffff; }
        .block-container { padding-top: 0.5rem; padding-bottom: 2rem; max-width: 960px; }
        header[data-testid="stHeader"] { background: transparent; }

        .main-title { font-size: 26px !important; font-weight: 800; color: #003366; text-align: center; padding-top: 15px; }
        .capsule-line-container { display: flex; justify-content: center; margin: 10px 0 25px 0; }
        .capsule-line {
            width: 120px; height: 6px; border-radius: 10px; position: relative;
            background: linear-gradient(90deg, rgba(0,74,153,0) 0%, #004a99 50%, rgba(0,74,153,0) 100%);
        }
        .st-key-nat_btn button {
            background: linear-gradient(135deg, #e0f2fe 0%, #7dd3fc 100%) !important;
            height: 85px !important; border-radius: 15px !important; border: none !important;
            box-shadow: 0 4px 15px rgba(0,74,153,0.2) !important;
        }
        .st-key-nat_btn button p { color: #0369a1 !important; font-size: 20px !important; font-weight: 700 !important; }
        .st-key-loc_btn button {
            background: linear-gradient(135deg, #f0fdf4 0%, #bbf7d0 100%) !important;
            height: 85px !important; border-radius: 15px !important; border: none !important;
            box-shadow: 0 4px 15px rgba(21,128,61,0.2) !important;
        }
        .st-key-loc_btn button p { color: #15803d !important; font-size: 20px !important; font-weight: 700 !important; }
        .st-key-back_btn { width: auto !important; margin-bottom: 15px !important; }
        .st-key-back_btn button {
            height: 24px !important; min-height: 24px !important; width: auto !important;
            padding: 0 10px !important; background-color: #f8f9fa !important;
            border: 1px solid #dee2e6 !important; border-radius: 4px !important;
        }
        .st-key-back_btn button p { font-size: 10px !important; color: #888 !important; }
        .footer-note { text-align: center; padding: 30px; color: #666; font-size: 14px !important; border-top: 1px solid #eee; margin-top: 60px; }
        .text-green { color: #2d9d78; font-weight: bold; }
        .text-yellow { color: #f0ad4e; font-weight: bold; }
        .file-card { background-color: #fcfdfe; padding: 15px; border: 1px solid #eef2f6; border-top: 3px solid #0056b3; border-radius: 8px; margin-bottom: 12px; }
        .metric-card { padding: 10px; border-radius: 6px; border-left: 4px solid; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
        .metric-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 8px; }

        .subpage-lead { text-align: center; color: #475569; font-size: 0.95rem; margin: 0.25rem 0 1rem; }
        div[data-testid="stMetric"] {
            background: #fcfdfe;
            border: 1px solid #eef2f6;
            border-left: 4px solid #0056b3;
            border-radius: 6px;
            padding: 0.5rem 0.65rem;
        }
        div[data-testid="stMetricValue"] { font-size: 1.35rem; font-weight: 700; color: #003366; }
        div[data-testid="stMetricLabel"] { font-size: 0.78rem; text-transform: none; color: #64748b; }
        .vk-card {
            border: 1px solid #eef2f6;
            border-top: 3px solid #0056b3;
            border-radius: 8px;
            padding: 0.85rem 0.95rem 0.75rem;
            background: #fcfdfe;
            height: 100%;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        .vk-card-title { font-size: 1.05rem; font-weight: 600; color: #003366; margin-bottom: 0.35rem; }
        .vk-kv { font-size: 0.82rem; color: #475569; line-height: 1.45; margin: 0.1rem 0; }
        .vk-kv b { color: #334155; font-weight: 600; }
        .vk-badge {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 600;
            padding: 0.12rem 0.45rem;
            border-radius: 999px;
            letter-spacing: 0.02em;
        }
        .vk-badge--ok { background: #d1fae5; color: #047857; }
        .vk-badge--warn { background: #fef3c7; color: #b45309; }
        .vk-badge--mute { background: #f1f5f9; color: #475569; }
        .stTabs [data-baseweb="tab-list"] { gap: 6px; }
        .stTabs [data-baseweb="tab"] { border-radius: 10px 10px 0 0; padding: 0.55rem 1rem; font-weight: 600; }
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.dialog("📢 政策更新动态")
def _news_dialog() -> None:
    st.markdown(
        """
**最新进度说明：**

- 📅 **数据口径**：本页简表以 **2026/3/30** 为跟进节点，执行日期与字段以各省公开文件为准，请定期核对官网更新。
- ✅ **地方政策**：进入「地方政策」可浏览 31 省（区、市）执行/准备情况及政策原文或医保局门户链接。
- ⏳ **特别提醒**：**天津** 等为「前期准备工作」、**福建 / 贵州** 等可能尚未发布正式执行通知，以各省医保局或药械采购平台最新公告为准。
        """
    )
    if st.button("知道了", type="primary", use_container_width=True):
        st.session_state["news_dialog_done"] = True
        st.rerun()


def _render_footer() -> None:
    st.markdown(
        """
        <div class="footer-note">
            <b>备注：</b>引用链接与简表中
            <span class="text-green">绿色状态</span>表示已发布执行类文件为主，
            <span class="text-yellow">黄色状态</span>为前期准备或未完全落地，请以各省官网为准。<br>
            © 2026 国采 1–8 批接续采购跟进 | 数据来源：国家医保局及各地医保局官网（示例整理，非官方发布）
        </div>
        """,
        unsafe_allow_html=True,
    )


def _go_home() -> None:
    st.session_state["page"] = "home"
    st.rerun()


def _render_home() -> None:
    st.markdown('<div class="main-title">🏥 国采 1–8 批接续采购 · 政策直通车</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="capsule-line-container"><div class="capsule-line"></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)

    _, mid, _ = st.columns([1, 2.2, 1])
    with mid:
        if st.button("国家政策", key="nat_btn", use_container_width=True):
            st.session_state["page"] = "national"
            st.rerun()
        st.markdown('<div style="height: 25px;"></div>', unsafe_allow_html=True)
        if st.button("地方政策", key="loc_btn", use_container_width=True):
            st.session_state["page"] = "local"
            st.rerun()

    _render_footer()


def _render_national() -> None:
    if st.button("返回首页", key="back_btn"):
        _go_home()
    st.markdown('<div class="main-title" style="padding-top:8px;">国家政策</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subpage-lead">国家组织集采药品协议期满品种接续采购（LC-YPJX-2026-1）中选结果及配套文件</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="file-card"><b>国家医保局 · 中选结果通知</b><br/>'
        f'<a href="{NATIONAL_NOTICE}" target="_blank" rel="noopener">{NATIONAL_NOTICE}</a></div>',
        unsafe_allow_html=True,
    )
    st.link_button("在浏览器中打开国家局通知", NATIONAL_NOTICE, use_container_width=True)
    st.caption(
        f"交互与版式参考 [policy-vk 政策直通车]({REFERENCE_APP})；"
        "若需卫健委等其他部委目录，可自行在对应官网检索。"
    )
    _render_footer()


def _filter_bar(df: pd.DataFrame) -> pd.DataFrame:
    with st.container(border=True):
        c1, c2, c3 = st.columns((1.15, 1.15, 1.0))
        with c1:
            types = st.multiselect(
                "进展类型",
                options=sorted(df["类型"].unique()),
                default=list(df["类型"].unique()),
            )
        with c2:
            ratio = st.multiselect(
                "中选 : 非中选比例",
                options=sorted(df["中选:非中选使用比例"].unique()),
                default=list(df["中选:非中选使用比例"].unique()),
            )
        with c3:
            q = st.text_input("省份关键字", placeholder="如：渝、宁、海")

    view = df[df["类型"].isin(types) & df["中选:非中选使用比例"].isin(ratio)]
    if q.strip():
        view = view[view["省份"].str.contains(q.strip(), case=False)]
    return view


def _render_kpis(view: pd.DataFrame) -> None:
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("当前展示省份数", len(view))
    k2.metric("已发执行文件", int((view["类型"] == "已发执行文件").sum()))
    k3.metric("已发前期准备", int((view["类型"] == "已发前期准备工作").sum()))
    k4.metric("尚未发文", int((view["类型"] == "尚未发文").sum()))


def _render_cards(view: pd.DataFrame) -> None:
    if view.empty:
        st.info("当前筛选条件下没有省份，请放宽筛选条件。")
        return

    rows_list = [row for _, row in view.iterrows()]
    ncols = 3
    for i in range(0, len(rows_list), ncols):
        chunk = rows_list[i : i + ncols]
        cols = st.columns(ncols)
        for col, r in zip(cols, chunk):
            with col:
                badge = _badge_class(str(r["类型"]))
                prov = str(r["省份"])
                notice = str(r["政策原文"])
                ratio = str(r["中选:非中选使用比例"])
                st.markdown(
                    f"""
                    <div class="vk-card">
                      <div class="vk-card-title">{prov}</div>
                      <p style="margin:0 0 0.45rem 0;"><span class="{badge}">{r["类型"]}</span></p>
                      <p class="vk-kv"><b>执行日期</b>　{r["执行日期"]}</p>
                      <p class="vk-kv"><b>中选:非中选</b>　{ratio}</p>
                      <p class="vk-kv"><b>红黄标 / 合并考核</b>　{r["提及红黄标色"]} / {r["提及合并考核"]}</p>
                      <p class="vk-kv"><b>禁止一刀切</b>　{r["禁止一刀切"]}</p>
                      <p class="vk-kv"><b>信息维护 · 配送 · 协议</b>　{r["信息维护"]} · {r["确定配送"]} · {r["签订协议"]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                label = "打开政策原文" if prov in NOTICE_OVERRIDES else "打开医保局门户"
                st.link_button(label, notice, use_container_width=True)


def _render_table(view: pd.DataFrame) -> None:
    show_cols = [
        "#",
        "类型",
        "省份",
        "执行日期",
        "中选:非中选使用比例",
        "提及红黄标色",
        "提及合并考核",
        "禁止一刀切",
        "舒普深省采中选",
        "直接切换",
        "信息维护",
        "确定配送",
        "签订协议",
        "政策原文",
        "链接说明",
    ]
    st.dataframe(
        view[show_cols],
        column_config={
            "政策原文": st.column_config.LinkColumn("政策原文链接", display_text="打开"),
            "#": st.column_config.NumberColumn("#", width="small"),
        },
        use_container_width=True,
        height=min(900, 40 * max(len(view), 1) + 46),
        hide_index=True,
    )


def _render_local(df: pd.DataFrame) -> None:
    if st.button("返回首页", key="back_btn"):
        _go_home()
    st.markdown('<div class="main-title" style="padding-top:8px;">地方政策 · 各省跟进</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subpage-lead">《关于做好国家组织药品集采协议期满品种接续采购中选结果执行/落地工作的通知》等公开信息汇总</p>',
        unsafe_allow_html=True,
    )

    view = _filter_bar(df)
    _render_kpis(view)

    tab_cards, tab_sheet = st.tabs(["分省卡片", "简表总览（对照表）"])
    with tab_cards:
        _render_cards(view)
    with tab_sheet:
        _render_table(view)

    with st.expander("对照简表截图（ref.jpg）", expanded=False):
        try:
            st.image("ref.jpg", use_container_width=True)
        except Exception:
            st.caption("未在同目录找到 ref.jpg。")

    st.caption(
        "未收录到具体通知页的省份，链接指向本省医保局门户，请在站内检索「协议期满」「接续采购」等关键词。"
    )
    _render_footer()


def main() -> None:
    st.set_page_config(
        page_title="国采接续采购 · 政策直通车",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    if "page" not in st.session_state:
        st.session_state["page"] = "home"
    if "news_dialog_done" not in st.session_state:
        st.session_state["news_dialog_done"] = False

    _inject_policy_vk_css()

    if not st.session_state["news_dialog_done"]:
        _news_dialog()

    page = st.session_state["page"]
    df = pd.DataFrame(build_rows())

    if page == "home":
        _render_home()
    elif page == "national":
        _render_national()
    else:
        _render_local(df)


if __name__ == "__main__":
    main()
