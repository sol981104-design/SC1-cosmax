import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="전성분 함량 조절 범위 계산기",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── 커스텀 CSS ──
st.markdown(
    """
<style>
/* 전체 배경 & 폰트 */
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Noto Sans KR', sans-serif; }

/* 헤더 영역 */
.main-header {
    background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
    padding: 2.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 2rem;
    color: white;
    text-align: center;
}
.main-header h1 { font-size: 2.6rem; font-weight: 700; margin: 0; letter-spacing: -0.5px; }
.main-header p  { font-size: 1.05rem; opacity: 0.85; margin-top: 0.6rem; }

/* 카드 컨테이너 */
.card {
    background: #ffffff;
    border: 1px solid #e8ecf1;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.card-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #1a1a2e;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid #e8ecf1;
}

/* 메트릭 카드 */
.metric-card {
    background: #ffffff;
    border: 1px solid #e8ecf1;
    border-radius: 16px;
    padding: 1.6rem 1.2rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.08);
}
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background: #cbd5e1;
}
.metric-card.min-card::before { background: linear-gradient(90deg, #f97316, #fb923c); }
.metric-card.cur-card::before { background: linear-gradient(90deg, #6366f1, #818cf8); }
.metric-card.max-card::before { background: linear-gradient(90deg, #06b6d4, #22d3ee); }
.metric-card .metric-icon {
    font-size: 1.6rem;
    margin-bottom: 0.4rem;
}
.metric-card .metric-label {
    font-size: 0.78rem;
    font-weight: 500;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 0.5rem;
}
.metric-card .metric-value {
    font-size: 2rem;
    font-weight: 700;
    color: #1e293b;
    letter-spacing: -0.5px;
}
.metric-card.min-card .metric-value { color: #ea580c; }
.metric-card.cur-card .metric-value { color: #4f46e5; }
.metric-card.max-card .metric-value { color: #0891b2; }

/* 성공 배너 */
.result-banner {
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    color: #166534;
    padding: 1rem 1.5rem;
    border-radius: 12px;
    font-size: 1rem;
    font-weight: 600;
    text-align: center;
    margin: 1.2rem 0;
    letter-spacing: -0.2px;
}

/* 에러 배너 */
.error-banner {
    background: #fef2f2;
    border: 1px solid #fecaca;
    color: #991b1b;
    padding: 1rem 1.5rem;
    border-radius: 12px;
    font-size: 1rem;
    font-weight: 600;
    text-align: center;
    margin: 1.2rem 0;
}

/* 섹션 헤더 */
.section-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 1.4rem;
    font-weight: 700;
    color: #1a1a2e;
    margin: 1.8rem 0 1rem 0;
    padding-bottom: 0.6rem;
    border-bottom: 3px solid #667eea;
}

/* 태그 뱃지 */
.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
}
.badge-above { background: #e8f5e9; color: #2e7d32; }
.badge-below { background: #fff3e0; color: #e65100; }

/* 전성분 표기 박스 */
.inci-box {
    background: #f8f9fc;
    border: 1px dashed #c5cae9;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-size: 0.9rem;
    color: #37474f;
    line-height: 1.7;
    margin: 0.5rem 0;
}

/* 사이드바 스타일 */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fc 0%, #eef1f8 100%);
}
section[data-testid="stSidebar"] .stMarkdown h1 {
    font-size: 1.4rem;
    color: #1a1a2e;
}
section[data-testid="stSidebar"] .stMarkdown h2 {
    font-size: 1.2rem;
    color: #1a1a2e;
}

/* 버튼 스타일 */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    border-radius: 10px;
    padding: 0.6rem 2rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    transition: all 0.3s ease;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

/* 데이터프레임 스타일 */
.stDataFrame { border-radius: 10px; overflow: hidden; }

/* 구분선 */
.divider {
    height: 3px;
    background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
    border: none;
    border-radius: 2px;
    margin: 2rem 0;
}

/* 제한 요인 태그 */
.constraint-tag {
    display: inline-block;
    padding: 0.3rem 0.8rem;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 500;
    margin: 0.2rem;
}
.constraint-lower { background: #fce4ec; color: #c62828; }
.constraint-upper { background: #e3f2fd; color: #1565c0; }
</style>
""",
    unsafe_allow_html=True,
)

# ── 헤더 ──
st.markdown(
    """
<div class="main-header">
    <h1>🧪 전성분 함량 조절 범위 계산기</h1>
    <p>원료 함량 변경 시 전성분 표기 순서가 유지되는 안전 범위를 자동으로 계산합니다</p>
</div>
""",
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════
# 사이드바: 파일 업로드 & 원료 정의
# ══════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 📂 데이터 업로드")
    uploaded_file = st.file_uploader(
        "엑셀 파일 선택", type=["xlsx", "xls"], label_visibility="collapsed"
    )

    if not uploaded_file:
        st.info("엑셀 파일을 업로드해 주세요.")
        st.stop()

    uploaded_file.seek(0)
    try:
        df = pd.read_excel(uploaded_file, engine="openpyxl")
    except Exception:
        uploaded_file.seek(0)
        df = pd.read_excel(uploaded_file)

    # 컬럼 자동 탐지
    inci_col = amount_col = korean_col = None
    for col in df.columns:
        if "INCI" in col.upper() or "영문명" in col:
            inci_col = col
        if "함량" in col:
            amount_col = col
        if "국문명" in col:
            if korean_col is None or "new" in col.lower():
                korean_col = col

    if not inci_col or not amount_col:
        st.error("'영문명(INCI)' 및 '함량(%)' 컬럼이 필요합니다.")
        st.stop()

    totals = df.groupby(inci_col)[amount_col].sum().sort_values(ascending=False)
    kr_map = df.groupby(inci_col)[korean_col].first().to_dict() if korean_col else {}

    above = totals[totals > 1.0]
    below = totals[totals <= 1.0]

    all_ings = list(totals.index)
    display_names = [f"{kr_map.get(x, x)}  ({x})" for x in all_ings]

    st.markdown("---")
    st.markdown("## 🧬 원료 정의")

    n_comp = st.number_input("구성 성분 수", 1, 50, 1)

    components = []
    for i in range(n_comp):
        st.markdown(
            f"<span style='font-size:0.85rem; font-weight:600; color:#667eea;'>성분 {i + 1}</span>",
            unsafe_allow_html=True,
        )
        sel_idx = st.selectbox(
            f"성분 선택 #{i + 1}",
            range(len(display_names)),
            format_func=lambda x: display_names[x],
            key=f"s{i}",
            label_visibility="collapsed",
        )
        ing = all_ings[sel_idx]
        prop = st.number_input(
            f"원료 내 비율(%) #{i + 1}",
            0.0,
            100.0,
            100.0 if n_comp == 1 else 0.0,
            0.1,
            key=f"p{i}",
        )
        components.append((ing, prop))

    psum = sum(c[1] for c in components)
    if abs(psum - 100) > 0.01 and psum > 0:
        st.caption(f"비율 합계: {psum:.1f}% (나머지 {100 - psum:.1f}%는 미포함 성분)")
    else:
        st.caption(f"비율 합계: {psum:.1f}%")

    ing_names = [c[0] for c in components]
    if len(set(ing_names)) != len(ing_names):
        st.warning("동일 성분이 중복 선택됨")

    st.markdown("---")
    st.markdown("## ⚙️ 설정")

    current_amt = st.number_input(
        "현재 원료 투입량 (%)", 0.0, 100.0, 1.0, 0.01
    )

    use_comp = st.checkbox("보정 성분 사용")
    comp_ing = None
    if use_comp:
        water_idx = 0
        for i, ing in enumerate(all_ings):
            if ing.strip().lower() == "water":
                water_idx = i
                break
        ci = st.selectbox(
            "보정 성분",
            range(len(display_names)),
            format_func=lambda x: display_names[x],
            index=water_idx,
            key="comp_sel",
        )
        comp_ing = all_ings[ci]
        st.caption(f"원료 변경분 → {kr_map.get(comp_ing, comp_ing)}로 보정")

    if st.button("🔍 범위 계산", type="primary", use_container_width=True):
        st.session_state["calculated"] = True

    calc_btn = st.session_state.get("calculated", False)


# ══════════════════════════════════════════════
# 메인 영역: 현재 전성분 현황
# ══════════════════════════════════════════════

# 탭 구성
tab_overview, tab_data = st.tabs(["📊 전성분 현황", "📋 원본 데이터"])

with tab_overview:
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        st.markdown(
            f"""<div class="card">
            <div class="card-title">🔒 1% 초과 성분 <span class="badge badge-above">{len(above)}개 · 함량순 고정</span></div>
            </div>""",
            unsafe_allow_html=True,
        )
        adf = pd.DataFrame(
            {
                "순서": range(1, len(above) + 1),
                "INCI": above.index,
                "국문명": [kr_map.get(x, "") for x in above.index],
                "총 함량(%)": [round(v, 6) for v in above.values],
            }
        )
        st.dataframe(adf, use_container_width=True, hide_index=True)

    with col_b:
        st.markdown(
            f"""<div class="card">
            <div class="card-title">🔓 1% 이하 성분 <span class="badge badge-below">{len(below)}개 · 순서 자유</span></div>
            </div>""",
            unsafe_allow_html=True,
        )
        bdf = pd.DataFrame(
            {
                "INCI": below.index,
                "국문명": [kr_map.get(x, "") for x in below.index],
                "총 함량(%)": [round(v, 6) for v in below.values],
            }
        )
        st.dataframe(bdf, use_container_width=True, hide_index=True)

    # 현재 전성분 표기
    above_names = [kr_map.get(x, x) for x in above.index]
    below_names = [kr_map.get(x, x) for x in below.index]
    inci_text = ", ".join(above_names + below_names)

    st.markdown(
        '<div class="section-header">📝 현재 전성분 표기</div>',
        unsafe_allow_html=True,
    )
    st.markdown(f'<div class="inci-box">{inci_text}</div>', unsafe_allow_html=True)

with tab_data:
    st.dataframe(df, use_container_width=True)

# ══════════════════════════════════════════════
# 범위 계산
# ══════════════════════════════════════════════
if not calc_btn:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown(
        """<div style="text-align:center; padding:3rem 0; color:#9e9e9e;">
        <p style="font-size:2.5rem; margin-bottom:0.5rem;">👈</p>
        <p style="font-size:1rem;">사이드바에서 원료를 정의하고 <b>범위 계산</b> 버튼을 눌러주세요</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.stop()

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-header">🎯 계산 결과</div>',
    unsafe_allow_html=True,
)

# 유효 비율 사전
eff = {}
for ing, prop in components:
    eff[ing] = eff.get(ing, 0) + prop

if comp_ing:
    eff[comp_ing] = eff.get(comp_ing, 0) - 100

above_list = list(above.index)
above_set = set(above_list)
below_set = set(below.index)

lower_bounds = [(-current_amt, "원료 투입량 ≥ 0")]
upper_bounds = []

for ing in above_set:
    p = eff.get(ing, 0)
    if p == 0:
        continue
    bnd = (1 - totals[ing]) * 100 / p
    if p > 0:
        lower_bounds.append(
            (bnd, f"{kr_map.get(ing, ing)}: 1% 이하로 떨어지지 않아야 함")
        )
    else:
        upper_bounds.append(
            (bnd, f"{kr_map.get(ing, ing)}: 1% 이하로 떨어지지 않아야 함")
        )

for ing in below_set:
    p = eff.get(ing, 0)
    if p == 0:
        continue
    bnd = (1 - totals[ing]) * 100 / p
    if p > 0:
        upper_bounds.append(
            (bnd, f"{kr_map.get(ing, ing)}: 1% 초과하면 안 됨")
        )
    else:
        lower_bounds.append(
            (bnd, f"{kr_map.get(ing, ing)}: 1% 초과하면 안 됨")
        )

for idx in range(len(above_list) - 1):
    i_ing = above_list[idx]
    j_ing = above_list[idx + 1]
    pi = eff.get(i_ing, 0)
    pj = eff.get(j_ing, 0)
    dp = pi - pj
    if dp == 0:
        continue
    dt = totals[j_ing] - totals[i_ing]
    bnd = dt * 100 / dp
    reason = f"{kr_map.get(i_ing, i_ing)} ↔ {kr_map.get(j_ing, j_ing)}: 순서 역전 방지"
    if dp > 0:
        lower_bounds.append((bnd, reason))
    else:
        upper_bounds.append((bnd, reason))

d_min = max(b for b, _ in lower_bounds)
d_max = min(b for b, _ in upper_bounds) if upper_bounds else float("inf")

binding_lower = [(b, r) for b, r in lower_bounds if abs(b - d_min) < 1e-10]
binding_upper = (
    [(b, r) for b, r in upper_bounds if abs(b - d_max) < 1e-10]
    if upper_bounds
    else []
)

if d_min > d_max:
    st.markdown(
        '<div class="error-banner">현재 조건에서 전성분 순서를 유지할 수 있는 원료 함량 범위가 존재하지 않습니다.</div>',
        unsafe_allow_html=True,
    )
    st.stop()

lo = max(0, current_amt + d_min)
hi = (current_amt + d_max) if d_max != float("inf") else None

# 메트릭 카드
m1, m2, m3 = st.columns(3, gap="large")
with m1:
    st.markdown(
        f"""<div class="metric-card min-card">
        <div class="metric-icon">📉</div>
        <div class="metric-label">최소 투입량</div>
        <div class="metric-value">{lo:.4f}%</div>
        </div>""",
        unsafe_allow_html=True,
    )
with m2:
    st.markdown(
        f"""<div class="metric-card cur-card">
        <div class="metric-icon">📍</div>
        <div class="metric-label">현재 투입량</div>
        <div class="metric-value">{current_amt:.4f}%</div>
        </div>""",
        unsafe_allow_html=True,
    )
with m3:
    st.markdown(
        f"""<div class="metric-card max-card">
        <div class="metric-icon">📈</div>
        <div class="metric-label">최대 투입량</div>
        <div class="metric-value">{f'{hi:.4f}%' if hi else '제한 없음'}</div>
        </div>""",
        unsafe_allow_html=True,
    )

st.markdown("")
range_text = f"{lo:.4f}% ~ {f'{hi:.4f}%' if hi else '제한 없음'}"
st.markdown(
    f'<div class="result-banner">조절 가능 범위 &nbsp;&nbsp; {range_text}</div>',
    unsafe_allow_html=True,
)

# 제한 요인
if binding_lower or binding_upper:
    st.markdown("")
    with st.expander("🔎 제한 요인 상세", expanded=True):
        constraint_html = ""
        for _, r in binding_lower:
            constraint_html += f'<span class="constraint-tag constraint-lower">▼ 하한 | {r}</span> '
        for _, r in binding_upper:
            constraint_html += f'<span class="constraint-tag constraint-upper">▲ 상한 | {r}</span> '
        st.markdown(constraint_html, unsafe_allow_html=True)

# 상세 테이블
st.markdown(
    '<div class="section-header">📋 1% 초과 성분 함량 변화 상세</div>',
    unsafe_allow_html=True,
)

detail_rows = []
for ing in above_list:
    p = eff.get(ing, 0)
    cur = totals[ing]
    at_lo = cur + d_min * p / 100
    at_hi = cur + (d_max if d_max != float("inf") else 0) * p / 100
    detail_rows.append(
        {
            "순서": len(detail_rows) + 1,
            "성분명": kr_map.get(ing, ing),
            "INCI": ing,
            "현재 함량(%)": round(cur, 4),
            f"최소({lo:.2f}%) 시": round(at_lo, 4),
            f"최대({hi:.2f}%) 시" if hi else "최대 시": round(at_hi, 4),
            "원료 내 유효비율(%)": round(p, 2),
        }
    )

detail_df = pd.DataFrame(detail_rows)
st.dataframe(detail_df, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════
# 시뮬레이션
# ══════════════════════════════════════════════
if hi and hi < 500:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-header">🎛️ 인터랙티브 시뮬레이션</div>',
        unsafe_allow_html=True,
    )
    st.caption("슬라이더를 움직여 원료 투입량 변경 시 성분별 함량 변화를 확인하세요.")

    sim = st.slider(
        "원료 투입량 (%)",
        min_value=round(lo, 4),
        max_value=round(hi, 4),
        value=round(current_amt, 4),
        step=0.001,
        format="%.4f",
    )
    sd = sim - current_amt

    sim_rows = []
    for ing in above_list:
        p = eff.get(ing, 0)
        new_t = totals[ing] + sd * p / 100
        change = sd * p / 100
        sim_rows.append(
            {
                "순서": len(sim_rows) + 1,
                "성분명": kr_map.get(ing, ing),
                "INCI": ing,
                "변경 후 함량(%)": round(new_t, 4),
                "변화량(%)": round(change, 4),
                "상태": "⬆️" if change > 0.0001 else ("⬇️" if change < -0.0001 else "—"),
            }
        )
    sim_df = pd.DataFrame(sim_rows)
    st.dataframe(sim_df, use_container_width=True, hide_index=True)

    # 전성분 표기 미리보기
    all_totals_sim = totals.copy()
    for ing_key in eff:
        if ing_key in all_totals_sim.index:
            all_totals_sim[ing_key] = totals[ing_key] + sd * eff[ing_key] / 100

    above_sim = all_totals_sim[all_totals_sim > 1.0].sort_values(ascending=False)
    below_sim = all_totals_sim[all_totals_sim <= 1.0]
    sim_names = [kr_map.get(x, x) for x in above_sim.index] + [
        kr_map.get(x, x) for x in below_sim.index
    ]

    st.markdown(
        '<div class="section-header">📝 변경 후 전성분 표기</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="inci-box">{", ".join(sim_names)}</div>',
        unsafe_allow_html=True,
    )
