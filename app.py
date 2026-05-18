"""
ART Research Assistant - Streamlit App
Dành cho Bác sĩ Nghiên cứu sinh chuyên ngành Hỗ trợ Sinh sản (ART)
Bệnh viện Đa khoa Tâm Anh Hà Nội / Đại học Y Hà Nội
"""

import streamlit as st
from datetime import datetime
import json

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="ART Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Root variables ── */
:root {
    --bg:        #0d1117;
    --surface:   #161b22;
    --border:    #30363d;
    --accent:    #2ea5a8;
    --accent2:   #58a6ff;
    --text:      #e6edf3;
    --muted:     #8b949e;
    --success:   #3fb950;
    --warning:   #d29922;
    --danger:    #f85149;
    --radius:    10px;
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stHeader"] { background: transparent !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* ── Main container ── */
.main .block-container {
    padding: 1.5rem 1.5rem 3rem !important;
    max-width: 1100px !important;
}

/* ── App header ── */
.app-header {
    background: linear-gradient(135deg, #0d1117 0%, #161b22 50%, #0d2137 100%);
    border: 1px solid var(--border);
    border-bottom: 2px solid var(--accent);
    border-radius: var(--radius);
    padding: 1.5rem 2rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
}
.app-header-icon { font-size: 2.2rem; }
.app-header-title { font-size: 1.5rem; font-weight: 700; color: var(--text); margin: 0; }
.app-header-sub { font-size: 0.78rem; color: var(--muted); margin: 0; margin-top: 2px; }
.app-header-badge {
    margin-left: auto;
    background: rgba(46,165,168,0.15);
    border: 1px solid var(--accent);
    color: var(--accent);
    font-size: 0.7rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* ── Tab styles ── */
[data-testid="stTabs"] > div:first-child {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 4px;
    gap: 4px;
    overflow-x: auto;
}
[data-testid="stTabs"] button {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    color: var(--muted) !important;
    border-radius: 7px !important;
    padding: 0.5rem 0.9rem !important;
    border: none !important;
    background: transparent !important;
    transition: all .2s !important;
    white-space: nowrap;
}
[data-testid="stTabs"] button:hover {
    color: var(--text) !important;
    background: rgba(255,255,255,0.05) !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: var(--accent) !important;
    background: rgba(46,165,168,0.12) !important;
    border-bottom: 2px solid var(--accent) !important;
}

/* ── Cards ── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
}
.card-title {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--accent);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}

/* ── Result box ── */
.result-box {
    background: rgba(46,165,168,0.07);
    border: 1px solid rgba(46,165,168,0.35);
    border-left: 4px solid var(--accent);
    border-radius: var(--radius);
    padding: 1.1rem 1.4rem;
    margin-top: 1rem;
}
.result-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--accent);
    margin-bottom: 0.5rem;
}
.result-text { font-size: 0.88rem; color: var(--text); line-height: 1.6; }

/* ── Info/warn chips ── */
.chip {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 500;
    padding: 2px 10px;
    border-radius: 20px;
    margin: 2px;
}
.chip-blue  { background: rgba(88,166,255,0.12); color: var(--accent2); border: 1px solid rgba(88,166,255,0.3); }
.chip-green { background: rgba(63,185,80,0.12);  color: var(--success);  border: 1px solid rgba(63,185,80,0.3); }
.chip-warn  { background: rgba(210,153,34,0.12); color: var(--warning);  border: 1px solid rgba(210,153,34,0.3); }
.chip-red   { background: rgba(248,81,73,0.12);  color: var(--danger);   border: 1px solid rgba(248,81,73,0.3); }

/* ── Code block ── */
.code-wrap {
    background: #010409;
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent2);
    border-radius: var(--radius);
    padding: 1.2rem;
    margin-top: 1rem;
    overflow-x: auto;
}
.code-label {
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--accent2);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.code-wrap pre, .code-wrap code {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    color: #c9d1d9 !important;
    background: transparent !important;
    white-space: pre !important;
    overflow-x: auto;
    display: block;
    line-height: 1.6;
}

/* ── Streamlit widgets dark override ── */
[data-testid="stSelectbox"] > div > div,
[data-testid="stTextInput"] > div > div,
[data-testid="stTextArea"] > div > div {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
    border-radius: 7px !important;
}
[data-testid="stSelectbox"] label,
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
    color: var(--text) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}
[data-testid="stRadio"] > div { gap: 0.4rem !important; }

/* ── Primary button ── */
[data-testid="stButton"] > button {
    background: var(--accent) !important;
    color: #0d1117 !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    border: none !important;
    border-radius: 7px !important;
    padding: 0.55rem 1.4rem !important;
    transition: all .2s !important;
}
[data-testid="stButton"] > button:hover {
    background: #25c2c6 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(46,165,168,0.35) !important;
}

/* ── Download button ── */
[data-testid="stDownloadButton"] > button {
    background: transparent !important;
    color: var(--accent2) !important;
    border: 1px solid var(--accent2) !important;
    font-weight: 500 !important;
    font-size: 0.82rem !important;
    border-radius: 7px !important;
    padding: 0.45rem 1.2rem !important;
}
[data-testid="stDownloadButton"] > button:hover {
    background: rgba(88,166,255,0.1) !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius) !important;
}
[data-testid="stExpander"] summary {
    color: var(--text) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; }

/* ── Info boxes ── */
[data-testid="stInfo"] {
    background: rgba(88,166,255,0.07) !important;
    border: 1px solid rgba(88,166,255,0.3) !important;
    border-radius: var(--radius) !important;
    color: var(--text) !important;
}
[data-testid="stSuccess"] {
    background: rgba(63,185,80,0.07) !important;
    border: 1px solid rgba(63,185,80,0.3) !important;
    border-radius: var(--radius) !important;
    color: var(--text) !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--muted); }

/* ── Responsive tweaks ── */
@media (max-width: 640px) {
    .main .block-container { padding: 1rem !important; }
    .app-header { flex-wrap: wrap; gap: 0.5rem; }
    .app-header-badge { margin-left: 0; }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="app-header">
  <div class="app-header-icon">🔬</div>
  <div>
    <p class="app-header-title">ART Research Assistant</p>
    <p class="app-header-sub">Hỗ trợ Nghiên cứu Sinh sản · Bệnh viện Tâm Anh Hà Nội · Đại học Y Hà Nội</p>
  </div>
  <div class="app-header-badge">v1.0 · 2025</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# DATA – Thiết kế nghiên cứu
# ─────────────────────────────────────────────
RESEARCH_DESIGNS = {
    "So sánh hiệu quả 2 phác đồ kích thích buồng trứng (KT BT)": {
        "design": "Thử nghiệm ngẫu nhiên có đối chứng (RCT)",
        "icon": "🎲",
        "chip": "chip-green",
        "rationale": "Phân ngẫu nhiên bệnh nhân vào hai phác đồ (ví dụ: GnRH agonist dài vs. GnRH antagonist) giúp kiểm soát yếu tố nhiễu, cho phép kết luận nhân-quả về tỷ lệ thai lâm sàng, số noãn thu được.",
        "outcome_examples": "Tỷ lệ thai lâm sàng (%), Số noãn MII, Nồng độ E₂ ngày trigger, Tỷ lệ OHSS",
        "sample_note": "Cần tính cỡ mẫu với power ≥ 80%, α = 0.05. Dùng block randomization theo AMH (thấp/trung/cao).",
        "ref_design": "CONSORT 2010 checklist",
    },
    "Ảnh hưởng của nồng độ AMH đến kết quả IVF": {
        "design": "Nghiên cứu đoàn hệ tiến cứu (Prospective Cohort)",
        "icon": "📈",
        "chip": "chip-blue",
        "rationale": "Theo dõi các chu kỳ IVF theo nhóm AMH (< 1.0; 1.0–3.5; > 3.5 ng/mL), không can thiệp. Phù hợp khi không thể phân ngẫu nhiên theo AMH. Cho phép ước tính RR và Hazard Ratio.",
        "outcome_examples": "Số noãn thu được, Tỷ lệ thụ tinh, Live birth rate, Tỷ lệ hủy chu kỳ do đáp ứng kém",
        "sample_note": "Cần ít nhất 3–5 sự kiện/biến số trong mô hình hồi quy đa biến. Ghi nhận covariates: tuổi, AFC, BMI, phác đồ.",
        "ref_design": "STROBE Statement",
    },
    "Yếu tố nguy cơ thất bại làm tổ nhiều lần (RIF)": {
        "design": "Nghiên cứu bệnh-chứng (Case-Control)",
        "icon": "⚖️",
        "chip": "chip-warn",
        "rationale": "Nhóm bệnh: ≥ 3 chu kỳ chuyển phôi thất bại. Nhóm chứng: ≥ 1 chu kỳ thành công. Tính OR cho từng yếu tố (hình thái tử cung, thrombophilia, miễn dịch). Tiết kiệm thời gian và chi phí cho kết cục hiếm gặp.",
        "outcome_examples": "OR của bất thường tử cung, OR của hội chứng kháng phospholipid, OR của DOR",
        "sample_note": "Tỷ lệ bệnh:chứng = 1:2 hoặc 1:3 để tăng power. Matching theo tuổi ± 2 năm.",
        "ref_design": "STROBE Statement (Case-Control extension)",
    },
    "Tỷ lệ DOR trong dân số vô sinh tại Hà Nội": {
        "design": "Nghiên cứu mô tả cắt ngang (Cross-sectional)",
        "icon": "📊",
        "chip": "chip-blue",
        "rationale": "Khảo sát tại một thời điểm để ước tính tần suất Dự trữ buồng trứng giảm (DOR: AMH < 1.2 ng/mL, AFC < 7) trong dân số vô sinh đến khám. Phù hợp cho bước đầu xây dựng số liệu nền.",
        "outcome_examples": "Tỷ lệ DOR (%), Trung vị AMH theo nhóm tuổi, Phân bố AFC",
        "sample_note": "Công thức ước tính tỷ lệ: n = Z²·p(1-p)/d². Với p dự đoán = 20%, d = 5%, n ≈ 246.",
        "ref_design": "STROBE Statement",
    },
    "Kết cục sản khoa của trẻ sinh ra từ IVF so với tự nhiên": {
        "design": "Nghiên cứu đoàn hệ hồi cứu (Retrospective Cohort)",
        "icon": "📁",
        "chip": "chip-blue",
        "rationale": "Khai thác hồ sơ bệnh án: so sánh cân nặng sơ sinh, tuổi thai, tỷ lệ dị tật bẩm sinh giữa trẻ IVF và tự nhiên. Nhanh, rẻ nhưng phụ thuộc chất lượng ghi chép.",
        "outcome_examples": "Cân nặng sơ sinh (g), Tuổi thai (tuần), Tỷ lệ sinh non, Apgar score",
        "sample_note": "Kiểm soát confounding bằng Propensity Score Matching (PSM) hoặc hồi quy logistic đa biến.",
        "ref_design": "STROBE Statement",
    },
    "Tác động của bổ sung DHEA lên đáp ứng buồng trứng": {
        "design": "Thử nghiệm ngẫu nhiên có đối chứng (RCT)",
        "icon": "🎲",
        "chip": "chip-green",
        "rationale": "Can thiệp: DHEA 25–75 mg/ngày × 8–12 tuần trước chu kỳ IVF vs. placebo. Đo lường AMH, AFC, số noãn sau can thiệp. Đây là thiết kế tiêu chuẩn vàng cho can thiệp dược lý.",
        "outcome_examples": "ΔAMH (ng/mL), ΔAFC, Số noãn MII, Tỷ lệ thai lâm sàng",
        "sample_note": "Mù đôi nếu có thể. Phân tích intention-to-treat (ITT) và per-protocol (PP) song song.",
        "ref_design": "CONSORT 2010 checklist",
    },
    "Giá trị tiên lượng của PGT-A với bệnh nhân cao tuổi": {
        "design": "Nghiên cứu đoàn hệ tiến cứu (Prospective Cohort)",
        "icon": "📈",
        "chip": "chip-blue",
        "rationale": "Theo dõi bệnh nhân ≥ 38 tuổi có PGT-A vs. không PGT-A để so sánh live birth rate, tỷ lệ sảy thai. Không thể RCT vì lý do đạo đức và chi phí.",
        "outcome_examples": "Live birth rate, Tỷ lệ sảy thai lâm sàng, Tỷ lệ phôi euploid/tổng phôi",
        "sample_note": "Phân tầng theo tuổi (38–40; 41–43; ≥ 44) và số phôi sinh thiết.",
        "ref_design": "STROBE Statement",
    },
}

# ─────────────────────────────────────────────
# DATA – Kiểm định thống kê
# ─────────────────────────────────────────────
STAT_TESTS = {
    # (var_type, distribution, n_groups): result
    ("continuous", "normal", "2_independent"): {
        "test": "Independent Samples T-test",
        "r_func": "t.test(x, y, var.equal = FALSE)",  # Welch
        "assumption": "Phân phối chuẩn, phương sai có thể khác nhau (Welch)",
        "art_example": "So sánh nồng độ AMH trung bình giữa 2 nhóm phác đồ (antagonist vs. agonist dài)",
        "post_hoc": "—",
    },
    ("continuous", "normal", "2_paired"): {
        "test": "Paired T-test",
        "r_func": "t.test(before, after, paired = TRUE)",
        "assumption": "Hiệu số phân phối chuẩn",
        "art_example": "So sánh nồng độ E₂ trước và sau kích thích buồng trứng trong cùng bệnh nhân",
        "post_hoc": "—",
    },
    ("continuous", "normal", "3plus"): {
        "test": "ANOVA một chiều (One-way ANOVA)",
        "r_func": "aov(outcome ~ group, data = df)",
        "assumption": "Phân phối chuẩn, phương sai đồng nhất (Levene test)",
        "art_example": "So sánh số noãn MII giữa 3 nhóm phác đồ kích thích (dài / ngắn / antagonist)",
        "post_hoc": "Tukey HSD hoặc Bonferroni",
    },
    ("continuous", "skewed", "2_independent"): {
        "test": "Mann–Whitney U (Wilcoxon rank-sum)",
        "r_func": "wilcox.test(x, y, exact = FALSE)",
        "assumption": "Không cần phân phối chuẩn; so sánh median",
        "art_example": "So sánh nồng độ AFC (phân phối lệch phải) giữa nhóm DOR và bình thường",
        "post_hoc": "—",
    },
    ("continuous", "skewed", "2_paired"): {
        "test": "Wilcoxon Signed-rank Test",
        "r_func": "wilcox.test(before, after, paired = TRUE)",
        "assumption": "Phân phối không chuẩn, dữ liệu cặp",
        "art_example": "So sánh BMI bệnh nhân trước và sau can thiệp lối sống",
        "post_hoc": "—",
    },
    ("continuous", "skewed", "3plus"): {
        "test": "Kruskal–Wallis Test",
        "r_func": "kruskal.test(outcome ~ group, data = df)",
        "assumption": "Phi tham số, ≥ 3 nhóm độc lập",
        "art_example": "So sánh nồng độ FSH cơ bản giữa 4 nhóm tuổi (< 30; 30–35; 36–40; > 40)",
        "post_hoc": "Dunn test (dunn.test package) với Bonferroni correction",
    },
    ("categorical", "—", "2x2"): {
        "test": "Chi-square Test (Pearson) hoặc Fisher's Exact",
        "r_func": "chisq.test(table(var1, var2))  # hoặc fisher.test()",
        "assumption": "Chi-square: kỳ vọng ≥ 5 ở mỗi ô. Fisher: dùng khi n nhỏ",
        "art_example": "So sánh tỷ lệ thai lâm sàng (có/không) giữa 2 phác đồ KT BT",
        "post_hoc": "—",
    },
    ("categorical", "—", "rxc"): {
        "test": "Chi-square Test (bảng r×c)",
        "r_func": "chisq.test(table(var1, var2))",
        "assumption": "Kỳ vọng ≥ 5 trong ≥ 80% ô; không ô nào = 0",
        "art_example": "So sánh phân loại phôi (tốt / trung bình / kém) theo phác đồ kích thích",
        "post_hoc": "Residuals hoặc phân tích từng cặp với Bonferroni",
    },
    ("categorical", "—", "matched"): {
        "test": "McNemar Test",
        "r_func": "mcnemar.test(table(before, after))",
        "assumption": "Dữ liệu cặp nhị phân (trước/sau)",
        "art_example": "So sánh tỷ lệ phát hiện đột biến gen trước và sau tư vấn di truyền (cùng mẫu)",
        "post_hoc": "—",
    },
    ("survival", "—", "2_groups"): {
        "test": "Log-rank Test + Kaplan-Meier",
        "r_func": "survfit(Surv(time, event) ~ group, data = df)",
        "assumption": "Proportional hazards (kiểm tra Schoenfeld residuals)",
        "art_example": "So sánh thời gian đến có thai lâm sàng giữa nhóm PGT-A và không PGT-A",
        "post_hoc": "Cox proportional hazards model",
    },
}

# ─────────────────────────────────────────────
# DATA – Code R mẫu
# ─────────────────────────────────────────────
R_CODES = {
    "T-test (Welch) – So sánh 2 nhóm độc lập, phân phối chuẩn": """# ══════════════════════════════════════════════════════
#  T-test (Welch) – So sánh 2 nhóm độc lập
#  Ví dụ: AMH (ng/mL) giữa phác đồ agonist vs antagonist
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)
library(rstatix)

# 1. Đọc dữ liệu ----
df <- read_csv("ivf_data.csv")   # cột: amh, protocol ("agonist"/"antagonist")

# 2. Kiểm tra phân phối chuẩn ----
df %>%
  group_by(protocol) %>%
  shapiro_test(amh)

# 3. Kiểm tra phương sai đồng nhất ----
levene_test(df, amh ~ protocol)

# 4. Thực hiện Welch T-test ----
t_result <- t.test(amh ~ protocol, data = df, var.equal = FALSE)
print(t_result)

# 5. Bảng tóm tắt với gtsummary ----
df %>%
  select(amh, protocol) %>%
  tbl_summary(
    by = protocol,
    statistic = amh ~ "{mean} ± {sd}",
    label  = amh ~ "Nồng độ AMH (ng/mL)",
    digits = amh ~ 2
  ) %>%
  add_p(test = amh ~ "t.test") %>%
  add_overall() %>%
  bold_labels() %>%
  modify_caption("**Bảng 1. So sánh AMH theo phác đồ kích thích**")
""",

    "Mann–Whitney U – So sánh 2 nhóm độc lập, phân phối lệch": """# ══════════════════════════════════════════════════════
#  Mann–Whitney U (Wilcoxon rank-sum)
#  Ví dụ: AFC giữa nhóm DOR và dự trữ bình thường
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)
library(rstatix)

df <- read_csv("ivf_data.csv")   # cột: afc, group ("DOR"/"Normal")

# 1. Kiểm tra phân phối ----
df %>% group_by(group) %>% shapiro_test(afc)

# 2. Mann-Whitney U ----
wilcox_result <- wilcox.test(afc ~ group, data = df,
                              exact = FALSE, conf.int = TRUE)
print(wilcox_result)

# 3. Effect size (r = Z / sqrt(N)) ----
df %>% wilcox_effsize(afc ~ group)

# 4. Bảng với gtsummary ----
df %>%
  select(afc, group) %>%
  tbl_summary(
    by = group,
    statistic = afc ~ "{median} ({p25}, {p75})",
    label  = afc ~ "AFC (số nang)",
    digits = afc ~ 0
  ) %>%
  add_p(test = afc ~ "wilcox.test") %>%
  add_overall() %>%
  bold_labels() %>%
  modify_caption("**Bảng 1. So sánh AFC giữa nhóm DOR và bình thường**")
""",

    "Chi-square / Fisher's Exact – So sánh tỷ lệ": """# ══════════════════════════════════════════════════════
#  Chi-square / Fisher's Exact Test
#  Ví dụ: Tỷ lệ thai lâm sàng giữa 2 phác đồ
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)

df <- read_csv("ivf_data.csv")   # cột: pregnant ("Yes"/"No"), protocol

# 1. Bảng tần suất ----
tab <- table(df$protocol, df$pregnant)
print(tab)

# 2. Chi-square (dùng Fisher nếu n nhỏ) ----
chisq.test(tab)
# fisher.test(tab)   # bỏ comment nếu expected < 5

# 3. Tính Relative Risk (RR) và Odds Ratio (OR) ----
library(epitools)
riskratio(tab)
oddsratio(tab)

# 4. Bảng đẹp với gtsummary ----
df %>%
  select(pregnant, protocol) %>%
  tbl_summary(
    by = protocol,
    statistic = pregnant ~ "{n} ({p}%)",
    label  = pregnant ~ "Thai lâm sàng"
  ) %>%
  add_p(test = pregnant ~ "chisq.test") %>%
  add_overall() %>%
  bold_labels() %>%
  modify_caption("**Bảng 1. Tỷ lệ thai lâm sàng theo phác đồ**")
""",

    "ANOVA + Post-hoc Tukey – So sánh ≥ 3 nhóm, phân phối chuẩn": """# ══════════════════════════════════════════════════════
#  One-way ANOVA + Tukey HSD Post-hoc
#  Ví dụ: Số noãn MII giữa 3 phác đồ kích thích
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)
library(rstatix)

df <- read_csv("ivf_data.csv")   # cột: mii_oocytes, protocol (3 nhóm)

# 1. Kiểm tra giả định ----
df %>% group_by(protocol) %>% shapiro_test(mii_oocytes)
levene_test(df, mii_oocytes ~ protocol)

# 2. ANOVA ----
aov_model <- aov(mii_oocytes ~ protocol, data = df)
summary(aov_model)

# 3. Post-hoc Tukey ----
tukey_result <- TukeyHSD(aov_model)
print(tukey_result)
plot(tukey_result)

# 4. Bảng gtsummary ----
df %>%
  select(mii_oocytes, protocol) %>%
  tbl_summary(
    by = protocol,
    statistic = mii_oocytes ~ "{mean} ± {sd}",
    label  = mii_oocytes ~ "Số noãn MII"
  ) %>%
  add_p(test = mii_oocytes ~ "aov") %>%
  add_overall() %>%
  bold_labels() %>%
  modify_caption("**Bảng 1. Số noãn MII theo phác đồ kích thích**")
""",

    "Kruskal-Wallis + Dunn – So sánh ≥ 3 nhóm, phân phối lệch": """# ══════════════════════════════════════════════════════
#  Kruskal-Wallis + Dunn Post-hoc
#  Ví dụ: FSH cơ bản theo 4 nhóm tuổi
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)
library(rstatix)
library(dunn.test)

df <- read_csv("ivf_data.csv")   # cột: fsh_basal, age_group (4 nhóm)

# 1. Kruskal-Wallis ----
kruskal_result <- kruskal.test(fsh_basal ~ age_group, data = df)
print(kruskal_result)

# 2. Post-hoc Dunn với Bonferroni ----
dunn.test(df$fsh_basal, df$age_group,
          method = "bonferroni", kw = TRUE)

# 3. Effect size eta-squared ----
df %>% kruskal_effsize(fsh_basal ~ age_group)

# 4. Bảng gtsummary ----
df %>%
  select(fsh_basal, age_group) %>%
  tbl_summary(
    by = age_group,
    statistic = fsh_basal ~ "{median} ({p25}, {p75})",
    label  = fsh_basal ~ "FSH cơ bản (IU/L)"
  ) %>%
  add_p(test = fsh_basal ~ "kruskal.test") %>%
  add_overall() %>%
  bold_labels() %>%
  modify_caption("**Bảng 1. FSH cơ bản theo nhóm tuổi**")
""",

    "Kaplan-Meier + Log-rank – Phân tích thời gian đến sự kiện": """# ══════════════════════════════════════════════════════
#  Kaplan-Meier Survival Analysis + Log-rank Test
#  Ví dụ: Thời gian đến thai lâm sàng (PGT-A vs không PGT-A)
# ══════════════════════════════════════════════════════
library(tidyverse)
library(survival)
library(survminer)
library(gtsummary)

df <- read_csv("ivf_data.csv")
# Cột cần có:
#   time_to_preg : số tháng từ bắt đầu điều trị đến có thai (hoặc censored)
#   event        : 1 = có thai, 0 = censored
#   pgt_group    : "PGT-A" / "No PGT-A"

# 1. Ước tính Kaplan-Meier ----
km_fit <- survfit(Surv(time_to_preg, event) ~ pgt_group, data = df)
print(km_fit)

# 2. Log-rank test ----
log_rank <- survdiff(Surv(time_to_preg, event) ~ pgt_group, data = df)
print(log_rank)

# 3. Biểu đồ KM ----
ggsurvplot(km_fit, data = df,
           pval = TRUE, conf.int = TRUE,
           risk.table = TRUE,
           legend.labs = c("No PGT-A", "PGT-A"),
           xlab = "Thời gian (tháng)",
           ylab = "Xác suất chưa có thai lâm sàng",
           title = "Kaplan-Meier: Thời gian đến thai lâm sàng",
           palette = c("#2ea5a8", "#f85149"))

# 4. Cox regression (điều chỉnh covariates) ----
cox_model <- coxph(Surv(time_to_preg, event) ~ pgt_group + age + amh,
                   data = df)
tbl_regression(cox_model, exponentiate = TRUE) %>%
  bold_labels() %>%
  bold_p(t = 0.05)
""",

    "Hồi quy Logistic – Phân tích yếu tố nguy cơ": """# ══════════════════════════════════════════════════════
#  Hồi quy Logistic Đơn & Đa biến
#  Ví dụ: Yếu tố nguy cơ thất bại làm tổ (RIF)
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)
library(finalfit)

df <- read_csv("ivf_data.csv")
# Biến phụ thuộc: rif (1 = có RIF, 0 = không)
# Biến độc lập: age, amh, uterine_anomaly, thrombophilia, endometriosis

# 1. Hồi quy đơn biến ----
uvars <- c("age", "amh", "uterine_anomaly", "thrombophilia", "endometriosis")
uni_table <- df %>%
  tbl_uvregression(
    method = glm,
    y = rif,
    method.args = list(family = binomial),
    exponentiate = TRUE
  ) %>%
  bold_p(t = 0.05)

# 2. Hồi quy đa biến ----
multi_model <- glm(rif ~ age + amh + uterine_anomaly + thrombophilia + endometriosis,
                   data = df, family = binomial)

multi_table <- tbl_regression(multi_model, exponentiate = TRUE) %>%
  bold_p(t = 0.05) %>%
  bold_labels()

# 3. Gộp bảng đơn + đa biến ----
tbl_merge(
  tbls = list(uni_table, multi_table),
  tab_spanner = c("**Đơn biến**", "**Đa biến**")
) %>%
  modify_caption("**Bảng 2. Yếu tố nguy cơ RIF – Hồi quy Logistic**")

# 4. Kiểm tra mô hình ----
library(pROC)
roc_obj <- roc(df$rif, predict(multi_model, type = "response"))
auc(roc_obj)
plot(roc_obj, col = "#2ea5a8", lwd = 2,
     main = paste("ROC curve – AUC =", round(auc(roc_obj), 3)))
""",

    "Tổng hợp Bảng 1 (Đặc điểm mẫu) – gtsummary": """# ══════════════════════════════════════════════════════
#  Bảng 1 – Đặc điểm chung của mẫu nghiên cứu
#  Chuẩn báo cáo lâm sàng với gtsummary
# ══════════════════════════════════════════════════════
library(tidyverse)
library(gtsummary)

df <- read_csv("ivf_data.csv")
# Giả sử cột: age, bmi, amh, afc, fsh_basal,
#             protocol, pregnant, parity_group

df %>%
  select(age, bmi, amh, afc, fsh_basal,
         protocol, pregnant, parity_group) %>%
  tbl_summary(
    by = protocol,
    statistic = list(
      all_continuous()  ~ "{mean} ± {sd}",
      all_categorical() ~ "{n} ({p}%)"
    ),
    label = list(
      age          ~ "Tuổi (năm)",
      bmi          ~ "BMI (kg/m²)",
      amh          ~ "AMH (ng/mL)",
      afc          ~ "AFC (nang)",
      fsh_basal    ~ "FSH cơ bản (IU/L)",
      pregnant     ~ "Thai lâm sàng",
      parity_group ~ "Tiền sử sinh con"
    ),
    digits = list(all_continuous() ~ 2),
    missing = "no"
  ) %>%
  add_p() %>%
  add_overall() %>%
  add_n() %>%
  bold_labels() %>%
  italicize_levels() %>%
  modify_spanning_header(all_stat_cols() ~ "**Phác đồ kích thích**") %>%
  modify_caption("**Bảng 1. Đặc điểm chung mẫu nghiên cứu**") %>%
  as_gt() %>%
  gt::tab_source_note("Dữ liệu trình bày: Trung bình ± SD hoặc n (%)")
""",
}

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "🔭  Thiết kế Nghiên cứu",
    "📐  Kiểm định Thống kê",
    "💻  Code R Thực chiến",
    "📝  Ghi chú Obsidian",
])

# ══════════════════════════════════════════════
# TAB 1 – Thiết kế nghiên cứu
# ══════════════════════════════════════════════
with tab1:
    st.markdown('<div class="card"><div class="card-title">🔭 Bộ tra cứu thiết kế nghiên cứu ART</div>', unsafe_allow_html=True)
    st.markdown("Chọn bài toán lâm sàng → nhận gợi ý thiết kế nghiên cứu phù hợp.", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    clinical_q = st.selectbox(
        "📋 Bài toán lâm sàng / Câu hỏi nghiên cứu",
        options=list(RESEARCH_DESIGNS.keys()),
        index=0,
    )

    if st.button("🔍 Tra cứu thiết kế", key="btn_design"):
        d = RESEARCH_DESIGNS[clinical_q]
        st.markdown(f"""
<div class="result-box">
  <div class="result-title">{d['icon']} Thiết kế được gợi ý: {d['design']}</div>
  <div class="result-text">
    <b>📌 Câu hỏi nghiên cứu:</b> {clinical_q}<br><br>
    <b>💡 Lý do lựa chọn:</b><br>{d['rationale']}<br><br>
    <b>📊 Biến kết cục ví dụ:</b> {d['outcome_examples']}<br><br>
    <b>🧮 Lưu ý cỡ mẫu:</b> {d['sample_note']}<br><br>
    <b>📄 Tiêu chuẩn báo cáo:</b> <span class="chip chip-blue">{d['ref_design']}</span>
  </div>
</div>
""", unsafe_allow_html=True)

    st.markdown("---")
    with st.expander("📚 Xem toàn bộ bảng tra cứu thiết kế"):
        for q, d in RESEARCH_DESIGNS.items():
            st.markdown(f"**{d['icon']} {q}**  →  `{d['design']}`")

# ══════════════════════════════════════════════
# TAB 2 – Kiểm định thống kê
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="card"><div class="card-title">📐 Trình chọn kiểm định thống kê</div>', unsafe_allow_html=True)
    st.markdown("Chọn đặc điểm biến số và số nhóm → nhận kiểm định phù hợp.", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        var_type = st.radio(
            "🔢 Loại biến số",
            ["continuous", "categorical", "survival"],
            format_func=lambda x: {
                "continuous": "📏 Liên tục (AMH, số noãn, FSH…)",
                "categorical": "🏷️ Phân loại (có/không thai, phân loại phôi…)",
                "survival": "⏱️ Thời gian sự kiện (time-to-pregnancy…)",
            }[x],
        )
    with col2:
        if var_type == "continuous":
            distribution = st.radio(
                "📊 Phân phối",
                ["normal", "skewed"],
                format_func=lambda x: {
                    "normal": "✅ Chuẩn (Shapiro-Wilk p > 0.05)",
                    "skewed": "⚠️ Lệch / Không chuẩn",
                }[x],
            )
        elif var_type == "categorical":
            distribution = "—"
        else:
            distribution = "—"

    if var_type == "continuous":
        n_groups = st.radio(
            "👥 Số nhóm / Cấu trúc dữ liệu",
            ["2_independent", "2_paired", "3plus"],
            format_func=lambda x: {
                "2_independent": "2 nhóm độc lập",
                "2_paired": "2 nhóm cặp (trước/sau)",
                "3plus": "≥ 3 nhóm độc lập",
            }[x],
        )
    elif var_type == "categorical":
        n_groups = st.radio(
            "📋 Cấu trúc bảng",
            ["2x2", "rxc", "matched"],
            format_func=lambda x: {
                "2x2": "Bảng 2×2 (2 biến nhị phân)",
                "rxc": "Bảng r×c (≥ 3 nhóm hoặc ≥ 3 mức)",
                "matched": "Dữ liệu cặp nhị phân (McNemar)",
            }[x],
        )
    else:
        n_groups = "2_groups"

    if st.button("📐 Chọn kiểm định", key="btn_stat"):
        key = (var_type, distribution, n_groups)
        if key in STAT_TESTS:
            r = STAT_TESTS[key]
            st.markdown(f"""
<div class="result-box">
  <div class="result-title">✅ Kiểm định được gợi ý: {r['test']}</div>
  <div class="result-text">
    <b>📌 Ví dụ ART:</b> {r['art_example']}<br><br>
    <b>⚙️ Hàm R:</b> <code>{r['r_func']}</code><br><br>
    <b>📋 Giả định:</b> {r['assumption']}<br><br>
    <b>🔁 Post-hoc:</b> {r['post_hoc']}
  </div>
</div>
""", unsafe_allow_html=True)
        else:
            st.warning("Không tìm thấy kiểm định phù hợp với lựa chọn này.")

# ══════════════════════════════════════════════
# TAB 3 – Code R
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="card"><div class="card-title">💻 Bộ sinh Code R thực chiến cho IVF</div>', unsafe_allow_html=True)
    st.markdown("Chọn phân tích → copy code R hoàn chỉnh với `tidyverse` + `gtsummary`.", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    selected_code = st.selectbox(
        "🧬 Chọn loại phân tích thống kê",
        options=list(R_CODES.keys()),
    )

    if st.button("⚡ Sinh Code R", key="btn_r"):
        code = R_CODES[selected_code]
        st.markdown(f"""
<div class="code-wrap">
  <div class="code-label">R · tidyverse + gtsummary</div>
  <pre><code>{code}</code></pre>
</div>
""", unsafe_allow_html=True)
        st.code(code, language="r")
        st.download_button(
            label="⬇️ Tải về .R",
            data=code,
            file_name=f"art_{selected_code[:40].lower().replace(' ', '_')}.R",
            mime="text/plain",
        )

    st.markdown("---")
    st.markdown('<div class="card"><div class="card-title">📦 Packages cần cài đặt</div>', unsafe_allow_html=True)
    st.code("""
install.packages(c(
  "tidyverse", "gtsummary", "rstatix",
  "survival", "survminer", "finalfit",
  "epitools", "dunn.test", "pROC", "gt"
))
""", language="r")
    st.markdown("</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# TAB 4 – Ghi chú Obsidian
# ══════════════════════════════════════════════
with tab4:
    st.markdown('<div class="card"><div class="card-title">📝 Markdown Generator – Ghi chú Obsidian</div>', unsafe_allow_html=True)
    st.markdown("Nhập ý tưởng nghiên cứu thô → xuất file `.md` chuẩn Second Brain.", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    col_left, col_right = st.columns([1, 1])
    with col_left:
        note_title = st.text_input("📌 Tiêu đề ghi chú", placeholder="VD: Ảnh hưởng AMH đến kết quả IVF")
        note_tags = st.text_input(
            "🏷️ Tags (ngăn cách bằng dấu phẩy)",
            placeholder="VD: IVF, AMH, cohort, Tâm Anh",
        )
        note_status = st.selectbox("📊 Trạng thái", ["🌱 Seedling", "🌿 Budding", "🌳 Evergreen"])
        note_type = st.selectbox(
            "📁 Loại ghi chú",
            ["💡 Ý tưởng nghiên cứu", "📊 Protocol", "📈 Kết quả phân tích", "📚 Literature note", "🗒️ Meeting note"]
        )

    with col_right:
        note_body = st.text_area(
            "✍️ Nội dung ý tưởng / ghi chú thô",
            height=200,
            placeholder="""VD:
Muốn nghiên cứu liệu nồng độ AMH có predict được số noãn MII không.
- Nhóm AMH thấp < 1.2 ng/mL
- Nhóm AMH trung 1.2–3.5
- Nhóm AMH cao > 3.5
Thiết kế cohort tiến cứu. Cỡ mẫu ~150/nhóm.
Endpoint: số noãn MII, tỷ lệ phôi ngày 5."""
        )
        note_question = st.text_input(
            "❓ Câu hỏi nghiên cứu / Hypothesis",
            placeholder="VD: AMH > 1.2 ng/mL có liên quan độc lập với số noãn MII ≥ 4?"
        )

    related_notes = st.text_input(
        "🔗 Liên kết đến ghi chú khác (Wikilinks, ngăn cách bằng dấu phẩy)",
        placeholder="VD: [[DOR Protocol]], [[OHSS Prevention]], [[AMH Cutoff]]"
    )

    if st.button("📄 Tạo file Markdown", key="btn_md"):
        if not note_title.strip():
            st.warning("Vui lòng nhập tiêu đề ghi chú.")
        else:
            today = datetime.now().strftime("%Y-%m-%d")
            tags_list = [t.strip() for t in note_tags.split(",") if t.strip()]
            tags_yaml = "\n".join([f'  - "{t}"' for t in tags_list]) if tags_list else '  - "ART"'
            links = [l.strip() for l in related_notes.split(",") if l.strip()]
            links_md = "\n".join([f"- {l}" for l in links]) if links else "- (chưa có)"

            md_content = f"""---
title: "{note_title}"
date: {today}
type: {note_type}
status: {note_status}
tags:
{tags_yaml}
author: "BS. Nghiên cứu sinh – BV Tâm Anh Hà Nội / ĐH Y Hà Nội"
---

# {note_title}

> [!info] Metadata
> - **Ngày tạo:** {today}
> - **Loại:** {note_type}
> - **Trạng thái:** {note_status}

---

## ❓ Câu hỏi / Hypothesis

{note_question if note_question.strip() else "_Chưa có_"}

---

## 📋 Nội dung / Ý tưởng

{note_body if note_body.strip() else "_Chưa có_"}

---

## 🔗 Liên kết

{links_md}

---

## 📝 Todo / Next steps

- [ ] Tìm kiếm tài liệu liên quan
- [ ] Xây dựng protocol sơ bộ
- [ ] Ước tính cỡ mẫu
- [ ] Trình đề cương lên Hội đồng

---

*Ghi chú tạo bởi ART Research Assistant · {today}*
"""
            st.success("✅ Đã tạo file Markdown!")
            st.markdown('<div class="code-wrap"><div class="code-label">Markdown Preview</div>', unsafe_allow_html=True)
            st.markdown(md_content)
            st.markdown("</div>", unsafe_allow_html=True)

            filename = note_title.strip().replace(" ", "_").replace("/", "-")[:50]
            st.download_button(
                label=f"⬇️ Tải về {filename}.md",
                data=md_content,
                file_name=f"{filename}.md",
                mime="text/markdown",
            )

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div style="margin-top:3rem; padding: 1rem 1.4rem;
     background: #161b22; border: 1px solid #30363d;
     border-radius: 10px; text-align: center;">
  <span style="color:#8b949e; font-size:0.75rem;">
    🔬 <b>ART Research Assistant v1.0</b> &nbsp;·&nbsp;
    Bệnh viện Đa khoa Tâm Anh Hà Nội &nbsp;·&nbsp;
    Đại học Y Hà Nội &nbsp;·&nbsp;
    Built with Streamlit · Python
  </span>
</div>
""", unsafe_allow_html=True)