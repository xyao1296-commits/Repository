# 回填知识卡片层级字段（primary_domain / primary_dimension / topic_memberships）
# 幂等：已含 primary_domain 的卡片跳过。映射来自 discovery-ch01-02.md。
$base = "e:\知识库\my-agent\04-knowledge\units"

$entries = @(
"terms\cuneiform.md|visual-information-symbols|writing-systems:term_anchor:true",
"terms\hieroglyphs.md|visual-information-symbols|writing-systems:term_anchor:true",
"terms\phoenician-alphabet.md|visual-information-symbols|writing-systems:term_anchor:true",
"terms\oracle-bone-script.md|visual-information-symbols|writing-systems:term_anchor:true",
"terms\chinese-script.md|visual-information-symbols|writing-systems:term_anchor:true",
"terms\papyrus.md|visual-information-symbols|writing-systems:term_anchor:true",
"works\cylinder-seal.md|visual-information-symbols|symbols-authority-value:representative_work:true",
"works\lydian-coin.md|visual-information-symbols|symbols-authority-value:representative_work:true",
"terms\oldowan.md|materials-craft-manufacture|stone-tool-making:term_anchor:true",
"terms\acheulean.md|materials-craft-manufacture|stone-tool-making:term_anchor:true",
"procedures\levallois-technique.md|materials-craft-manufacture|stone-tool-making:procedure:true",
"places\olduvai-gorge.md|materials-craft-manufacture|stone-tool-making:geographical_context:true",
"places\saint-acheul.md|materials-craft-manufacture|stone-tool-making:geographical_context:true",
"works\jomon-pottery.md|materials-craft-manufacture|pottery-and-wheel:representative_work:true;furniture-and-objects:representative_work:false",
"procedures\potters-wheel.md|materials-craft-manufacture|pottery-and-wheel:procedure:true",
"procedures\piece-mold-casting.md|materials-craft-manufacture|bronze-casting:procedure:true",
"works\bronze-ding.md|materials-craft-manufacture|bronze-casting:representative_work:true;furniture-and-objects:representative_work:false",
"works\egyptian-folding-chair.md|objects-systems-design|furniture-and-objects:representative_work:true",
"works\holmgaard-bow.md|objects-systems-design|furniture-and-objects:representative_work:true;stone-tool-making:representative_work:false",
"terms\trireme.md|objects-systems-design|ships-and-cities:term_anchor:true",
"places\uruk.md|objects-systems-design|ships-and-cities:geographical_context:true",
"places\mohenjo-daro.md|objects-systems-design|ships-and-cities:geographical_context:true",
"terms\design.md|design-knowledge-concepts|concept-of-design:term_anchor:true",
"terms\prehistory.md|design-knowledge-concepts|concept-of-design:term_anchor:true",
"terms\civilization.md|design-knowledge-concepts|concept-of-design:term_anchor:true",
"terms\three-age-system.md|design-knowledge-concepts|systematization-of-design-knowledge:term_anchor:true",
"publications\kao-gong-ji.md|design-knowledge-concepts|systematization-of-design-knowledge:source_publication:true",
"persons\christian-jurgensen-thomsen.md|design-knowledge-concepts|systematization-of-design-knowledge:key_person:true",
"persons\daniel-wilson.md|design-knowledge-concepts|systematization-of-design-knowledge:key_person:true",
"persons\louis-leakey.md|design-knowledge-concepts|systematization-of-design-knowledge:key_person:true"
)

$done = 0; $skip = 0; $missing = @()
foreach ($e in $entries) {
    $parts = $e -split "\|"
    $file = $parts[0]; $dim = $parts[1]; $specStr = $parts[2]
    $path = Join-Path $base $file
    if (-not (Test-Path -LiteralPath $path)) { $missing += $file; continue }
    $text = [System.IO.File]::ReadAllText($path)
    if ($text.Contains("primary_domain:")) { $skip++; continue }
    $block = "primary_domain: design-history`nprimary_dimension: $dim`ntopic_memberships:"
    foreach ($s in ($specStr -split ";")) {
        $t = $s -split ":"
        $topic = $t[0]; $role = $t[1]; $prim = $t[2]
        $block += "`n  - topic: ../../structure/topics/$topic.md"
        $block += "`n    role: $role"
        $block += "`n    primary: $prim"
    }
    $first = $text.IndexOf("---")
    $second = $text.IndexOf("---", $first + 3)
    if ($second -lt 0) { $missing += "$file (no closing ---)"; continue }
    $before = $text.Substring(0, $second)
    $after = $text.Substring($second)
    $newText = $before + $block + "`n" + $after
    [System.IO.File]::WriteAllText($path, $newText)
    $done++
}
Write-Output "done=$done skip=$skip missing=$($missing.Count)"
foreach ($m in $missing) { Write-Output "MISSING: $m" }
