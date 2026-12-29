# HackerRank SQL (Basic) Certificate

The record for the **HackerRank SQL (Basic) Certificate**, earned 29 December 2026 with a score of 100, plus a small SQL lab you can run: six queries over a two-table database, each with the rows it must return.

**Certificate:** https://www.hackerrank.com/certificates/03f67c698eb8

| | |
| --- | --- |
| Issuer | HackerRank |
| Title | SQL (Basic) Certificate |
| Skill | `sql_basic` |
| Issued to | Youssef Ahmed |
| Status | earned |
| Score | 100 |
| Completed | 29 December 2026 |

## What is in this repository

| file | what it is |
| --- | --- |
| `certificate/certificate.json` | the record, read from the certificate page on 29 December 2026 |
| `src/verify_certificate.py` | checks the record: every field present, a real certificate id, a URL that carries that id, the holder, an earned status, a score that is a percentage, a date that is not in the future |
| `tests/test_verify_certificate.py` | 9 tests, one broken record per rule |
| `sql_lab/` | the small project: schema, data, six queries, and the rows each one must return |

```bash
python3 src/verify_certificate.py                  # PASS on the shipped record
python3 -m unittest discover -s tests -v           # 9 tests
cd sql_lab && python3 run_queries.py               # runs the six queries and checks the rows
cd sql_lab && python3 -m unittest -v               # 7 tests on the lab itself
```

## The SQL lab

`schema.sql` and `data.sql` build a throwaway in-memory SQLite database of six students and nine enrollments; `queries.json` holds six queries with the exact rows each must return; `run_queries.py` runs them and exits non-zero on a mismatch.

| query | what it teaches |
| --- | --- |
| Cairo students, alphabetical | `SELECT` with `WHERE` and `ORDER BY` |
| Students per city | `COUNT` with `GROUP BY`, ordered on the aggregate |
| Strong results with the student name | `INNER JOIN` across the two tables |
| Courses averaging 85 or more | `AVG` with `GROUP BY` and `HAVING` |
| Students with no enrollment at all | `LEFT JOIN` and `IS NULL` |
| Grade bands | `CASE` inside an aggregate |

The `HAVING` query is the one worth reading: SQL's average is 82.5 across its four enrollments, so it is filtered out while Python (88.0) and Networking (86.5) stay. A `WHERE grade >= 85` would have kept every one of those rows and answered a different question.

## Interview question

**`WHERE` and `HAVING` both filter. What is the difference, and what happens if you put an aggregate in `WHERE`?**

`WHERE` runs on rows before grouping, so it can only use columns of a single row. `HAVING` runs on the groups after `GROUP BY`, so it can use aggregates. An aggregate in `WHERE` is rejected, because at that point there are no groups to aggregate - which is the tell that you meant `HAVING`.

---

# شهادة HackerRank SQL (Basic)

سجل شهادة **HackerRank SQL (Basic)**، مكتسبة ٢٩ ديسمبر ٢٠٢٦ بدرجة ١٠٠، ومعاها معمل SQL صغير بيشتغل فعلًا: ست استعلامات على قاعدة بجدولين، وكل استعلام معاه الصفوف اللي لازم يرجعها.

**الشهادة:** https://www.hackerrank.com/certificates/03f67c698eb8

| | |
| --- | --- |
| الجهة | HackerRank |
| الشهادة | SQL (Basic) Certificate |
| المهارة | `sql_basic` |
| صاحبها | Youssef Ahmed |
| الحالة | مكتسبة |
| الدرجة | ١٠٠ |
| تاريخ الإتمام | ٢٩ ديسمبر ٢٠٢٦ |

**المعمل:** `schema.sql` و`data.sql` بيبنوا قاعدة SQLite في الذاكرة (٦ طلبة و٩ تسجيلات)، و`queries.json` فيه ست استعلامات مع الصفوف المتوقعة، و`run_queries.py` بيشغّلهم ويخرج بخطأ لو أي نتيجة اختلفت. أهم استعلام هو `HAVING`: متوسط SQL ٨٢.٥ فبيتستبعد، وPython وNetworking بيفضلوا — لو كتبتها `WHERE grade >= 85` كنت هتجاوب على سؤال تاني خالص.

## سؤال مقابلة

**`WHERE` و`HAVING` الاتنين بيفلتروا. إيه الفرق، وإيه اللي يحصل لو حطيت aggregate في `WHERE`؟**

`WHERE` بيشتغل على الصفوف قبل التجميع، فمابيقدرش يستخدم غير أعمدة الصف الواحد. `HAVING` بيشتغل على المجموعات بعد `GROUP BY`، فممكن يستخدم aggregate. حط aggregate في `WHERE` هيرجع خطأ، لأن في اللحظة دي مفيش مجموعات تتجمّع — والخطأ ده نفسه هو الدليل إنك كنت عايز `HAVING`.
