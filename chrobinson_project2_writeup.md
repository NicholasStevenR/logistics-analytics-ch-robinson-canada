# CUSMA Rules of Origin Audit: HS Classification & MFN vs. Preferential Duty Analysis | Logistics Analytics Portfolio

**Employer:** C.H. Robinson Canada | **Location:** Toronto, ON
**Role:** Freight Forwarder / Import-Export Coordinator
**Candidate:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111

---

## Project Overview

This project builds a CUSMA (Canada-United States-Mexico Agreement) rules of origin utilization audit for C.H. Robinson Canada's import client portfolio, ranking the top 10 HS commodity chapters by annual import volume and comparing MFN (Most-Favoured-Nation) duty rates against CUSMA preferential rates to quantify duty optimization opportunities. As a freight forwarder with customs brokerage capabilities, C.H. Robinson Canada's forwarding coordinators advise clients on FTA preference eligibility and coordinate with licensed customs brokers to ensure CUSMA origin certifications are properly prepared and filed with CBSA B3 import entries. Identifying which HS chapters carry the largest MFN-to-CUSMA duty rate gaps — and where rules of origin complexity limits FTA utilization — is essential to C.H. Robinson Canada's client advisory services. This project applies CIFFA curriculum knowledge in HS tariff classification, CUSMA rules of origin, and CBSA preferential tariff claiming procedures to a practical duty rate optimization framework.

## Trade Operations Context

CUSMA (the Canada-United States-Mexico Agreement, which replaced NAFTA on July 1, 2020) provides preferential tariff rates for goods originating in Canada, the United States, or Mexico under the agreement's rules of origin. Under CUSMA, tariff preference is available for goods that either wholly originate in the CUSMA region or satisfy a specified rules of origin test — typically either a Tariff Classification Change (TCC) rule, a Regional Value Content (RVC) threshold, or a specific process requirement, depending on the HS chapter and product type. For most industrial goods (Chapters 84-87), CUSMA applies a TCC rule — requiring that the finished good undergoes a sufficient tariff classification change within the CUSMA region from any non-originating inputs — effectively zero-rating duties for manufactured goods produced in the US or Mexico. For textile and apparel goods (Chapters 61-63), CUSMA applies a yarn-forward or fiber-forward production requirement — meaning all yarn must be spun and all fabric must be woven within the CUSMA region — a more restrictive test that limits CUSMA eligibility for apparel manufactured from imported Asian fabrics even when the cut-and-sew operation occurs in North America. To claim CUSMA preference on a CBSA B3 import entry, importers or their customs brokers must have a valid CUSMA origin certification — a written or electronic certification by the exporter, producer, or importer attesting that the goods meet the applicable rules of origin. Under CUSMA, the origin certification can be self-certified by any party with knowledge of origin, unlike the legacy NAFTA Certificate of Origin which required exporter completion only.

## Analytics Methodology

### Chart 1: Top 10 HS Chapters by Annual Import Volume

- **Metric:** Annual shipment count by HS chapter for C.H. Robinson Canada's import portfolio, ranked to identify the highest-volume chapters and their duty rate optimization priority
- **Data Source:** Simulated annual portfolio covering 10 HS chapters (310–2,240 shipments/year)
- **Key Features:** Horizontal bar chart (RED highlights for top-2 chapters; TEAL for remaining); shipment count labels
- **Key Finding:** HS Chapter 84 (Machinery: 2,240 shipments/year) and Chapter 85 (Electronics: 1,870 shipments/year) are the portfolio's highest-volume chapters — consistent with Canada's significant imports of US-manufactured industrial machinery and consumer electronics through C.H. Robinson Canada's brokerage programs. Chapter 87 (Vehicles: 980 shipments/year) reflects automotive parts trade flowing between US assembly plants and Canadian manufacturing facilities. All three high-volume chapters — 84, 85, and 87 — achieve full CUSMA zero-duty rates for originating US/Mexican goods, making CUSMA origin certification the standard documentation expectation rather than an optimization opportunity. The duty optimization focus shifts to Chapters 63 (Textiles) and 94 (Furniture) where CUSMA rates remain above zero for non-qualifying goods.

### Chart 2: MFN vs. CUSMA Preferential Duty Rates by HS Chapter

- **Metric:** MFN duty rate (%) vs. CUSMA preferential rate (%) for the top 8 HS chapters by volume, showing the duty reduction available through CUSMA preference claims
- **Key Finding:** The most significant duty rate gap is in Chapter 63 (Textiles): 14.0% MFN reduced to 3.5% under CUSMA for textile articles meeting the yarn-forward rule of origin. This 10.5 percentage point reduction is operationally complex to capture because CUSMA's yarn-forward rule requires that all yarn spinning and any fabric production occurs within the CUSMA region — limiting eligibility for textile articles where US manufacturers source yarn or fabric from Asian suppliers. Chapter 94 (Furniture: 7.0% MFN, 0.0% CUSMA) presents the most straightforward optimization opportunity — US-manufactured furniture typically meets CUSMA's tariff classification change rule without complex origin tracing, and US furniture manufacturers are generally familiar with CUSMA certification requirements. Chapters 72, 76, and 30 all achieve zero CUSMA rates for originating goods, and Chapter 87 zero-rates all CUSMA-originating vehicles and vehicle parts.

## CIFFA Knowledge Demonstrated

This project demonstrates CIFFA curriculum knowledge in HS tariff classification and FTA rules of origin. The HS chapter volume analysis reflects understanding of Canada's customs tariff structure and how goods are classified under the Harmonized System — specifically the organization of goods under Sections XVI (machinery, Chapters 84-85), Section XVII (vehicles, Chapter 87), and Section XI (textiles and apparel, Chapters 50-63). The CUSMA duty rate analysis demonstrates knowledge of the CUSMA rules of origin framework — specifically the distinction between TCC rules (applicable to most industrial goods), RVC thresholds (applicable to vehicles and certain other goods), and production process tests (yarn-forward/fiber-forward for textiles) that determine CUSMA preference eligibility. The textile yarn-forward annotation demonstrates CIFFA's FTA curriculum knowledge covering the most restrictive and operationally challenging rules of origin test in the CUSMA agreement — relevant to any forwarding coordinator advising clients in the Canadian textile import industry.

## Operational Implications

For C.H. Robinson Canada's forwarding and customs advisory team, the Chapter 63 textile yarn-forward rule generates a concrete client advisory deliverable: for all US-origin textile import clients, C.H. Robinson should conduct a supplier origin interview confirming whether the specific US manufacturer sources yarn from US, Canadian, or Mexican spinners — verifying that the yarn-forward requirement is satisfied before issuing CUSMA preference claims on CBSA B3 entries. Incorrect CUSMA preference claims expose importers to CBSA post-audit duty reassessment and potential penalties under the Administrative Monetary Penalty System. The Chapter 94 furniture duty optimization (7.0% MFN to 0.0% CUSMA) represents a straightforward revenue-protection opportunity — ensuring all US-origin furniture clients are enrolled in C.H. Robinson Canada's CUSMA origin certification program, saving up to 7.0% duty on furniture imports.

## Technical Implementation

- **Language:** Python 3.x (NumPy, matplotlib)
- **Analytics Engine:** HS chapter volume ranking and MFN vs. CUSMA duty rate comparison pipeline with textile yarn-forward annotation
- **Visualization:** Dual-chart layout (11.5"x4"), RED/TEAL horizontal bar volume and NAVY/TEAL grouped bar duty rates, professional brand colour scheme
- **Output:** PNG charts embedded in ATS-clean PDF cover letter via Pillow aspect-ratio preservation

## Relevance to C.H. Robinson Canada

C.H. Robinson Canada's freight brokerage and customs advisory services require forwarding coordinators who can identify CUSMA duty optimization opportunities for import clients and coordinate CBSA origin certification documentation. This project's HS chapter classification analysis and CUSMA duty rate gap quantification demonstrates the trade compliance expertise and analytical discipline that would directly support C.H. Robinson Canada's Toronto customs and forwarding advisory operations.
