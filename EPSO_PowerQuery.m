// EPSO AD5 2026 dashboard - Power Query (M) code
// One block per query. Create a Blank Query (Query vuota) for each block, paste it in the
// Advanced Editor (Editor avanzato) and rename the query exactly as in the 'Query name' line.
// Requires the text parameter DataFolder (e.g. C:\EPSO\data\) created in Step 1.
// Types are applied with the en-US culture, so dot decimals are read correctly in any locale.

// =====================================================================
// Query name: Dim_Country      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Dim_Country.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"ISO3", type text},
            {"CountryName", type text},
            {"Region", type text},
            {"Currency2026", type text},
            {"EuroArea2026", type text},
            {"MainTestLanguage", type text}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_EPSO      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_EPSO.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"Applicants", Int64.Type}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_TestLanguage      (24 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_TestLanguage.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"TestLanguage", type text},
            {"Applicants", Int64.Type},
            {"TestTakers", Int64.Type}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_Population      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_Population.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"PopTotal", Int64.Type},
            {"Pop25_29", Int64.Type},
            {"Pop30_34", Int64.Type},
            {"Pop25_34", Int64.Type},
            {"TertiaryShare25_34", type number},
            {"Graduates25_34", Int64.Type}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_Unemployment      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_Unemployment.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"YouthUnemp15_24", type number},
            {"GradUnemp25_39", type number},
            {"GradUnempFlag", type text}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_Prices      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_Prices.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"PLI2024", type number},
            {"HICP2010", type number},
            {"HICP2019", type number},
            {"HICP2025", type number},
            {"WageIndex2010", type number},
            {"WageIndex2019", type number},
            {"WageIndex2025", type number},
            {"RealWageChange2010_2025", type number},
            {"RealWageChange2019_2025", type number},
            {"Note", type text}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Fact_Salaries      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Fact_Salaries.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"Currency", type text},
            {"FX2025", type number},
            {"SES2022_Tertiary_EUR", Int64.Type},
            {"SES2022_Under30_EUR", Int64.Type},
            {"SES2022_All_EUR", Int64.Type},
            {"Uprating2022_2026", type number},
            {"GradGross2026_Low", Int64.Type},
            {"GradGross2026_High", Int64.Type},
            {"GradGross2026", Int64.Type},
            {"GradSIC2026", Int64.Type},
            {"GradTax2026", Int64.Type},
            {"GradNet2026", Int64.Type},
            {"GradNet2026_Low", Int64.Type},
            {"GradNet2026_High", Int64.Type},
            {"NetToGross", type number},
            {"GradNet2026_PPS", Int64.Type},
            {"EPSONetAnnual", Int64.Type},
            {"EPSONetAnnual_PPS", Int64.Type},
            {"EPSOToLocalNet_Nominal", type number},
            {"EPSOToLocalNet_Real", type number},
            {"Note", type text}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Param_Tax_2026      (27 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Param_Tax_2026.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"CountryCode", type text},
            {"Rules2026", type text},
            {"Verified", type text},
            {"SourceURL", type text},
            {"CheckVsEurostat2025_AW67_pp", type number},
            {"CheckVsEurostat2025_AW100_pp", type number},
            {"YouthRegimeNotApplied", type text}
        },
        "en-US")
in
    Typed

// =====================================================================
// Query name: Param_EPSO      (7 rows)
// =====================================================================
let
    Source   = Csv.Document(
                   File.Contents(DataFolder & "Param_EPSO.csv"),
                   [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Blanks   = Table.ReplaceValue(Promoted, "", null, Replacer.ReplaceValue, Table.ColumnNames(Promoted)),
    Typed    = Table.TransformColumnTypes(
        Blanks,
        {
            {"Parameter", type text},
            {"Value", type text},
            {"Unit", type text},
            {"Source", type text}
        },
        "en-US")
in
    Typed
