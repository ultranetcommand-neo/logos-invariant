# Evidence ledger

Reproduction and discovery are separate questions. Every entry below is exploratory in origin. “Reproduced” means the calculation can be repeated on the declared inputs. The project founder reports choosing the creation and cohesion passages for their meaning before doing the arithmetic. No timestamped registration establishes the original full search space.

| ID | Question | Outcome | Check |
|---|---|---|---|
| 001 | Does John complete Genesis to a triangle? | Reproduced with iota. Genesis 1:1 totals 2,701 = T₇₃. John 1:1 adds 3,627 to reach T₁₁₂. Of 44 completions John gives the smallest index. | [Scores](../results/audit.json) |
| 002 | Is Colossians 1:17 unique at 6,666? | No. 1 Corinthians 1:5 and 1 Timothy 3:10 also qualify. Colossians falls to 6,656 without iota. | [Full-verse scan](../textual/results.json) |
| 003 | Where are ordinal 111 and 93 in the paired poems? | Once each, both on line 20. ראשית חכמה gives 74 + 37. רשע יראה gives 57 + 36. Shared initial and position follow from the acrostic. | [44 openings](../datasets/psalms.csv) |
| 004 | Can one joint stop the rocking? | Yes. Row 38, position 2 or 37. Two possible repairs occur at every tested odd size. | [Proof and limits](../geometry/README.md) |
| 005 | Which chapter contains a 2,701 opening and a 6,328 verse? | 1 Peter 2 alone with iota counted. Its opening is the first four of six words in verse 3. Requiring two complete verses gives no match. | [Boundary controls](../textual/README.md) |
| 006 | Does equality survive dropping iota? | Yes for a moving target. Genesis + John and 1 Peter 2:22 both become 6,318. The same chapter alone qualifies. The fixed T₁₁₂ test fails. These two readings share the same change of ten. | [Both runs](../results/audit.json) |
| 007 | Are lexical markers enriched at numerical features? | Model sensitive. Within-book and within-chapter displacement yield different conclusions. | [Methods](../methodology/analysis.md) |
| 008 | Does a triangular verse contain a perfect-number word? | One per convention. Matthew 16:18 gives T₁₆₁ = 13,041 with πέτρᾳ = 496 = T₃₁. Omitting iota gives Matthew 15:28 with T₁₅₇ = 12,403 and ἰάθη = 28. | [Code](audit.py) |

## Discovery history and negative checks

The [checksum paper](https://doi.org/10.5281/zenodo.24849764) discusses prior work on the Genesis–John pair and its orthographic basis. The [research supplement](https://doi.org/10.5281/zenodo.25332606) reports the individual 1 Peter matches. The chapter intersection and the moving-target check came later.

Matthew 16:18 was already an endpoint in the ordered chain scan when examined separately. The 2,701 prefix and earlier verse targets did not recur there. Peter (755) and rock (496 or 486) neither match nor differ by ten. The perfect-number criterion was added after seeing the word score. Of 7,927 verses, 51 are triangular and 47 contain a perfect-number word with iota. The comparison omitting iota gives 61 and 55 respectively. A perfect number equals the sum of its positive proper divisors. The program derives all such values up to the largest observed word score.

None of these studies is classified as prospective. The matched rates do not account for all historical searches. See the [registration template](../preregistrations/README.md).
