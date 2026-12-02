# EPSO AD5 2026 Dashboard in Power BI — Build Guide

## Project overview

The dashboard analyses who applied to the 2026 EPSO AD5 Graduates competition (`EPSO/AD/427/26`) and who then showed up for the tests.

- **174,727 applicants** in the final EPSO count. **Italy alone: 79,343 (45.4%)**.
- **75,274 test takers** in Part 1 (reasoning tests, 9–13 November 2026), i.e. **43.2%** of applicants.

Raw headcounts are normalised by population and by the estimated number of young graduates. They are then compared with possible drivers:

- youth and graduate unemployment before the call;
- the **net** pay of a young graduate in each country under **2026 tax rules**;
- price levels and the change in real wages (purchasing power);
- the EU AD5 net salary, compared with the local net salary in both nominal and real (price-adjusted) terms.

### Preview

![Applicants page](images/applicants.png)
*Figure 1 – "Applicants" page: KPI cards, applicants per 1,000 graduates by country with the EU27 average, X/Y scatter chart with correlations, and country table.*

![Who showed up page](images/who-showed-up.png)
*Figure 2 – "Who showed up" page: participation in the Part 1 tests (9–13 November 2026) by test language, with test takers and no-shows.*

---

## 1. Contents of the download

```
EPSO_Dashboard/
├── README.md                ← this file
├── EPSO_PowerQuery.m        ← Power Query code: one block per table (Step 2)
├── EPSO_DAX.dax             ← selector tables + all measures (Step 4)
├── data/                    ← 9 CSV files (UTF-8, comma-separated, dot as decimal separator)
├── images/                  ← screenshots of the dashboard
└── scripts/                 ← Python used to build the CSVs (inputs, tax model, validation)
```

| File | Rows | Content | Key |
|---|---|---|---|
| `Dim_Country.csv` | 27 | Country name, ISO3, region, 2026 currency, euro area, main test language | `CountryCode` |
| `Fact_EPSO.csv` | 27 | Final applicants by Member State | `CountryCode` |
| `Fact_TestLanguage.csv` | 24 | Applicants and test takers **by language chosen for the test** | `TestLanguage` |
| `Fact_Population.csv` | 27 | Population 1 Jan 2025 (total, 25–29, 30–34), tertiary share 25–34, estimated graduates 25–34 | `CountryCode` |
| `Fact_Unemployment.csv` | 27 | 2025 annual unemployment: age 15–24, and tertiary graduates aged 25–39 | `CountryCode` |
| `Fact_Prices.csv` | 27 | Price level index, HICP, wage index; real wage change 2010–25 and 2019–25 | `CountryCode` |
| `Fact_Salaries.csv` | 27 | Graduate gross and net pay 2026 (low / central / high), net in PPS, EPSO net, EPSO-to-local ratios | `CountryCode` |
| `Param_Tax_2026.csv` | 27 | Summary of the 2026 tax rules, verification status, source link, check against Eurostat | `CountryCode` |
| `Param_EPSO.csv` | 7 | EPSO salary parameters and totals | — |

`CountryCode` uses Eurostat codes (Greece = `EL`).

---

## 2. Sources (primary, with links)

All Eurostat figures come from the Eurostat dissemination API (retrieved 27 Nov 2026). The "Data browser" link opens the same dataset in the browser for checking.

| Data | Period | Source | Link |
|---|---|---|---|
| Final applicants by Member State | closed 10 Mar 2026 | EPSO news "AD5 Graduates – Final number of candidates" (published 08/05/2026, updated 25/06/2026) | https://selection.eu-careers.europa.eu/en/news/ad5-graduates-final-number-candidates/19906 |
| Test takers by test language | 9–13 Nov 2026 | EPSO news "over 75,000 candidates took part in the first testing phase" (published 18/11/2026) | https://selection.eu-careers.europa.eu/en/news/ad5-graduates-over-75000-candidates-took-part-first-testing-phase/20946 |
| EPSO AD5 basic and net salary | grid from 1 Jul 2025 | EU Careers, salary levels and examples | https://eu-careers.europa.eu/benefits-and-pay/salary-and-allowances/salary-levels-and-progression_en |
| Population by age group | 1 Jan 2025 | Eurostat `demo_pjangroup` | https://ec.europa.eu/eurostat/databrowser/view/demo_pjangroup/default/table?lang=en |
| Tertiary attainment, age 25–34 | 2025 | Eurostat `edat_lfse_03` | https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_03/default/table?lang=en |
| Youth unemployment 15–24 (annual) | 2025 | Eurostat `une_rt_a` | https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table?lang=en |
| Unemployment of tertiary graduates 25–39 | 2025 | Eurostat `lfsa_urgaed` | https://ec.europa.eu/eurostat/databrowser/view/lfsa_urgaed/default/table?lang=en |
| Price level index (actual individual consumption) | 2024 (latest) | Eurostat `prc_ppp_ind` | https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind/default/table?lang=en |
| HICP, annual average index | 2010, 2019, 2025 | Eurostat `prc_hicp_aind` (now continued as `prc_hicp_ainr`) | https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table?lang=en |
| Labour cost index – wages and salaries | 2010–2025, 2026-Q2 | Eurostat `lc_lci_r2_a`, `lc_lci_r2_q` | https://ec.europa.eu/eurostat/databrowser/view/lc_lci_r2_a/default/table?lang=en |
| Earnings by education level | 2022 (SES) | Eurostat `earn_ses22_30` | https://ec.europa.eu/eurostat/databrowser/view/earn_ses22_30/default/table?lang=en |
| Earnings by age | 2022 (SES) | Eurostat `earn_ses22_27` | https://ec.europa.eu/eurostat/databrowser/view/earn_ses22_27/default/table?lang=en |
| Net earnings, single without children (validation and FX) | 2025 | Eurostat `earn_nt_net` | https://ec.europa.eu/eurostat/databrowser/view/earn_nt_net/default/table?lang=en |
| Exchange rates | 2022 | Eurostat `ert_bil_eur_a` | https://ec.europa.eu/eurostat/databrowser/view/ert_bil_eur_a/default/table?lang=en |
| 2026 tax rules, by country | 2026 | See `SourceURL` column in `Param_Tax_2026.csv` | — |


---

## 3. Method notes

**Graduates aged 25–34 (estimate).** Population aged 25–34 × the share of 25–34-year-olds with a tertiary degree. 

**Unemployment before the call.** Applications closed on 10 March 2026. The latest full year before that is the **2025 annual average**. Two measures are included:

- `YouthUnemp15_24`: the headline youth rate.
- `GradUnemp25_39`: tertiary graduates aged 25–39, which is closer to the AD5 applicant profile. Flags: `d` = definition differs (ES, FR); `u` = low reliability (SI).

**Gross salary of a young graduate in 2026 (estimate).** No harmonised "starting graduate salary" exists across the EU. The estimate is a range built from the 2022 Structure of Earnings Survey (firms with 10+ employees, excluding public administration):

- *Low* = mean earnings of employees under 30 (all education levels).
- *High* = mean earnings of tertiary-educated employees × (under-30 earnings ÷ all-age earnings).
- *Central* (`GradGross2026`) = the average of Low and High.

The values are then:

1. converted to national currency at 2022 exchange rates;
2. uprated with the wage index (2025 ÷ 2022) and the latest annual wage growth (2026-Q2 on 2025-Q2);
3. converted to EUR at 2025 average rates.

Malta has no tertiary figure; the EU tertiary premium is applied instead.

**Net salary under 2026 tax rules.** Each country is modelled for the same case:

- resident employee, single, no children;
- standard deductions only;
- no church tax, no optional pension.

The model includes income tax (national and local) and the employee's compulsory social contributions. The rules and their sources are in `Param_Tax_2026.csv`, and the code is in `scripts/tax2026.py`.

- **Check against Eurostat.** Each model was run on the 2025 average wage (at 67% and 100%) and compared with Eurostat's official 2025 tax-benefit results (`earn_nt_net`). Most countries fall within ±1 percentage point of gross pay. The larger gaps have these causes:
  - **EE (−5/−6 pp):** genuine 2026 reform. The "tax hump" was abolished and a €700/month exemption now applies to everyone.
  - **CY (−1/−2 pp):** genuine 2026 reform. The tax-free threshold rose to €22,000.
  - **FI (−1.5 pp):** genuine 2026 income tax cuts.
  - **NL (−6/−7 pp):** the model follows the official 2026 rates and credits. Eurostat's figure is higher, probably because of how it treats Dutch contributions; the cause has not been fully identified.
  - **PT (+2/+4 pp):** the model may slightly overstate tax at low-to-middle incomes. The minimum-subsistence abatement is not modelled.
- **Not applied: youth tax regimes**, so that all countries are compared like for like. These are PT *IRS Jovem*, PL under-26 relief, HU under-25 exemption, EL under-30 rates and HR under-30 reductions; they are listed in `YouthRegimeNotApplied`. In these countries, a recent graduate's real net pay can be noticeably higher.
- **Ireland:** includes the €1,000 rent tax credit (it assumes the graduate rents).

**Purchasing power.**

- `GradNet2026_PPS` = net pay ÷ price level index × 100. This is net pay at EU-average prices.
- `RealWageChange…` = change in the wage index deflated by the HICP. Italy is at **−4.7% (2019–2025)** and **−7.0% (2010–2025)**, among the worst in the EU together with Greece over 2010–2025.

**EPSO vs local pay.**

- EPSO net for a single AD5 official is €5,734/month with the expatriation allowance, or €4,749 without it (Belgian nationals posted in Brussels). This is official EU Careers data; the 1 July 2026 adjustment has not yet been adopted.
- `EPSOToLocalNet_Nominal` = EPSO net ÷ local graduate net.
- `EPSOToLocalNet_Real` compares the two after adjusting each for its own price level. EPSO pay is spent at Belgian prices; local pay is spent at local prices.

**Test takers.** EPSO publishes participation **by language chosen for the test, not by nationality**. For example, 67,476 applicants chose Italian, fewer than the 79,343 Italian nationals, because many Italians chose English or French. The language table is therefore kept separate from the country tables. Its total (174,382) also differs slightly from the nationality total (174,727).

---

## 4. Limitations

- With only 27 countries and several variables tested, a correlation is a clue, not proof. Results also describe countries, not individual candidates' motives.
- The graduate salary is an estimate built on 2022 survey data that has been uprated. The low–high range is kept in the data so the uncertainty stays visible.
- The tax models are simplified. Only some parameters were verified one by one against a 2026 source (see the `Verified` column). The rest are checked only through the Eurostat comparison.
- The price level index is for 2024 (the latest published). Population is at 1 Jan 2025 (2026 not yet released).

---

## 5. Build steps

### Step 1 — Prepare the folder and the Power BI file

1. Unzip the download and copy the `data` folder to **`C:\EPSO\data\`**. The path must end with a backslash when you type it in step 5.
2. Open **Power BI Desktop** and create a blank report.
3. Set the import locale, so that numbers like `0.7528` are read correctly:
   **File → Opzioni e impostazioni → Opzioni → FILE CORRENTE → Impostazioni internazionali → Impostazioni locali per l'importazione = "Inglese (Stati Uniti)"** → OK.
   *Why:* the CSVs use a dot as the decimal separator. With the Italian locale, `0.7528` would become `7528`.
4. Save the empty report as **`C:\EPSO\EPSO_Dashboard.pbix`** (**File → Salva con nome**).
5. Create the folder parameter:
   **Home → Trasforma dati** (Power Query opens) → **Home → Gestisci parametri → Nuovo parametro**
   - Nome: `DataFolder`
   - Tipo: **Testo**
   - Valori consigliati: **Qualsiasi valore**
   - Valore corrente: `C:\EPSO\data\`
   → OK.
6. **Home → Chiudi e applica**, then save (Ctrl+S).

✅ **Check:** in Power Query (**Trasforma dati**), the **Query** pane on the left shows `DataFolder` with the value `C:\EPSO\data\`.

### Step 2 — Load the 9 CSV files (Power Query)

The code is in **`EPSO_PowerQuery.m`**. It has one block per table, and each block starts with `let` and ends with `Typed`. Every block reads `DataFolder & "<file>.csv"`, turns empty cells into nulls, and applies column types with the **en-US** culture, so the decimals are correct whatever the Windows language.

1. **Turn off automatic relationships.** We will create the relationships ourselves in Step 3. Power BI would otherwise link the Fact tables to each other.
   **File → Opzioni e impostazioni → Opzioni → FILE CORRENTE → Caricamento dati → Relazioni** → untick **"Rileva automaticamente nuove relazioni dopo il caricamento dei dati"** → OK.
2. **Home → Trasforma dati** (Power Query opens).
3. For **each** of the 9 blocks, in this order:

   | # | Query name | Rows |
   |---|---|---|
   | 1 | `Dim_Country` | 27 |
   | 2 | `Fact_EPSO` | 27 |
   | 3 | `Fact_TestLanguage` | 24 |
   | 4 | `Fact_Population` | 27 |
   | 5 | `Fact_Unemployment` | 27 |
   | 6 | `Fact_Prices` | 27 |
   | 7 | `Fact_Salaries` | 27 |
   | 8 | `Param_Tax_2026` | 27 |
   | 9 | `Param_EPSO` | 7 |

   a. **Home → Nuova origine → Query vuota**.
   b. **Home → Editor avanzato** → delete the existing text → paste the block (from `let` to the final `Typed`) → **Fine**.
   c. In the **Query** pane, right-click the new query (`Query1`, …) → **Rinomina** → type the exact name from the table.
4. If Power BI asks about data privacy (**"Informazioni necessarie sulla privacy dei dati"**), set the `C:\EPSO\data` folder to **Organizzativo**.
5. Check for errors: **Visualizza → Qualità colonna**. Every column should show **Errori 0%**. Empty cells are expected only in `Fact_Prices` (Malta 2010), `GradUnempFlag`, `Note` and `YouthRegimeNotApplied`.
6. **Home → Chiudi e applica**, then save.

✅ **Check:** the **Dati** pane on the right lists 9 tables. In **Visualizzazione tabella** (left bar), the row counts match the table above. `Fact_Salaries[NetToGross]` for IT shows **0.7528**, not 7528.

### Step 3 — Data model

Star schema: `Dim_Country` filters the six country tables. `Fact_TestLanguage` and `Param_EPSO` stay **disconnected**, because test languages are not nationalities.

```
                    ┌── Fact_EPSO
                    ├── Fact_Population
Dim_Country (1) ────┼── Fact_Unemployment      (*)   many-to-one, single direction
   CountryCode      ├── Fact_Prices
                    ├── Fact_Salaries
                    └── Param_Tax_2026

Fact_TestLanguage   (no relationship)
Param_EPSO          (no relationship)
```

1. Open **Visualizzazione modello** (third icon in the left bar). If any relationship lines already exist: **Home → Gestisci relazioni**, select each one → **Elimina**.
2. **Home → Gestisci relazioni → Nuova relazione** (or **+ Nuova…**). For each of the six tables:
   - First table: the Fact table (e.g. `Fact_EPSO`), column `CountryCode`.
   - Second table: `Dim_Country`, column `CountryCode`.
   - **Cardinalità: Molti a uno (\*:1)**. Power BI will propose *Uno a uno (1:1)* because every table has one row per country. Change it: with 1:1 the filter goes both ways and the model becomes ambiguous.
   - **Direzione filtro incrociato: Singola**.
   - **Rendi attiva questa relazione**: ticked → OK.

   Repeat for `Fact_Population`, `Fact_Unemployment`, `Fact_Prices`, `Fact_Salaries`, `Param_Tax_2026`.
3. **Hide the duplicate keys.** In each of the six Fact/Param tables, right-click `CountryCode` → **Nascondi nella visualizzazione report**. Visuals will then always use `Dim_Country`.
4. **Geographic category** (for a map later): **Visualizzazione tabella** → `Dim_Country` → select `CountryName` → **Strumenti colonna → Categoria dati → Paese/area geografica**.
5. **Measures table** (a calculated table that will only hold measures):
   - *Once only:* **File → Opzioni e impostazioni → Opzioni → GLOBALE → Impostazioni internazionali → Separatori DAX → "Usa separatori DAX standard"** → OK. All DAX in this guide uses commas, and with local separators Power BI would expect semicolons.
   - Go to **Visualizzazione report** (first icon in the left bar).
   - Ribbon tab **Modellazione** → group **Calcoli** → **Nuova tabella**.
   - The formula bar opens above the canvas showing `Tabella = `. Select all of it, replace it with the line below, then press **Invio** (or click the ✓ to the left of the bar):
     ```DAX
     _Measures = ROW ( "Placeholder", BLANK () )
     ```
   - The **Dati** pane (right) now shows `_Measures` with one column, `Placeholder`.
6. **First test measure:**
   - In the **Dati** pane, right-click `_Measures` (or click its **…**) → **Nuova misura**.
   - The formula bar shows `Misura = `. Replace it with the line below and press **Invio**:
     ```DAX
     Applicants = SUM ( Fact_EPSO[Applicants] )
     ```
   - `Applicants` appears under `_Measures` with a calculator icon. With it selected, the ribbon shows the **Strumenti misura** tab → group **Formattazione**: **Formato = Numero intero**, and click the **,** button (thousands separator).
   - If the measure lands in another table: **Strumenti misura → Tabella principale → _Measures**.
7. Save.

✅ **Check:**
- **Visualizzazione modello** shows six lines from `Dim_Country`, each with **1** on the `Dim_Country` side, **\*** on the other side and a **single arrow** pointing to the Fact table.
- In **Visualizzazione report**, add a **Tabella** visual with `Dim_Country[CountryName]` and `_Measures[Applicants]`. Italy = **79,343**, total = **174,727**. A total of 174,727 repeated on every row means a relationship is missing.
- Delete the test visual afterwards.

### Step 4 — DAX: selector tables and measures

Everything is in **`EPSO_DAX.dax`**.
- **Part A** holds two small tables that feed the X/Y slicers.
- **Part B** holds 38 measures, pasted in one go through the DAX query view.

**A. Selector tables `Sel_Y` and `Sel_X`**

1. **Visualizzazione report → Modellazione → Calcoli → Nuova tabella** (the bar must show `Tabella =`). Replace the text with the **Part A1** block (`Sel_Y = DATATABLE(…)`) → **Invio**.
2. Repeat with the **Part A2** block (`Sel_X = …`).
3. Sort the labels by ID, so the slicers keep this order:
   - **Visualizzazione tabella** → `Sel_Y` → click the `Label` column header → **Strumenti colonna → Ordina per colonna → ID**.
   - Do the same for `Sel_X`.
4. In **Visualizzazione modello**, check that `Sel_X` and `Sel_Y` have **no** relationship lines. They must stay disconnected.

**B. All measures at once (DAX query view)**

1. Left bar → **Visualizzazione query DAX** (the fourth icon, with "DAX" on it).
2. Paste **Part B**, from the line `DEFINE` to the end of the file.
3. Click **Esegui** (top). Two result tables appear at the bottom (switch between them with the **Risultato** selector). Checks with the default selectors:
   - Italy: **40.9** applicants per 1,000 graduates, **134.6** per 100k inhabitants.
   - EU rate per 1,000 graduates: **7.3**.
   - Correlation XY **0.39**, excl. Italy **0.45**, rank correlation **0.47**, countries **27**.
   - Participation (all languages) **43.2%**, excluding Italian **47.3%**.
4. Above the `DEFINE` line, click the grey link **"Aggiorna modello: aggiungi 38 nuove misure"** (or similar wording). The measures are then saved in the `_Measures` table.
5. Check the **Dati** pane: `_Measures` now lists the new measures (calculator icon).

*Fallback if your version has no DAX query view:* create the measures one by one with **Nuova misura**. Each line `MEASURE '_Measures'[Name] = expression` becomes `Name = expression`.

**C. Formats** (**Visualizzazione modello** → **Dati** pane → expand `_Measures` → Ctrl+click several measures → **Proprietà** pane → **Formattazione → Formato**)

| Format | Measures |
|---|---|
| **Numero intero**, thousands separator | Population, Graduates 25-34, Grad Gross 2026, Grad Net 2026, Grad Net 2026 Low, Grad Net 2026 High, Grad Net 2026 PPS, EPSO Net Annual, Test Applicants, Test Takers, No-shows, Countries in Correlation |
| **Numero decimale**, 1 decimal | Applicants per 100k, Applicants per 1000 Graduates, EU Rate per 100k, EU Rate per 1000 Graduates, Selected Y Value, EU Selected Y, Youth Unemployment, Graduate Unemployment, Real Wage Change 2019-2025, Real Wage Change 2010-2025, Price Level Index, Participation Gap pp |
| **Numero decimale**, 2 decimals | EPSO to Local Nominal, EPSO to Local Real, Selected X Value, Y vs EU Average, Correlation XY, Correlation XY excl Italy, Rank Correlation XY |
| **Percentuale**, 1 decimal | Share of Applicants, Net to Gross, Participation Rate, Participation Rate All, Participation Rate excl Italian |

**D. Tidy up:** in the **Dati** pane, right-click `_Measures[Placeholder]` → **Nascondi**. Once the table contains only visible measures, Power BI shows `_Measures` at the top, with the calculator icon (sometimes only after saving and reopening). Save.

**What the measures do**

- **Rates:** applicants ÷ population × 100,000 and ÷ graduates 25–34 × 1,000. The EU rates ignore the country filter and feed the reference line.
- **Selectors:** `Selected Y Value` / `Selected X Value` return the indicator chosen in the `Sel_Y` / `Sel_X` slicers. Defaults: per 1,000 graduates, youth unemployment.
- **Correlations:** these are computed across the countries left after the slicers (e.g. the Region slicer).
  - `Correlation XY` is Pearson.
  - `Correlation XY excl Italy` is the same without the outlier.
  - `Rank Correlation XY` is Spearman, computed on ranks and so less sensitive to Italy.
  - With 27 countries, |r| below about 0.38 is compatible with chance (no evidence of a systematic link), even though the 27 are the whole EU. The 27 are not a sample, but the question "does unemployment drive applications?" concerns a process that repeats every year. A permutation test on the default pair (youth unemployment × applicants per 1,000 graduates) gives p ≈ 0.04 for Pearson (0.39) and p ≈ 0.01 for Spearman (0.47). With 8 X variables tested, treat single results with caution.
- **Participation:** uses `Fact_TestLanguage` (by test language, not nationality).

### Step 5 — Report page: layout, slicers and KPI cards

The page is built on a 1280 × 720 canvas, and every visual gets an exact size and position.

**Where the size and position settings are** (this is not a ribbon tab: it is in the **Visualizzazioni** pane on the right):
1. Click the visual once on the canvas. It is selected when a border with handles appears.
2. **Visualizzazioni** pane (right side). If it is hidden: ribbon tab **Visualizza → Mostra riquadri → Visualizzazioni**.
3. At the top of the pane there are three icons: **Compila oggetto visivo** (fields), **Formato oggetto visivo** (paintbrush), **Analisi** (magnifier). Click the **paintbrush**.
4. Under the paintbrush there are two sub-tabs: **Oggetto visivo** and **Generale**. Click **Generale**.
5. Expand **Proprietà** → **Dimensioni** (Altezza, Larghezza) and **Posizione** (Orizzontale, Verticale). Type the values and press Invio.
   Tip: the search box at the top of the pane (**Cerca**) finds settings by name, e.g. type `Posizione`.

The other format settings used below (slicer style, callout value, etc.) are under the same paintbrush, in the **Oggetto visivo** sub-tab.

```
 y=10   ┌ Title ─────────────────────────────────────────────────────────────┐
 y=60   [ Region ▼ ]      [ Y: denominator ▼ ]          [ X: explanatory variable ▼ ]
 y=120  [Applicants][Test takers][Participation][per 1,000 grad][per 100k][Italy share]
 y=220  ┌ Bar chart (Step 6) ───────────┐  ┌ Scatter chart + correlations (Step 6) ┐
 y=510  ┌ Country table (Step 7) ──────────────────────────────────────────────────┐
```

**A. Page**

1. **Visualizzazione report**. Click an empty area of the canvas → **Visualizzazioni → Formato pagina** (paintbrush) → **Impostazioni area di disegno → Tipo = 16:9** (1280 × 720).
2. Double-click the page tab at the bottom (`Pagina 1`) → rename it to **`Applicants`**.
3. Title: **Inserisci → Casella di testo**, type `EPSO AD5 Graduates 2026 — who applied, and why?` (size 20, bold). Position: Orizzontale 20, Verticale 10, Larghezza 1240, Altezza 45.

**B. Three slicers.** For each one: click an empty area → **Visualizzazioni → Filtro dei dati** (slicer icon) → drag the field into **Campo**.

| # | Field | Settings (Formato oggetto visivo → Oggetto visivo → Impostazioni filtro dei dati) | Position (H, V, W, A) |
|---|---|---|---|
| 1 | `Dim_Country[Region]` | Opzioni → Stile **Elenco a discesa**; Selezione → **Selezione singola off**, **Mostra opzione "Seleziona tutto" on** | 20, 60, 300, 50 |
| 2 | `Sel_Y[Label]` | Stile **Elenco a discesa**; Selezione → **Selezione singola on** → select *Applicants per 1,000 graduates (25-34)* | 340, 60, 440, 50 |
| 3 | `Sel_X[Label]` | Stile **Elenco a discesa**; Selezione → **Selezione singola on** → select *Youth unemployment 15-24, 2025 (%)* | 800, 60, 460, 50 |

Rename the slicer headers (**Oggetto visivo → Intestazione filtro dei dati → Testo**): `Region`, `Y – denominator`, `X – explanatory variable`.

**C. Six KPI cards.** Build the first, then copy it (Ctrl+C / Ctrl+V) and swap the field.

1. Click an empty area → **Visualizzazioni → Scheda** → drag `_Measures[Applicants]` into **Campi**.
2. Change the label: in the **Campi** well, right-click the measure → **Rinomina per questo oggetto visivo** → type the label from the table.
3. Size and position: Altezza 85, Larghezza 195, Verticale 120.
4. For each copy: remove the measure from **Campi**, drag in the next one, rename it, set **Orizzontale**.

| # | Measure | Label | Orizzontale |
|---|---|---|---|
| 1 | `Applicants` | Applicants | 20 |
| 2 | `Test Takers` | Test takers (Part 1) | 228 |
| 3 | `Participation Rate All` | Participation | 436 |
| 4 | `Applicants per 1000 Graduates` | Applicants per 1,000 graduates 25-34 | 644 |
| 5 | `Applicants per 100k` | Applicants per 100k inhabitants | 852 |
| 6 | `Share of Applicants` | Italy share of applicants | 1060 |

5. Card 6 only shows Italy: select it → **Filtri** pane → **Filtri per questo oggetto visivo** → drag `Dim_Country[CountryName]` → **Tipo di filtro: Filtro di base** → tick **Italy**.
6. Format all six together (Ctrl+click to select them): **Formato → Oggetto visivo → Valore callout** size 24, **Unità di visualizzazione: Nessuna**. Save.

✅ **Check** (Region = all): 174,727 · 75,274 · 43.2% · 7.3 · 38.0 · 45.4%.
With **Region = Southern**, Applicants = **110,862**, per 1,000 graduates = **17.4**, per 100k = **81.1**. *Test takers* and *Participation* do **not** change. This is correct: EPSO publishes those by test language, not by country.

### Step 6 — Bar chart, scatter chart and correlation cards

Reminder: **Visualizzazioni** pane (right) → top icons **Compila oggetto visivo** (fields) · **Formato oggetto visivo** (paintbrush; sub-tabs **Oggetto visivo** and **Generale**) · **Analisi** (magnifier).

**A. Bar chart: the selected rate by country**

1. Click an empty area of the canvas → **Visualizzazioni → Compila oggetto visivo** → icon **Grafico a barre raggruppate** (horizontal bars).
2. From the **Dati** pane, drag:
   - `Dim_Country[CountryName]` → **Asse Y**;
   - `_Measures[Selected Y Value]` → **Asse X**.
3. Sort: click the **…** (*Altre opzioni*) at the top right of the visual → **Ordina asse** → **Selected Y Value**. Then again **…** → **Ordina asse** → **Ordinamento decrescente**.
4. Size and position (**paintbrush → Generale → Proprietà**): Altezza 280, Larghezza 600, Orizzontale 20, Verticale 220.
5. Dynamic title: **paintbrush → Generale → Titolo** → next to **Testo**, click **fx** → **Formato per: Valore campo** → **Su quale campo deve essere basato?** `_Measures[Selected Y Label]` → OK.
6. Data labels: **paintbrush → Oggetto visivo → Etichette dati → On**.
7. EU reference line: **Analisi** (magnifier) → **Linea X costante** → **+ Aggiungi riga** → next to **Valore**, click **fx** → **Formato per: Valore campo** → `_Measures[EU Selected Y]` → OK. In the same line settings, set **Etichetta dati → On** and **Testo → EU27 average**.

✅ Default selectors: Italy **40.9** first, then Greece 22.3, Romania 15.6, Belgium 9.9, Finland 9.8. Last: Netherlands 2.0. The EU line sits at **7.3**. If you switch Y to *per 100k inhabitants*, the bars, title and line change together (line at 38.0).

**B. Scatter chart: X against Y**

1. Click an empty area → **Compila oggetto visivo** → icon **Grafico a dispersione**.
2. Drag:
   - `Dim_Country[CountryName]` → **Valori** (one point per country);
   - `_Measures[Selected X Value]` → **Asse X**;
   - `_Measures[Selected Y Value]` → **Asse Y**;
   - `Dim_Country[Region]` → **Legenda** (one color per region).
3. Size and position: Altezza 280, Larghezza 440, Orizzontale 640, Verticale 220.
4. Country names on the points: **paintbrush → Oggetto visivo → Etichette categoria → On**.
5. Trend line: **Analisi → Linea di tendenza → On**. Also turn **Combina serie → On**, so there is one line for all countries and not one per region.
6. Axis titles that follow the slicers: **paintbrush → Oggetto visivo → Asse X → Titolo → Testo** → **fx** → **Valore campo** → `_Measures[Selected X Label]`. Do the same for **Asse Y** with `_Measures[Selected Y Label]`. If your version has no **fx** next to the axis title, just type the text.
7. Chart title: **paintbrush → Generale → Titolo → Testo** → `Applications vs explanatory variable (one point = one country)`.

**C. Three correlation cards** (to the right of the scatter chart)

As in Step 5.C: **Scheda**, measure in **Campi**, then right-click → **Rinomina per questo oggetto visivo**. Size: Altezza 85, Larghezza 170, Orizzontale 1090.

| Measure | Label | Verticale |
|---|---|---|
| `Correlation XY` | Pearson r | 220 |
| `Correlation XY excl Italy` | Pearson r excl. Italy | 317 |
| `Rank Correlation XY` | Spearman rank r | 414 |

✅ Checks:

| Y | X | Pearson r | r excl. Italy | Spearman |
|---|---|---|---|---|
| per 1,000 graduates | Youth unemployment (default) | 0.39 | 0.45 | 0.47 |
| per 1,000 graduates | EPSO / local net pay, real | 0.28 | 0.39 | 0.26 |
| per 100k inhabitants | Youth unemployment | 0.33 | 0.29 | 0.42 |

If you select a single Region, the correlations are recomputed on that region's countries only. With so few points, treat them only as a curiosity.

### Step 7 — Country table with conditional formatting

**A. Create the table**

1. Click an empty area of the canvas → **Visualizzazioni → Compila oggetto visivo** → icon **Tabella**.
2. Drag these fields into **Colonne**, in this order. After each one, right-click it in **Colonne** → **Rinomina per questo oggetto visivo** → type the label.

| # | Field | Label |
|---|---|---|
| 1 | `Dim_Country[CountryName]` | Country |
| 2 | `Dim_Country[Region]` | Region |
| 3 | `_Measures[Applicants]` | Applicants |
| 4 | `_Measures[Applicants per 1000 Graduates]` | Per 1,000 graduates |
| 5 | `_Measures[Youth Unemployment]` | Youth unemp. 15-24 (%) |
| 6 | `_Measures[Graduate Unemployment]` | Grad. unemp. 25-39 (%) |
| 7 | `_Measures[Grad Net 2026]` | Graduate net pay 2026 (EUR) |
| 8 | `_Measures[Grad Net 2026 PPS]` | Net pay at EU prices (PPS) |
| 9 | `_Measures[EPSO to Local Real]` | EPSO / local pay, real |
| 10 | `_Measures[Real Wage Change 2019-2025]` | Real wages 2019-25 (%) |

3. Size and position (**paintbrush → Generale → Proprietà**): Altezza 200, Larghezza 1240, Orizzontale 20, Verticale 510.
4. Remove the total row: **paintbrush → Oggetto visivo → Totali → Off**. Averages of country rates would be misleading there.
5. Sort: click the header **Per 1,000 graduates** once or twice, until Italy is at the top (descending).
6. Text size: **paintbrush → Oggetto visivo → Valori → Dimensione testo** 10. Do the same for **Intestazioni di colonna**.

**B. Conditional formatting.** For each line below: **Compila oggetto visivo** → in **Colonne**, click the small arrow **⌄** next to the field (or right-click it) → **Formattazione condizionale** → the type shown.

| Column | Type | Settings |
|---|---|---|
| Per 1,000 graduates | **Barre dei dati** | Default settings → OK |
| Youth unemp. 15-24 (%) | **Colore di sfondo** | **Stile formato: Sfumatura**; Minimo = white, Massimo = orange → OK |
| EPSO / local pay, real | **Colore di sfondo** | **Sfumatura**; Minimo = white, Massimo = green → OK |
| Real wages 2019-25 (%) | **Colore carattere** | **Stile formato: Regole** → *If value* **<** `0` **Numero** → red; **+ Nuova regola** → *If value* **>=** `0` **Numero** → green → OK |

✅ Check (sorted by *Per 1,000 graduates*, default selectors):

| Country | Applicants | Per 1,000 grad. | Youth unemp. | Grad. unemp. | Net pay (EUR) | PPS | EPSO/local real | Real wages 19-25 |
|---|---|---|---|---|---|---|---|---|
| Italy | 79,343 | 40.9 | 20.6 | 5.0 | 25,670 | 26,167 | 2.22 | −4.7 (red) |
| Greece | 10,085 | 22.3 | 19.1 | 9.3 | 17,836 | 21,489 | 2.70 | 11.0 (green) |

The table reacts to the **Region** slicer but not to the X/Y slicers: its columns are fixed.

### Step 8 — Second page: "Who showed up"

All figures on this page come from `Fact_TestLanguage`: **language chosen for the test, not nationality**. The Region slicer does not apply here.

**A. New page and title**

1. At the bottom, next to the `Applicants` page tab, click **+** (*Nuova pagina*). Double-click the new tab → rename it **`Who showed up`**.
2. Canvas: click an empty area → **Visualizzazioni → Formato pagina** (paintbrush) → **Impostazioni area di disegno → Tipo = 16:9**.
3. Title: **Inserisci → Casella di testo** → `Who showed up? Part 1 tests, 9-13 November 2026` (size 20, bold). **Formato casella di testo → Generale → Proprietà**: Orizzontale 20, Verticale 10, Larghezza 1240, Altezza 45.

**B. Five KPI cards** (same method as Step 5.C: **Scheda**, measure in **Campi**, **Rinomina per questo oggetto visivo**; Altezza 85, Larghezza 236, Verticale 60)

| Measure | Label | Orizzontale |
|---|---|---|
| `Test Applicants` | Applicants (by test language) | 20 |
| `Test Takers` | Test takers | 266 |
| `No-shows` | No-shows | 512 |
| `Participation Rate All` | Participation, all languages | 758 |
| `Participation Rate excl Italian` | Participation, excl. Italian | 1004 |

**C. Bar chart: participation rate by language**

1. Empty area → **Compila oggetto visivo** → **Grafico a barre raggruppate**.
2. `Fact_TestLanguage[TestLanguage]` → **Asse Y**; `_Measures[Participation Rate]` → **Asse X**.
3. **… → Ordina asse → Participation Rate**, then **… → Ordina asse → Ordinamento decrescente**.
4. **Paintbrush → Generale → Proprietà**: Altezza 490, Larghezza 600, Orizzontale 20, Verticale 160. **Generale → Titolo → Testo**: `Participation rate by test language`.
5. **Paintbrush → Oggetto visivo → Etichette dati → On**.
6. Colour below/above average: **Paintbrush → Oggetto visivo → Barre → Colore** → **fx**:
   - **Stile formato: Regole**; **Specificare il campo…**: `_Measures[Participation Gap pp]`;
   - rule 1: `>=` **Minimo** and `<` `0` **Numero** → orange;
   - rule 2: `>=` `0` **Numero** and `<=` **Massimo** → teal → OK.
7. Average line: **Analisi** (magnifier) → **Linea X costante → + Aggiungi riga** → **Valore → fx → Valore campo** → `_Measures[Participation Rate All]` → OK. Then **Etichetta dati → On**, **Testo** `All languages`.

**D. Stacked bar chart: test takers and no-shows**

1. Empty area → **Compila oggetto visivo** → **Grafico a barre in pila**.
2. `Fact_TestLanguage[TestLanguage]` → **Asse Y**; `_Measures[Test Takers]` **and** `_Measures[No-shows]` → **Asse X**; `_Measures[Test Applicants]` → **Descrizioni comandi** (this makes it available for sorting).
3. **… → Ordina asse → Test Applicants**, then **Ordinamento decrescente**.
4. **Paintbrush → Generale → Proprietà**: Altezza 490, Larghezza 620, Orizzontale 640, Verticale 160. **Titolo → Testo**: `Applicants by test language: who sat, who didn't`.
5. Colours: **Paintbrush → Oggetto visivo → Barre → Colori**: Test Takers = teal, No-shows = light grey.

**E. Source note**

**Inserisci → Casella di testo** → `Source: EPSO, 18/11/2026. Figures refer to the language chosen for the test, not to nationality. Totals (174,382) differ slightly from the nationality count (174,727).` (size 10). Position: Orizzontale 20, Verticale 665, Larghezza 1240, Altezza 40.

✅ Checks:
- Cards: **174,382 · 75,274 · 99,108 · 43.2% · 47.3%**.
- Top bars: Lithuanian 61.2%, Hungarian 60.8%, Bulgarian 60.8%.
- Bottom bars: **Italian 36.6%** (orange), Danish 35.7%.
- Stacked chart: Italian first, with 24,711 test takers and 42,765 no-shows. That is 43% of all no-shows.

### Step 9 — Final touches

**A. Tooltips (extra information on hover)**

1. Page **Applicants** → click the **scatter chart** → **Visualizzazioni → Compila oggetto visivo** → scroll down to **Descrizioni comandi** → drag in `_Measures[Applicants]`, `[Grad Net 2026]`, `[EPSO to Local Real]` and `[Real Wage Change 2019-2025]`.
2. Click the **bar chart** → **Descrizioni comandi** → drag in `[Applicants]` and `[Graduates 25-34]`.

✅ Hovering over Italy in the scatter chart shows Applicants 79,343, net pay 25,670, EPSO/local 2.22 and real wages −4.7.

**B. Interactions between visuals.** By default, clicking a bar filters every other visual. The correlation cards would then compute on a single country and go blank.

1. Click the **bar chart** → ribbon tab **Formato** (it appears when a visual is selected) → **Modifica interazioni**. Small icons appear above every other visual.
2. Above each of the **3 correlation cards**, click the circle with a slash, **Nessuno**. Leave the other visuals as they are.
3. Click the **scatter chart** and do the same on the 3 correlation cards. Then the **table**, same again.
4. Ribbon **Formato → Modifica interazioni** again to switch the mode off.

✅ Clicking *Italy* in the bar chart highlights Italy in the scatter and filters the table, while the correlation cards stay at 0.39 / 0.45 / 0.47. Click Italy again to deselect.

**C. Hide technical fields** (**Visualizzazione modello** → **Dati** pane): right-click → **Nascondi nella visualizzazione report** on `Sel_X[ID]` and `Sel_Y[ID]`.

**D. Page navigation** (optional): on each page → **Inserisci → Pulsanti → Navigatore → Navigatore pagine**. Position: Orizzontale 1000, Verticale 10, Larghezza 260, Altezza 40. Make the title box narrower (Larghezza 960) so they don't overlap. In Power BI Desktop, use **Ctrl+click** on a button to follow it.

**E. Theme** (optional): ribbon **Visualizza → Temi** → open the gallery with the arrow → choose a light theme. The colours set manually (orange/teal/red/green) stay as they are. Check the slicer and card text is still readable.

**F. Save, share and update**

- **Save**: Ctrl+S.
- **PDF**: **File → Esporta → Esporta in PDF** (one page per report page).
- **Publish**: **Home → Pubblica** → sign in → choose **Area di lavoro personale**. Sharing with others needs a Power BI Pro / Fabric licence. The data is static, so no scheduled refresh or gateway is needed.
- **Update data**: replace the CSVs in `C:\EPSO\data\` (same names and columns) → **Home → Aggiorna**. To rebuild the CSVs with new sources, edit `scripts/inputs.py` and run `python scripts/build_data.py`.

---

## 6. What the data says (computed on the same CSVs, 27 countries)

Correlation between each explanatory variable and **applicants per 1,000 graduates aged 25–34**:

| X variable | Pearson r | excl. Italy | Spearman (ranks) |
|---|---|---|---|
| Youth unemployment 15–24 (2025) | **0.39** | **0.45** | **0.47** |
| Graduate unemployment 25–39 (2025) | 0.26 | 0.35 | 0.10 |
| EPSO / local net pay, real | 0.28 | 0.39 | 0.26 |
| EPSO / local net pay, nominal | 0.20 | 0.39 | 0.32 |
| Graduate net pay 2026 (PPS) | −0.30 | −0.41 | −0.33 |
| Real wage change 2019–2025 | −0.12 | 0.11 | 0.17 |
| Real wage change 2010–2025 | −0.10 | 0.06 | −0.20 |
| Price level index 2024 | −0.11 | −0.21 | −0.21 |

- **Italy is an outlier that the variables do not explain.** It has 40.9 applicants per 1,000 graduates, 5.6 times the EU rate (7.3) and almost double Greece (22.3). A line fitted on the other 26 countries predicts about **8** for Italy's youth unemployment (20.6%).
- **Youth unemployment is the clearest signal**: moderate, and the only one above the ~0.38 chance threshold on all three measures. The counter-examples are telling, though: Spain (24.9% youth unemployment) has only 4.7 and Sweden (24.3%) 2.4.
- **Pay works in the expected direction once taxes and prices are included.** Where net pay at EU prices is lower, or the real EPSO premium higher, application rates tend to be higher (r ≈ −0.3 to −0.4 and +0.3 to +0.4 excluding Italy). This was invisible in the first version, which used gross average pay. The signal is still weak.
- **The fall in Italian real wages** (−4.7% since 2019, −7.0% since 2010) is real. Across countries, however, real wage change does not track application rates.
- **Turnout:** only **36.6%** of those who chose Italian sat the test, against **47.3%** for all other languages. Italian-language candidates are 38.7% of applicants but only 32.8% of test takers, and 43% of all no-shows.
- With 27 countries and 8 variables tested, these are clues, not proof. The Italian case probably needs explanations these data don't cover, such as the culture of public competitions, the preparation industry, media coverage, or the share of Italians already working in the EU institutions.
