#!/usr/bin/env python3
"""Generate PDF version of the equity research report using fpdf2."""

import os
from fpdf import FPDF

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "..", "Data")
OUT_DIR = os.path.join(SCRIPT_DIR, "..", "RL_PVH_Analysis")


def safe(text):
    """Replace non-latin1 characters for fpdf2 core fonts."""
    return text.replace("\u2014", "--").replace("\u2013", "-").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')


class ReportPDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 5, "Caimanes Alternative Data  |  Equity Research  |  RL vs PVH", align="R")
        self.ln(8)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def section_title(self, title):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(13, 27, 42)
        self.cell(0, 12, safe(title), new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(30, 136, 229)
        self.set_line_width(0.8)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(6)

    def sub_title(self, title):
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(27, 40, 56)
        self.cell(0, 10, safe(title), new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def body_text(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 5.5, safe(text))
        self.ln(3)

    def add_chart(self, img_path, caption=""):
        if os.path.exists(img_path):
            w = self.w - self.l_margin - self.r_margin
            if self.get_y() + 85 > self.h - 30:
                self.add_page()
            self.image(img_path, x=self.l_margin, w=w, h=0)
            if caption:
                self.set_font("Helvetica", "I", 8)
                self.set_text_color(100, 100, 100)
                self.cell(0, 5, safe(caption), new_x="LMARGIN", new_y="NEXT", align="C")
            self.ln(5)

    def add_table(self, headers, rows, col_widths=None):
        if self.get_y() + 10 * (len(rows) + 1) > self.h - 30:
            self.add_page()
        if col_widths is None:
            total_w = self.w - self.l_margin - self.r_margin
            col_widths = [total_w / len(headers)] * len(headers)

        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(26, 26, 46)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 8, safe(h), border=1, fill=True, align="C")
        self.ln()

        self.set_font("Helvetica", "", 9)
        self.set_text_color(40, 40, 40)
        for j, row in enumerate(rows):
            if j % 2 == 0:
                self.set_fill_color(249, 249, 251)
            else:
                self.set_fill_color(255, 255, 255)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 7, safe(str(cell)), border=1, fill=True, align="C")
            self.ln()
        self.ln(4)


def build_pdf():
    pdf = ReportPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ---- TITLE PAGE ----
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(13, 27, 42)
    pdf.cell(0, 15, "EQUITY RESEARCH REPORT", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 18)
    pdf.set_text_color(30, 136, 229)
    pdf.cell(0, 12, "Ralph Lauren (RL) -- BUY", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_text_color(255, 112, 67)
    pdf.cell(0, 12, "PVH Corp (PVH) -- HOLD/SELL", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 8, "Caimanes Alternative Data  |  March 2026", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(20)
    pdf.set_draw_color(30, 136, 229)
    pdf.set_line_width(1)
    x_mid = pdf.w / 2
    pdf.line(x_mid - 60, pdf.get_y(), x_mid + 60, pdf.get_y())

    # ---- SECTION 1 ----
    pdf.add_page()
    pdf.section_title("1. Executive Summary & Ratings")
    pdf.body_text(
        "Ralph Lauren Corporation represents the strongest risk-adjusted opportunity "
        "in premium U.S. apparel. Our multi-dimensional analysis -- spanning financial "
        "fundamentals, promotional behavior, and geospatial store intelligence -- reveals "
        "a company that has structurally separated itself from the discount-driven "
        "trajectory of its closest comp, PVH Corp."
    )
    pdf.body_text(
        "RL's gross margin now stands at 64.4% (FY2024), 8.8pp above PVH's 55.6%, "
        "driven by a deliberate DTC channel shift (now 61% of revenue) and systematic "
        "reduction in off-price distribution. We rate RL a BUY on margin expansion "
        "durability and PVH a HOLD/SELL on continued discount cycle exposure."
    )
    pdf.add_table(
        ["Company", "Rating", "Thesis"],
        [
            ["Ralph Lauren (RL)", "BUY", "Margin expansion via DTC + price discipline"],
            ["PVH Corp (PVH)", "HOLD/SELL", "Discount cycle + outlet dependency"],
        ],
        [50, 30, 110]
    )
    pdf.sub_title("Three Analytical Pillars")
    pdf.body_text("1. Financial Divergence -- RL gross margin 8.8pp above PVH (FY2024)")
    pdf.body_text("2. Discount Cycle Evidence -- PVH maintains 2-3x the discount language of RL in SEC filings")
    pdf.body_text("3. Location Intelligence -- 44% of RL stores in Tier 1 (>$100K HHI) vs 28% for PVH")

    # ---- SECTION 2 ----
    pdf.add_page()
    pdf.section_title("2. Industry Context")
    pdf.body_text(
        "The global premium apparel industry is shifting from wholesale-dependent "
        "distribution to direct-to-consumer (DTC) retail. Brands that pivot to DTC "
        "recapture pricing power, collect first-party data, and control the brand "
        "experience. DTC gross margins typically run 15-25pp above wholesale."
    )
    pdf.body_text(
        "Ralph Lauren's execution of this shift -- reducing wholesale doors by ~30% "
        "since 2017 while growing DTC to 61% of revenue -- is the clearest case study. "
        "PVH Corp, managing Tommy Hilfiger and Calvin Klein, has been slower, leaving "
        "both brands exposed to the wholesale markdown cycle."
    )

    # ---- SECTION 3 ----
    pdf.add_page()
    pdf.section_title("3. Financial Analysis -- Margin Divergence")
    pdf.add_chart(os.path.join(DATA_DIR, "gross_margin_comparison.png"), "Gross Margin: RL vs PVH (FY2019-2024)")
    pdf.add_chart(os.path.join(DATA_DIR, "operating_margin_comparison.png"), "Operating Margin: RL vs PVH (FY2019-2024)")

    pdf.add_page()
    pdf.sub_title("Revenue Channel Mix")
    pdf.add_chart(os.path.join(DATA_DIR, "rl_revenue_mix.png"), "Ralph Lauren: DTC vs Wholesale")
    pdf.add_chart(os.path.join(DATA_DIR, "pvh_revenue_mix.png"), "PVH Corp: DTC vs Wholesale")
    pdf.body_text(
        "The margin divergence is structural, not cyclical. RL's gross margin expanded "
        "from 62.9% (FY2019) to 64.4% (FY2024) while PVH compressed from 60.4% to "
        "55.6%. The 8.8pp FY2024 gap is the widest in recent history, driven by RL's "
        "DTC shift from 50.7% to 61.0% of revenue."
    )

    # ---- SECTION 4 ----
    pdf.add_page()
    pdf.section_title("4. Brand Dilution Evidence")
    pdf.add_chart(os.path.join(DATA_DIR, "pvh_discount_margin_trend.png"), "PVH: Discount Intensity vs Gross Margin")
    pdf.add_chart(os.path.join(DATA_DIR, "rl_discount_margin_trend.png"), "RL: Discount Intensity vs Gross Margin")

    pdf.add_page()
    pdf.add_chart(os.path.join(DATA_DIR, "pvh_discount_scatter.png"), "PVH: Scatter with Regression Line")
    pdf.add_table(
        ["Company", "Metric", "Pearson r", "p-value", "Strength"],
        [
            ["PVH Corp", "DI vs Gross Margin", "-0.1713", "0.7456", "Weak negative"],
            ["PVH Corp", "DI vs Revenue", "+0.4548", "0.3649", "Moderate positive"],
            ["Ralph Lauren", "DI vs Gross Margin", "-0.6735", "0.1425", "Moderate negative"],
            ["Ralph Lauren", "DI vs Revenue", "-0.1661", "0.7532", "Weak negative"],
        ],
        [35, 35, 30, 30, 60]
    )
    pdf.body_text(
        "PVH's Discount Intensity peaked at 100 in FY2020 and remained elevated (39-69) "
        "since. RL's peaked at 96 but declined to 24 by FY2024 -- its lowest level. "
        "The trajectory, more than the correlation, tells the story: RL is exiting the "
        "discount cycle while PVH remains trapped."
    )
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(0, 5, safe(
        "Analyst Caveat: Correlation does not equal causation. n=6 limits "
        "statistical power. These findings should be supplemented with "
        "channel-level sell-through data."
    ))
    pdf.ln(3)

    # ---- SECTION 5 ----
    pdf.add_page()
    pdf.section_title("5. Location Intelligence")
    pdf.add_chart(os.path.join(DATA_DIR, "store_tier_distribution.png"), "Store Portfolio by Location Tier")
    pdf.add_chart(os.path.join(DATA_DIR, "median_hhi_comparison.png"), "Average ZIP Code Metrics")
    pdf.add_table(
        ["Metric", "Ralph Lauren", "PVH Corp"],
        [
            ["Tier 1 Premium (>$100K)", "44%", "28%"],
            ["Tier 2 Mid-Market", "24%", "12%"],
            ["Tier 3 Mass/Outlet", "32%", "60%"],
            ["Avg Median HHI", "$117,862", "$100,154"],
            ["Avg Home Value", "$862,748", "$654,300"],
        ],
        [60, 65, 65]
    )
    pdf.body_text(
        "44% of RL stores are in Tier 1 Premium ZIPs vs 28% for PVH. PVH has 60% of "
        "stores in Tier 3/Outlet -- nearly double RL's 32%. RL's average store-ZIP "
        "median HHI is $117,862 vs PVH's $100,154."
    )

    # ---- SECTION 6 ----
    pdf.add_page()
    pdf.section_title("6. Risk Factors")
    pdf.sub_title("Bull Case for PVH (Risks to HOLD/SELL)")
    pdf.add_table(
        ["Risk", "Likelihood", "Impact"],
        [
            ["PVH+ Plan accelerated execution", "Moderate", "High"],
            ["Calvin Klein creative reset", "Low-Mod", "High"],
            ["International DTC outperformance", "Moderate", "Medium"],
        ],
        [100, 45, 45]
    )
    pdf.sub_title("Bear Case for RL (Risks to BUY)")
    pdf.add_table(
        ["Risk", "Likelihood", "Impact"],
        [
            ["Luxury consumer slowdown", "Moderate", "High"],
            ["DTC saturation at 61%+", "Low-Mod", "Medium"],
            ["Founder transition risk", "Low (near)", "High (long)"],
        ],
        [100, 45, 45]
    )

    # ---- SECTION 7 ----
    pdf.add_page()
    pdf.section_title("7. Investment Recommendation")
    pdf.add_table(
        ["Company", "Rating", "Basis"],
        [
            ["Ralph Lauren (RL)", "BUY", "Margin expansion, DTC moat, premium positioning"],
            ["PVH Corp (PVH)", "HOLD/SELL", "Discount cycle, outlet dependency"],
        ],
        [45, 30, 115]
    )
    pdf.sub_title("RL Price Target Rationale")
    pdf.body_text(
        "Our BUY thesis is predicated on continued gross margin expansion: DTC mix "
        "approaching 65% by FY2026, ongoing wholesale reduction, and pricing power in "
        "Tier 1 locations. We model gross margins of 67-68% by FY2026 and operating "
        "margins expanding to 14-15%."
    )
    pdf.sub_title("PVH Downside Rationale")
    pdf.body_text(
        "With 60% of stores in outlet locations and 51% of revenue from wholesale, PVH "
        "lacks channel control to break its discount dependency. Until gross margins "
        "exceed 58% and DTC passes 55%, we see limited catalyst for re-rating."
    )
    pdf.sub_title("Conviction Statement")
    pdf.body_text(
        "Ralph Lauren has built a widening competitive moat through disciplined channel "
        "management, premium location strategy, and systematic reduction of promotional "
        "activity. PVH Corp has the potential through PVH+ but remains years from "
        "structural parity. For premium apparel exposure with durable margin expansion, "
        "RL offers the highest-conviction opportunity."
    )

    pdf_path = os.path.join(OUT_DIR, "RL_vs_PVH_Equity_Research_Report.pdf")
    pdf.output(pdf_path)
    size = os.path.getsize(pdf_path)
    print(f"  Saved PDF: {pdf_path} ({size:,} bytes)")
    return pdf_path


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    path = build_pdf()
    print(f"\n  PDF generation complete: {path}")
